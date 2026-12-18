"""White-list-only bounded official OA supplementary retrieval. Never download spectra."""
from common import ROOT,RAW,OUT
import json,re,hashlib,io,tarfile,zipfile,time,threading,concurrent.futures as cf
from pathlib import Path
from urllib.parse import urlparse,urljoin
import requests,pandas as pd
from lxml import etree
DIR=RAW/'supplements_v2';DIR.mkdir(exist_ok=True)
LOCK=threading.Lock();LOG=ROOT/'manifests/supplements_v2_requests.jsonl'
ALLOW={'.xlsx','.xls','.csv','.tsv','.txt','.docx','.pdf','.xml'}
BLOCK=re.compile(r'\.(raw|wiff|mzml|mzxml|mgf|baf|d)(\.|$)',re.I)
CAP=100_000_000
TASK=Path('/Users/zy/.codex/attachments/6595d280-9ef8-44ca-bad6-40266295a631/已粘贴的文本.txt')
DOIS=list(dict.fromkeys(re.findall(r'`(10\.[^`]+)`',TASK.read_text().split('### Task 0.5.2')[0])))
# Read validated metadata, not DOI-derived accession guesses.
PAPERS={x.get('doi','').lower():x for x in json.loads((OUT/'literature_records.json').read_text()) if x.get('doi')}
def request(url,path=None,params=None):
 key=hashlib.sha256((url+json.dumps(params,sort_keys=True)).encode()).hexdigest()[:20]
 path=path or DIR/'responses'/(key+'.bin');path.parent.mkdir(parents=True,exist_ok=True)
 if path.exists():return path.read_bytes(),str(path),'CACHED'
 status='';payload=b''
 try:
  started=time.monotonic()
  with requests.get(url,params=params,timeout=(8,15),stream=True,headers={'User-Agent':'Gate0.5-OA-Audit/1.0'}) as r:
   status=str(r.status_code)
   if r.status_code!=200:raise ValueError('HTTP_'+status)
   if int(r.headers.get('Content-Length',0))>=CAP:raise ValueError('SIZE_LIMIT')
   chunks=[];size=0
   for b in r.iter_content(262144):
    size+=len(b)
    if size>=CAP or time.monotonic()-started>45:raise ValueError('SIZE_OR_TIME_LIMIT')
    chunks.append(b)
   payload=b''.join(chunks);path.write_bytes(payload)
 except Exception as e:status=str(e);payload=b''
 with LOCK:
  with LOG.open('a') as f:f.write(json.dumps({'url':url,'params':params,'status':status,'path':str(path.relative_to(ROOT)) if payload else '', 'bytes':len(payload)})+'\n')
 return payload,str(path),status

def extract(payload,doi,origin,records,depth=0):
 if not payload or depth>2:return 0
 directory=DIR/re.sub('[^A-Za-z0-9]+','_',doi);directory.mkdir(exist_ok=True)
 members=[]
 try:
  if zipfile.is_zipfile(io.BytesIO(payload)):
   with zipfile.ZipFile(io.BytesIO(payload)) as z:
    # DOCX is an asset, not an archive to unpack.
    if '[Content_Types].xml' in z.namelist():return 0
    members=[(i.filename,z.read(i)) for i in z.infolist() if not i.is_dir() and i.file_size<CAP and not BLOCK.search(i.filename)]
  elif payload[:2]==b'\x1f\x8b':
   with tarfile.open(fileobj=io.BytesIO(payload)) as z:
    members=[(i.name,z.extractfile(i).read()) for i in z.getmembers() if i.isfile() and i.size<CAP and not BLOCK.search(i.name)]
  else:return 0
 except Exception:return 0
 count=0;unpacked=0
 for name,b in members:
  unpacked+=len(b)
  if unpacked>=CAP:break
  if BLOCK.search(name):continue
  if name.lower().endswith(('.zip','.tar.gz','.tgz')):
   count+=extract(b,doi,origin+'#'+name,records,depth+1);continue
  if Path(name).suffix.lower() not in ALLOW:continue
  dest=directory/(hashlib.sha256(name.encode()).hexdigest()[:8]+'_'+Path(name).name)
  dest.write_bytes(b);records.append({'doi':doi,'asset_name':name,'path':str(dest.relative_to(ROOT)),'sha256':hashlib.sha256(b).hexdigest(),'origin':origin,'bytes':len(b)});count+=1
 return count

