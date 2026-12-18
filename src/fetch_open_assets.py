import io,re,json,zipfile,concurrent.futures as cf
from urllib.parse import urlparse
from lxml import etree
import pandas as pd
from common import *
_fetch=fetch
def fetch(url,params=None,**kwargs):
 errors=ROOT/'manifests/errors.jsonl'
 if errors.exists():
  for line in errors.read_text().splitlines():
   try:e=json.loads(line)
   except Exception:continue
   if e.get('url')==url and e.get('params')==params:return {} if kwargs.get('kind','json')=='json' else b''
 return _fetch(url,params,**kwargs)
PROTEIN=re.compile(r'protein|accession|uniprot|gene.?symbol|spot.?id',re.I)
RAW_EXT=re.compile(r'\.(raw|wiff|mzml|mzxml|d|mgf|baf)(\.|$)',re.I)
def parse_table(data,name):
 try:
  if name.lower().endswith('.xlsx'):
   frames=pd.read_excel(io.BytesIO(data),sheet_name=None,header=None)
  elif re.search(r'\.(txt|tsv|csv|mztab)$',name,re.I):frames={'table':pd.read_csv(io.BytesIO(data),sep=None,engine='python',header=None,on_bad_lines='skip')}
  else:return []
  return [(k,v) for k,v in frames.items() if len(v)>1 and PROTEIN.search(v.head(15).to_string())]
 except Exception:return []
