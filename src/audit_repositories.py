import json,re,concurrent.futures as cf
import pandas as pd
from common import *
EPMC='https://www.ebi.ac.uk/europepmc/webservices/rest/'
PRIDE='https://www.ebi.ac.uk/pride/ws/archive/v2/'
DOIS=['10.1016/j.jtos.2025.05.004','10.3390/ani16020160','10.14202/vetworld.2021.1711-1717','10.1111/vop.70223']
QUERIES={
'canine':'(dog OR canine OR Canis) AND (tear OR lacrimal OR keratoconjunctivitis OR "dry eye") AND (proteom* OR "mass spectrometry")',
'human':'(human OR "Homo sapiens") AND tear AND ("dry eye" OR Sjogren OR meibomian OR keratoconjunctivitis) AND (proteom* OR "mass spectrometry") AND FIRST_PDATE:[2015-01-01 TO 2026-12-13]',
'winiarczyk':'AUTH_LAST:Winiarczyk AND tear',
'ritchoo':'AUTH_LAST:Ritchoo AND FIRST_PDATE:[2022-01-01 TO 2022-12-31] AND tear'}
def epmc_search(q):
 result=[]; cursor='*'
 while True:
  d=fetch(EPMC+'search',{'query':q,'format':'json','resultType':'core','pageSize':1000,'cursorMark':cursor})
  rows=d.get('resultList',{}).get('result',[]); result+=rows
  nxt=d.get('nextCursorMark')
  if not rows or not nxt or nxt==cursor or len(result)>=d.get('hitCount',0):break
  cursor=nxt
 return result

def base(key,title,layer,source):
 return dict(record_id=key,verified_accession_or_doi=key,title=title,layer=layer,source=source,inclusion_status='INCLUDE_NEEDS_MANUAL_SUPP',exclusion_reason='TABLE_NOT_YET_VERIFIED',has_processed_table=False,species='unknown',disease_subtype='unknown',sampling_method='unknown',platform='unknown',normalization_basis='unknown',sample_size='unknown',evidence_path='',pmcid='',doi='',year='',notes='')
def classify(r,text):
 t=text.lower()
 dog=bool(re.search(r'\b(dog|dogs|canine|canis|beagle)\b',t));human=bool(re.search(r'\b(human|patients|subjects|sj.gren)\b',t))
 r['species']='Canis lupus familiaris' if dog else ('Homo sapiens' if human else 'unknown')
 r['layer']='L2_Canine_Disease' if dog and re.search('keratoconjunctivitis sicca|kcs|dry eye|cyclospor',t) else ('L1_Baseline' if dog else 'L3_Human_DED')
 r['disease_subtype']='Canine-CsA' if dog and 'cyclospor' in t else ('Canine-KCS' if r['layer']=='L2_Canine_Disease' else ('Healthy-Baseline' if dog else ('ADDE/SS-DED' if re.search('sj.gren|aqueous.deficien',t) else ('EDE/MGD' if re.search('meibomian|evaporative',t) else 'unknown'))))
 if 'schirmer' in t:r['sampling_method']='Schirmer strip'
 elif 'capillary' in t:r['sampling_method']='capillary'
 elif 'sponge' in t:r['sampling_method']='sponge'
 if re.search('maldi',t):r['platform']='2DE-MALDI-TOF-MS'
 elif re.search('data.independent|\bdia\b',t):r['platform']='LC-MS/MS-DIA'
 elif re.search('tandem mass tag|\btmt\b',t):r['platform']='LC-MS/MS-TMT'
 elif re.search('label.free|\blfq\b',t):r['platform']='LC-MS/MS-LFQ'
 # Sampling and platform represent text evidence, may mix comparisons; reviewed downstream.
 return r

