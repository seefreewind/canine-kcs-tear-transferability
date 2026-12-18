import json,re
import pandas as pd
from common import OUT,RAW
from audit_repositories import classify,base

def main():
 d=pd.read_csv(OUT/'prisma_audit_ledger.csv').fillna('unknown')
 for p in json.loads((OUT/'literature_records.json').read_text()):
  key=p.get('doi') or p.get('pmcid') or 'PMID:'+p['id'];title=p.get('title') or '';abstract=p.get('abstractText') or ''
  ix=d.record_id==key
  if not ix.any():continue
  r=classify(base(key,title,'L3_Human_DED','EuropePMC'),title+' '+abstract)
  for col in ['disease_subtype','platform']:d.loc[ix,col]=r[col]
  types=' '.join(p.get('pubTypeList',{}).get('pubType',[])).lower()
  if 'review' in types:d.loc[ix,'inclusion_status']='EXCLUDE';d.loc[ix,'exclusion_reason']='REVIEW_NO_PRIMARY_COHORT'
  if r['species']=='Homo sapiens' and p.get('pubYear','').isdigit() and int(p['pubYear'])<2015:
   d.loc[ix,'inclusion_status']='EXCLUDE';d.loc[ix,'exclusion_reason']='HUMAN_OUTSIDE_2015_2026'
 projects={}
 for path in (RAW/'api_snapshots').glob('*.json'):
  try:obj=json.loads(path.read_text())
  except Exception:continue
  for z in (obj if isinstance(obj,list) else [obj]):
   if isinstance(z,dict) and str(z.get('accession','')).startswith('PXD') and 'organisms' in z:projects[z['accession']]=z
 for acc,p in projects.items():
  ix=d.record_id==acc
  if not ix.any():continue
  org='; '.join(str(x) for x in p.get('organisms',[]));d.loc[ix,'species']=org or 'unknown'
  title=p.get('title','');t=title.lower()
  if not re.search(r'homo sapiens|canis|dog',org,re.I):
   d.loc[ix,'inclusion_status']='EXCLUDE';d.loc[ix,'exclusion_reason']='SPECIES_NOT_ELIGIBLE'
  elif not re.search(r'tear fluid|tear film|tears|lacrimal|dry eye|keratoconjunctivitis|tear proteom|tear protein|human tear',t):
   d.loc[ix,'inclusion_status']='EXCLUDE';d.loc[ix,'exclusion_reason']='NON_TEAR_TISSUE'
  elif re.search(r'rotator cuff|tendon|ligament',t):
   d.loc[ix,'inclusion_status']='EXCLUDE';d.loc[ix,'exclusion_reason']='NON_TEAR_TISSUE'
  elif re.search(r'homo sapiens',org,re.I) and re.search(r'diabet|parkinson|alzheimer|keratoconus|susac|thyroid|nasolacrimal duct|glaucoma|thrombosis',t) and not re.search(r'dry eye|sj.gren|meibomian',t):
   d.loc[ix,'inclusion_status']='EXCLUDE';d.loc[ix,'exclusion_reason']='OTHER_HUMAN_DISEASE_NOT_DED'
  elif re.search(r'homo sapiens',org,re.I) and not re.search(r'dry eye|sj.gren|meibomian|keratoconjunctivitis',t):
   d.loc[ix,'layer']='L1_Baseline';d.loc[ix,'disease_subtype']='unknown'
 d.to_csv(OUT/'prisma_audit_ledger.csv',index=False)
if __name__=='__main__':main()