def main():
 ledger=pd.read_csv(OUT/'prisma_audit_ledger.csv').fillna('');assets=[];manual=[]
 papers=json.loads((OUT/'literature_records.json').read_text())
 def paper(p):
  key=p.get('doi') or p.get('pmcid') or 'PMID:'+p['id'];pmc=p.get('pmcid');aa=[];mm=[]
  if not pmc or p.get('isOpenAccess')!='Y':return key,aa,mm
  ix=ledger.index[ledger.record_id==key]
  if not len(ix) or ledger.loc[ix[0],'inclusion_status']=='EXCLUDE':return key,aa,mm
  xml=fetch('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi',{'db':'pmc','id':pmc[3:],'retmode':'xml'},kind='xml',folder='pmc_papers',name=pmc+'_ncbi.xml')
  if not xml:
   xml=fetch('https://www.ebi.ac.uk/europepmc/webservices/rest/'+pmc+'/fullTextXML',kind='xml',folder='pmc_papers',name=pmc+'.xml')
  if not xml:return key,aa,[dict(doi=key,supplement='unknown',reason='OA_XML_DOWNLOAD_FAILED')]
  try:root=etree.fromstring(xml)
  except Exception:return key,aa,[dict(doi=key,supplement='unknown',reason='XML_PARSE_FAILED')]
  # Table text retained verbatim; no inferred fold changes or sample sizes.
  for n,tw in enumerate(root.findall('.//table-wrap')):
   text=' '.join(tw.itertext());rows=[]
   for tr in tw.findall('.//tr'):
    rows.append([' '.join(c.itertext()).strip() for c in tr if etree.QName(c).localname in ['td','th']])
   if len(rows)>1 and PROTEIN.search(text):
    path=OUT/f'{pmc}_table_{n+1}.csv';pd.DataFrame(rows).to_csv(path,index=False,header=False)
    aa.append(dict(record_id=key,path=str(path.relative_to(ROOT)),asset_type='inline_protein_candidate_table',validated_for_gate1=False,notes='Table structure parsed; protein/contrast semantics require review'))
  for s in root.findall('.//supplementary-material'):
   label=' '.join(s.itertext()).strip()
   links=s.xpath('.//@*[local-name()="href"]')
   if not links:mm.append(dict(doi=key,supplement=label or s.get('id','unknown'),reason='SUPPLEMENT_LINK_NOT_EXPOSED'))
   for href in links:
    if not re.search(r'\.(xlsx|csv|tsv|txt|zip)$',href,re.I):
     mm.append(dict(doi=key,supplement=label or href,reason='NON_TABULAR_OR_UNRESOLVED_SUPPLEMENT',href=href));continue
    url=href if href.startswith('http') else f'https://pmc.ncbi.nlm.nih.gov/articles/{pmc}/bin/{href}'
    payload=fetch(url,kind='bytes',folder='pmc_papers',name=pmc+'_'+Path(href).name)
    ff=[]
    if payload:
     if href.endswith('.zip'):
      try:
       with zipfile.ZipFile(io.BytesIO(payload)) as z:
        for zi in z.infolist():
         if zi.file_size<100_000_000 and not RAW_EXT.search(zi.filename):ff+=parse_table(z.read(zi),zi.filename)
      except Exception:pass
     else:ff=parse_table(payload,href)
    if not ff:mm.append(dict(doi=key,supplement=label or href,reason='DOWNLOAD_OR_TABLE_PARSE_FAILED',href=url))
    for j,(sheet,frame) in enumerate(ff):
     path=OUT/f'{pmc}_{Path(href).stem}_{j}.csv';frame.to_csv(path,index=False,header=False)
     aa.append(dict(record_id=key,path=str(path.relative_to(ROOT)),asset_type='supplement_protein_candidate_table',validated_for_gate1=False,notes=sheet))
  # Record exact table captions for subsequent manual semantic review.
  (OUT/(pmc+'_table_captions.json')).write_text(json.dumps([{'id':t.get('id'),'text':' '.join(t.itertext())[:2000]} for t in root.findall('.//table-wrap')],ensure_ascii=False,indent=2))
  return key,aa,mm
 with cf.ThreadPoolExecutor(max_workers=6) as pool:
  for key,aa,mm in pool.map(paper,papers):assets+=aa;manual+=mm
 for i,r in ledger[ledger.source=='PRIDE'].iterrows():
  if r.inclusion_status=='EXCLUDE':continue
  if not re.search(r'dry eye|sj.gren|meibomian|canine|dog|canis',r.title,re.I):continue
  fp=OUT/(r.record_id+'_file_inventory.json')
  if not fp.exists():continue
  for f in json.loads(fp.read_text()):
   name=f.get('fileName','');size=f.get('fileSizeBytes',f.get('fileSize',0))
   try:size=int(size)
   except Exception:continue
   if not (0<size<100_000_000) or not re.search(r'\.(txt|tsv|csv|xlsx|mztab)$',name,re.I) or RAW_EXT.search(name):continue
   urls=[x['value'].replace('ftp://','https://') for x in f.get('publicFileLocations',[]) if x.get('value','').startswith(('ftp://','https://'))]
   if not urls:continue
   payload=fetch(urls[0],kind='bytes',folder='pride_tables',name=r.record_id+'_'+Path(name).name)
   for j,(sheet,frame) in enumerate(parse_table(payload,name)):
    path=OUT/f'{r.record_id}_{Path(name).stem}_{j}.csv';frame.to_csv(path,index=False,header=False)
    assets.append(dict(record_id=r.record_id,path=str(path.relative_to(ROOT)),asset_type='pride_protein_candidate_table',validated_for_gate1=False,notes=sheet))
 for key in {a['record_id'] for a in assets}:
  ledger.loc[ledger.record_id==key,'has_processed_table']=True
  ledger.loc[ledger.record_id==key,'exclusion_reason']='SEMANTIC_COHORT_AND_CONTRAST_REVIEW_REQUIRED'
 pd.DataFrame(assets,columns=['record_id','path','asset_type','validated_for_gate1','notes']).to_csv(OUT/'asset_inventory.csv',index=False)
 pd.DataFrame(manual,columns=['doi','supplement','reason','href']).to_csv(OUT/'manual_assets.csv',index=False)
 ledger.to_csv(OUT/'prisma_audit_ledger.csv',index=False)
 report=['# 需人工核查的附表','仅列出实测链接或 XML 标签；unknown 表示 API 没有提供编号，禁止猜测。','']
 for m in manual:report.append(f"- {m['doi']} — {m['supplement']} — {m['reason']} — {m.get('href','')}")
 (ROOT/'reports/manual_download_needed.md').write_text('\n'.join(report))
 print('Assets',len(assets),'manual',len(manual),flush=True)
if __name__=='__main__':main()
