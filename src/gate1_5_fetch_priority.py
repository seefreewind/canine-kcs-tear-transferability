import requests,json,hashlib,zipfile,tarfile,io,concurrent.futures,datetime
from pathlib import Path
from lxml import etree
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'data/processed/gate1_5/curation';CACHE=OUT/'cache';CACHE.mkdir(parents=True,exist_ok=True)
DOIS={'PMC13446542':'10.1167/iovs.67.10.8','PMC8689002':'10.3389/fphar.2021.787193','PMC8998953':'10.3390/ijms23073714','PMC7718812':'10.1167/tvst.9.13.8'}
def get(url):
 k=hashlib.sha256(url.encode()).hexdigest()[:20];p=CACHE/(k+'.body');rpath=CACHE/(k+'.receipt.json')
 if rpath.exists():return json.loads(rpath.read_text()),p.read_bytes() if p.exists() else b''
 meta={'url':url,'retrieved_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()};b=b''
 try:
  with requests.get(url,timeout=(10,25),stream=True) as r:
   meta.update(status=r.status_code,final_url=r.url,content_type=r.headers.get('Content-Type'))
   chunks=[];size=0
   for ch in r.iter_content(262144):
    size+=len(ch)
    if size>90_000_000:raise RuntimeError('SIZE_LIMIT_90MB')
    chunks.append(ch)
   b=b''.join(chunks);p.write_bytes(b)
 except Exception as e:meta['error']=str(e)
 meta.update(bytes=len(b),body_path=str(p.relative_to(ROOT)) if b else '',sha256=hashlib.sha256(b).hexdigest() if b else '')
 rpath.write_text(json.dumps(meta,indent=2)+'\n');return meta,b

def extract(b,pmc,url):
 dest=OUT/'assets'/pmc;dest.mkdir(parents=True,exist_ok=True);assets=[]
 try:
  if zipfile.is_zipfile(io.BytesIO(b)):
   with zipfile.ZipFile(io.BytesIO(b)) as z:members=[(x.filename,z.read(x)) for x in z.infolist() if not x.is_dir() and x.file_size<90_000_000]
  elif b[:2]==b'\x1f\x8b':
   with tarfile.open(fileobj=io.BytesIO(b)) as t:members=[(x.name,t.extractfile(x).read()) for x in t.getmembers() if x.isfile() and x.size<90_000_000]
  else:return assets
  for name,data in members:
   if Path(name).suffix.lower() not in ['.xlsx','.xls','.doc','.docx','.csv','.tsv','.pdf','.xml']:continue
   p=dest/Path(name).name;p.write_bytes(data);assets.append({'doi':DOIS[pmc],'pmcid':pmc,'path':str(p.relative_to(ROOT)),'name':Path(name).name,'url':url,'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data)})
 except Exception as e:print(pmc,'EXTRACT',str(e))
 return assets

def process(pmc):
 url=f'https://www.ebi.ac.uk/europepmc/webservices/rest/{pmc}/supplementaryFiles';meta,b=get(url);assets=extract(b,pmc,url);attempts=[meta]
 if not assets:
  url=f'https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id={pmc}';meta,b=get(url);attempts.append(meta)
  try:links=etree.fromstring(b).xpath('.//link[@format="tgz"]/@href')
  except Exception:links=[]
  for link in links:
   link=link.replace('ftp://','https://');m,bb=get(link);attempts.append(m);assets+=extract(bb,pmc,link)
 r={'pmcid':pmc,'doi':DOIS[pmc],'assets':assets,'attempts':attempts};(OUT/(pmc+'_retrieval.json')).write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n');print(pmc,len(assets),[(x.get('status'),x.get('bytes')) for x in attempts],flush=True);return r
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool: rr=list(pool.map(process,DOIS))
 (OUT/'retrieval_summary.json').write_text(json.dumps(rr,ensure_ascii=False,indent=2)+'\n')