def process(doi):
 records=[];attempts=[];p=PAPERS.get(doi.lower(),{})
 if not p:
  b,_,status=request('https://www.ebi.ac.uk/europepmc/webservices/rest/search',params={'query':'DOI:'+doi,'format':'json','resultType':'core'})
  try:p=json.loads(b).get('resultList',{}).get('result',[{}])[0]
  except Exception:p={}
 pmc=p.get('pmcid','');xml=b'';xmlpath=''
 if pmc:
  for candidate in [RAW/'pmc_papers'/(pmc+'.xml'),RAW/'pmc_papers'/(pmc+'_ncbi.xml')]:
   if candidate.exists():xml=candidate.read_bytes();xmlpath=str(candidate.relative_to(ROOT));break
  if not xml:
   xml,xp,_=request('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi',path=DIR/'xml'/(pmc+'.xml'),params={'db':'pmc','id':pmc[3:],'retmode':'xml'});xmlpath=str(Path(xp).relative_to(ROOT)) if xml else ''
  url='https://www.ebi.ac.uk/europepmc/webservices/rest/'+pmc+'/supplementaryFiles'
  b,path,status=request(url);count=extract(b,doi,url,records);attempts.append({'channel':1,'url':url,'status':status,'assets':count})
  if not count:
   # Both legacy user-specified and current host are tested; failures retained.
   for host in ['https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi','https://pmc.ncbi.nlm.nih.gov/utils/oa/oa.fcgi']:
    oa,_,status=request(host,params={'id':pmc});n=0
    try:links=etree.fromstring(oa).xpath('.//link[@format="tgz"]/@href')
    except Exception:links=[]
    for link in links:
     link=link.replace('ftp://','https://');archive,_,s=request(link);n+=extract(archive,doi,link,records)
    attempts.append({'channel':2,'url':host,'status':status,'assets':n})
    if n:break
  if not records and xml and p.get('isOpenAccess')=='Y':
   try:root=etree.fromstring(xml)
   except Exception:root=None
   links=root.xpath('.//supplementary-material//@*[local-name()="href"]') if root is not None else []
   for href in links:
    filename=Path(href).name;urls=[]
    # Only exact filenames published in article XML, no invented supplement numbers.
    if doi.startswith('10.3390/'):
     stem=filename.split('-s00')[0]
     urls.append('https://mdpi-res.com/d_attachment/'+stem.split('-')[0]+'/'+stem+'/article_deploy/'+filename)
    if doi.startswith(('10.1038/','10.1186/')):urls.append('https://static-content.springer-cdn.com/esm/art%3A'+doi.replace('/','%2F')+'/MediaObjects/'+filename)
    if href.startswith('http'):urls.append(href)
    for url in urls:
     b,path,status=request(url,path=DIR/re.sub('[^A-Za-z0-9]+','_',doi)/filename)
     n=extract(b,doi,url,records)
     if b and not n and Path(filename).suffix.lower() in ALLOW and not b.lstrip().startswith((b'<html',b'<!DOCTYPE')):
      records.append({'doi':doi,'asset_name':filename,'path':str(Path(path).relative_to(ROOT)),'sha256':hashlib.sha256(b).hexdigest(),'origin':url,'bytes':len(b)});n=1
     attempts.append({'channel':3,'url':url,'status':status,'assets':n})
     if n:break
 if not pmc:attempts.append({'channel':0,'url':'EuropePMC DOI metadata','status':'NO_VERIFIED_PMCID','assets':0})
 return {'doi':doi,'pmcid':pmc,'title':p.get('title',''),'isOpenAccess':p.get('isOpenAccess','unknown'),'xml_path':xmlpath,'assets':records,'attempts':attempts}

def pride():
 path=OUT/'PXD028922_file_inventory.json';records=[]
 if not path.exists():return records
 for f in json.loads(path.read_text()):
  name=f.get('fileName','');size=f.get('fileSizeBytes',0)
  if not (0<int(size)<CAP) or Path(name).suffix.lower() not in ALLOW or BLOCK.search(name):continue
  urls=[x['value'].replace('ftp://','https://') for x in f.get('publicFileLocations',[]) if x.get('value','').startswith(('ftp://','https://'))]
  if not urls:continue
  b,p,s=request(urls[0],path=DIR/'PXD028922'/name)
  if b:records.append({'doi':'PXD028922','asset_name':name,'path':str(Path(p).relative_to(ROOT)),'sha256':hashlib.sha256(b).hexdigest(),'origin':urls[0],'bytes':len(b)})
 return records

def recover_modern_cdn(results):
 tasks=[]
 for r in results:
  for attempt in r['attempts']:
   old=attempt['url']
   if 'static-content.springer-cdn.com/esm/' in old and not attempt.get('assets'):
    tasks.append((r['doi'],old.replace('https://static-content.springer-cdn.com/esm/','https://media.springernature.com/full/springer-static/esm/')))
 def worker(item):
  doi,url=item;records=[];filename=url.rsplit('/',1)[-1]
  b,path,status=request(url,path=DIR/re.sub('[^A-Za-z0-9]+','_',doi)/filename)
  n=extract(b,doi,url,records)
  ext=Path(filename).suffix.lower()
  valid=(ext in ['.xlsx','.docx'] and zipfile.is_zipfile(io.BytesIO(b))) or (ext=='.pdf' and b.startswith(b'%PDF')) or (ext in ['.txt','.tsv','.csv'] and b and not b.lstrip().startswith(b'<'))
  if b and not n and valid:records.append({'doi':doi,'asset_name':filename,'path':str(Path(path).relative_to(ROOT)),'sha256':hashlib.sha256(b).hexdigest(),'origin':url,'bytes':len(b)})
  return doi,records,{'channel':3,'url':url,'status':status,'assets':len(records)}
 with cf.ThreadPoolExecutor(max_workers=8) as pool:
  for doi,records,attempt in pool.map(worker,list(dict.fromkeys(tasks))):
   r=next(r for r in results if r['doi']==doi);r['assets']+=records;r['attempts'].append(attempt)
 return results

def main():
 results=[]
 with cf.ThreadPoolExecutor(max_workers=8) as pool:
  for r in pool.map(process,DOIS):
   results.append(r)
   (OUT/'supplements_v2_audit.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
 results=recover_modern_cdn(results)
 for r in results:r['assets']=list({a['path']:a for a in r['assets']}.values())
 assets=[a for r in results for a in r['assets']]+pride()
 assets=list({(a['doi'],a['path']):a for a in assets}.values())
 pd.DataFrame(assets,columns=['doi','asset_name','path','sha256','origin','bytes']).to_csv(OUT/'supplements_v2_inventory.tsv',sep='\t',index=False)
 (OUT/'supplements_v2_metadata.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
 print('whitelist',len(DOIS),'assets',len(assets),'papers with assets',sum(bool(r['assets']) for r in results),flush=True)
if __name__=='__main__':main()