def main():
 ledger={}; searches=[];papers={}
 queries={**QUERIES,**{d:'DOI:'+d for d in DOIS}}
 with cf.ThreadPoolExecutor(max_workers=4) as pool:
  query_results=dict(zip(queries,pool.map(epmc_search,queries.values())))
 for label,q in queries.items():
  rr=query_results[label];searches.append(dict(source='EuropePMC',query=q,hits=len(rr)))
  for p in rr:papers[(p.get('source'),p.get('id'))]=p
  if label in DOIS and not rr:
   r=base(label,'UNVERIFIED_SEED','L1_Baseline','EuropePMC');r.update(inclusion_status='EXCLUDE',exclusion_reason='SEED_NOT_FOUND');ledger[label]=r
 for p in papers.values():
  key=p.get('doi') or p.get('pmcid') or 'PMID:'+p['id'];title=p.get('title') or ''; text=title+' '+(p.get('abstractText') or '')
  r=classify(base(key,title,'L3_Human_DED','EuropePMC'),text);r.update(pmcid=p.get('pmcid',''),doi=p.get('doi',''),year=p.get('pubYear',''),evidence_path='data/raw/api_snapshots',notes='metadata and abstract screened; cohort/sample extraction pending')
  if p.get('isOpenAccess')!='Y':r['exclusion_reason']='OA_FULLTEXT_NOT_CONFIRMED'
  if not re.search('tear',text,re.I):r.update(inclusion_status='EXCLUDE',exclusion_reason='NON_TEAR_TISSUE')
  if re.search(r'\breview\b',title,re.I):r.update(inclusion_status='EXCLUDE',exclusion_reason='REVIEW_NO_PRIMARY_COHORT')
  if not re.search(r'proteom|mass spectrom|protein profil',text,re.I) or not re.search(r'tear|lacrimal fluid',text,re.I):r.update(inclusion_status='EXCLUDE',exclusion_reason='NO_RELEVANT_TEAR_PROTEOMICS_IN_TITLE_ABSTRACT')
  if r['species']=='unknown':r.update(inclusion_status='EXCLUDE',exclusion_reason='SPECIES_UNCONFIRMED_IN_TITLE_ABSTRACT')
  ledger[key]=r
 (OUT/'literature_records.json').write_text(json.dumps(list(papers.values()),ensure_ascii=False,indent=2))
 projects={}
 for keyword in ['tear','lacrimal','keratoconjunctivitis','dry eye']:
  page=0;count=0
  while True:
   d=fetch(PRIDE+'search/projects',{'keyword':keyword,'pageSize':100,'page':page})
   rows=d if isinstance(d,list) else d.get('_embedded',{}).get('projects',[])
   for x in rows:projects[x['accession']]=x
   count+=len(rows)
   if len(rows)<100:break
   page+=1
  searches.append(dict(source='PRIDE',query=keyword,hits=count))
 for acc in ['PXD003124','PXD020217','PXD076652']:
  d=fetch(PRIDE+'projects/'+acc)
  if d:projects[acc]=d
  else:
   r=base(acc,'UNVERIFIED_SEED','L1_Baseline','PRIDE');r.update(inclusion_status='EXCLUDE',exclusion_reason='SEED_API_UNAVAILABLE');ledger[acc]=r
 def process(item):
  acc,p=item;text=p.get('title','')+' '+p.get('projectDescription','')+' '+json.dumps(p.get('organisms',[]))
  r=classify(base(acc,p.get('title',''),'L1_Baseline','PRIDE'),text)
  fs=[];page=0
  while True:
   d=fetch(PRIDE+'projects/'+acc+'/files',{'pageSize':100,'page':page})
   rows=d if isinstance(d,list) else []
   fs+=rows
   if len(rows)<100:break
   page+=1
  (OUT/(acc+'_file_inventory.json')).write_text(json.dumps(fs,indent=2))
  candidates=[f for f in fs if re.search(r'\.(txt|tsv|csv|xlsx|mztab)$',f.get('fileName',''),re.I)]
  r['notes']=json.dumps({'candidate_tables':[f.get('fileName') for f in candidates],'file_count':len(fs)})
  r['evidence_path']='data/processed/'+acc+'_file_inventory.json'
  if not candidates:r.update(inclusion_status='EXCLUDE',exclusion_reason='RAW_ONLY_NO_QUANT_TABLE' if fs else 'FILE_INVENTORY_UNAVAILABLE')
  if not re.search(r'\b(dog|dogs|canine|canis|human|patients|homo sapiens)\b',text,re.I):r.update(inclusion_status='EXCLUDE',exclusion_reason='SPECIES_NOT_ELIGIBLE_OR_UNCONFIRMED')
  return acc,r
 with cf.ThreadPoolExecutor(max_workers=5) as pool:
  for acc,r in pool.map(process,projects.items()):ledger[acc]=r
 # Independent ProteomeXchange seed metadata verification; preserve failures.
 for acc in ['PXD003124','PXD020217','PXD076652']:
  fetch('https://proteomecentral.proteomexchange.org/cgi/GetDataset',{'ID':acc,'outputMode':'JSON'})
 # NCBI GEO metadata only: search and summaries, no matrices.
 geoqueries=['(Canis lupus familiaris[Organism]) AND (dry eye OR keratoconjunctivitis OR lacrimal OR conjunctiva) AND gse[Entry Type]','Homo sapiens[Organism] AND (dry eye OR Sjogren OR meibomian) AND (conjunctiva OR lacrimal OR ocular surface) AND gse[Entry Type]']
 for q in geoqueries:
  d=fetch('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi',{'db':'gds','term':q,'retmode':'json','retmax':10000})
  ids=d.get('esearchresult',{}).get('idlist',[]);searches.append(dict(source='GEO',query=q,hits=len(ids)))
  for start in range(0,len(ids),100):
   s=fetch('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi',{'db':'gds','id':','.join(ids[start:start+100]),'retmode':'json'}).get('result',{})
   for uid in s.get('uids',[]):
    x=s[uid];acc=x.get('accession','')
    if not acc.startswith('GSE'):continue
    r=base(acc,x.get('title',''),'L4_GEO_Aux','GEO');r.update(species=x.get('taxon','unknown'),sample_size=x.get('n_samples','unknown'),notes=x.get('summary',''),exclusion_reason='AUX_METADATA_ONLY_NO_EXPRESSION_DOWNLOAD');ledger[acc]=r
 pd.DataFrame(ledger.values()).to_csv(OUT/'prisma_audit_ledger.csv',index=False)
 (OUT/'search_log.json').write_text(json.dumps(searches,ensure_ascii=False,indent=2))
 print('Audit records',len(ledger),flush=True)
if __name__=='__main__':main()
