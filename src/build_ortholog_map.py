import sys as _gate06_sys
if '--v2' in _gate06_sys.argv:
 from gate0_6_mapping import main as _gate06_main
 _gate06_main()
 raise SystemExit(0)
"""Ensembl gene orthology main axis; UniProt accession bridge, never xref equality."""
import concurrent.futures as cf,json,re,time,hashlib,requests
import pandas as pd
from Bio.Align import PairwiseAligner,substitution_matrices
from common import *
GENES=['LCN1','Can f 1','LYZ','LTF','PRR4','OPRPN','PROL1','LACRT','PIP','SCGB2A1','S100A8','S100A9','S100A12','MMP9','HSPB1','KRT1','KRT5','ANXA1','ALB','TF','IGHG','C3','SERPINA1']
import os
_fetch=fetch
_FAILED=set()
if (ROOT/'manifests/errors.jsonl').exists():
 for line in (ROOT/'manifests/errors.jsonl').read_text().splitlines():
  try:
   e=json.loads(line);_FAILED.add((e['url'],json.dumps(e.get('params'),sort_keys=True)))
  except Exception:pass
def fetch(url,params=None,**kw):
 key=kw.get('name') or hashlib.sha256((url+json.dumps(params,sort_keys=True)).encode()).hexdigest()[:24]+('.json' if kw.get('kind','json')=='json' else '.xml')
 cached=RAW/kw.get('folder','api_snapshots')/key
 if not cached.exists() and (url,json.dumps(params,sort_keys=True)) in _FAILED and os.environ.get('GATE05_RETRY_FAILED')!='1':return {} if kw.get('kind','json')=='json' else b''
 return _fetch(url,params,**kw)
ENTRIES={}
_registry=OUT/'uniprot_candidates.json'
if _registry.exists():
 try:
  for _group in json.loads(_registry.read_text()).values():
   for _p in _group:
    if isinstance(_p,dict) and _p.get('primaryAccession'):ENTRIES[_p['primaryAccession']]=_p
 except (ValueError,TypeError):pass
ENTRY_LABELS={}
_labels_receipt=OUT/'source_entryname_idmapping_receipt.json'
if _labels_receipt.exists():
 try:
  for _m in json.loads(_labels_receipt.read_text()).get('results',[]):
   if isinstance(_m.get('to'),dict):ENTRY_LABELS[_m.get('from','')]=_m['to']
 except (ValueError,TypeError):pass
ENS='https://rest.ensembl.org/'
def en(path,params=None):return fetch(ENS+path,{'content-type':'application/json',**(params or {})})
def sym(p):return next((g['geneName']['value'] for g in p.get('genes',[]) if 'geneName' in g),'')
def rank(p):
 ref=any(x.get('database')=='Proteomes' and x.get('id')=='UP000002254' for x in p.get('uniProtKBCrossReferences',[]))
 return (p.get('entryType')!='UniProtKB reviewed (Swiss-Prot)',not ref,p.get('proteinDescription',{}).get('flag')=='Fragment',-p.get('sequence',{}).get('length',0),p.get('primaryAccession',''))
def search(query):
 d=fetch('https://rest.uniprot.org/uniprotkb/search',{'query':query,'format':'json','size':500});rr=d.get('results',[]);ENTRIES.update({p['primaryAccession']:p for p in rr});return sorted(rr,key=rank)
def entry(acc):
 p=fetch('https://rest.uniprot.org/uniprotkb/'+acc+'.json')
 if p.get('primaryAccession'):ENTRIES[p['primaryAccession']]=p
 return p
def gene(g,tax):
 rr=search(f'(organism_id:{tax}) AND (gene_exact:{g})')
 if not rr:rr=sorted([p for p in list(ENTRIES.values()) if p.get('organism',{}).get('taxonId')==tax and sym(p)==g],key=rank)
 return [p for p in rr if sym(p)==g or (g=='PROL1' and sym(p)=='OPRPN')]
def idmap(ids,source='Ensembl'):
 if not ids:return []
 key=hashlib.sha256((('' if source=='Ensembl' else source+':')+';'.join(sorted(ids))).encode()).hexdigest()[:24]
 p=RAW/'api_snapshots'/('idmapping_'+key+'.json')
 if p.exists():return json.loads(p.read_text()).get('results',[])
 try:
  r=requests.post('https://rest.uniprot.org/idmapping/run',data={'from':source,'to':'UniProtKB','ids':','.join(ids)},timeout=20);r.raise_for_status();job=r.json()['jobId']
  for attempt in range(12):
   status=fetch('https://rest.uniprot.org/idmapping/status/'+job,name=f'idmapping_{job}_status_{attempt}.json')
   if status.get('jobStatus') not in ['RUNNING','NEW']:break
   time.sleep(2)
  details=fetch('https://rest.uniprot.org/idmapping/details/'+job)
  result_url=details.get('redirectURL','https://rest.uniprot.org/idmapping/uniprotkb/results/'+job)
  d=fetch(result_url,{'format':'json','size':500})
  p.write_text(json.dumps(d));return d.get('results',[])
 except Exception as e:
  with (ROOT/'manifests/ortholog_bridge_errors.jsonl').open('a') as f:f.write(json.dumps({'ids':ids,'error':str(e)})+'\n')
  return []
def homolog(g):
 hp=gene(g,9606);h=hp[0] if hp else {};ids=[]
 for x in h.get('uniProtKBCrossReferences',[]):
  if x['database']=='Ensembl':ids.extend(p['value'].split('.')[0] for p in x.get('properties',[]) if p['key']=='GeneId')
 x=en('xrefs/symbol/homo_sapiens/'+g,{'object_type':'gene'}) if not ids else []
 raw=[i['id'] for i in x if isinstance(i,dict) and i.get('id','').startswith('ENSG')] if isinstance(x,list) else []
 ids+= [i for i in raw if en('lookup/id/'+i).get('display_name')==g]
 ids=sorted(set(ids))
 if len(ids)>1:
  direct=en('xrefs/symbol/homo_sapiens/'+g,{'object_type':'gene'})
  direct_ids=[x['id'] for x in direct if isinstance(x,dict) and x.get('id') in ids] if isinstance(direct,list) else []
  loc={i:en('lookup/id/'+i) for i in (direct_ids or ids)}
  primary=[i for i,v in loc.items() if v.get('display_name')==g and v.get('biotype')=='protein_coding' and str(v.get('seq_region_name','')) in [str(n) for n in range(1,23)]+['X','Y','MT']]
  if primary:ids=primary
 hs=[]
 for i in ids:
  d=en('homology/id/human/'+i,{'target_species':'canis_lupus_familiaris','type':'orthologues','sequence':'none'})
  hs.extend(h for z in d.get('data',[]) for h in z.get('homologies',[]))
 return ids,hs

def bridge(h,hg="",human=None):
 target=h['target']['id'];look=en('lookup/id/'+target);symbol=look.get('display_name','')
 rr=[]
 for m in idmap([target]):
  to=m.get('to',{});p=to if isinstance(to,dict) else entry(to)
  if p and p.get('organism',{}).get('taxonId')==9615:rr.append(p)
 if symbol:rr+=gene(symbol,9615)
 # Reference proteome queries on official stable gene ID are independent of UniProt legacy xref equality.
 if not rr:rr=search(f'(organism_id:9615) AND (xref:ensembl-{target})')
 if not rr and hg:
  candidates=gene(hg,9615)
  pname=(human or {}).get('proteinDescription',{}).get('recommendedName',{}).get('fullName',{}).get('value','')
  if pname:candidates+=search(f'(organism_id:9615) AND (protein_name:"{pname}")')
  seq=en('sequence/id/'+h['target'].get('protein_id','')).get('seq','')
  rr=[p for p in candidates if seq and p.get('sequence',{}).get('value')==seq]
 ENTRIES.update({p['primaryAccession']:p for p in rr})
 rr={p['primaryAccession']:p for p in rr};return symbol,sorted(rr.values(),key=rank)
def align(h,d):
 if not h or not d:return ''
 hs=h.get('sequence',{}).get('value','');ds=d.get('sequence',{}).get('value','')
 if not hs or not ds:return ''
 try:
  a=PairwiseAligner();a.substitution_matrix=substitution_matrices.load('BLOSUM62');a.open_gap_score=-10;a.extend_gap_score=-0.5
  alphabet=set(a.substitution_matrix.alphabet)
  normal=lambda seq:''.join(c if c in alphabet else 'X' for c in seq)
  al=a.align(normal(hs),normal(ds))[0];ix=al.indices
  return round(100*sum(hs[i]==ds[j] for i,j in zip(ix[0],ix[1]) if i>=0 and j>=0)/ix.shape[1],4)
 except (ValueError,MemoryError) as e:
  with (ROOT/'manifests/alignment_errors.jsonl').open('a') as f:f.write(json.dumps({'human':h.get('primaryAccession'),'dog':d.get('primaryAccession'),'error':str(e)})+'\n')
  return ''

def resolve(g):
 hg='OPRPN' if g=='PROL1' else g
 hp=gene(hg,9606) if g not in ['Can f 1','IGHG'] else (gene('LCN1',9606) if g=='Can f 1' else [])
 h=hp[0] if hp else {};ids,hom=homolog(hg) if g not in ['Can f 1','IGHG'] else ([],[])
 rows=[]
 for hh in hom:
  ds,rr=bridge(hh,hg,h);dog=rr[0] if rr else {}
  rows.append(dict(anchor=g,human_gene=hg,human_uniprot=h.get('primaryAccession',''),human_ensembl=hh['source']['id'],dog_gene=ds,dog_ensembl=hh['target']['id'],dog_uniprot=dog.get('primaryAccession',''),candidate_count=len(rr),relation_type=hh.get('type','unmapped'),verification_status='COMPARA_VERIFIED_ORTHOLOG' if dog else 'UNRESOLVED_ID_BRIDGE',compara_source_perc_id=hh['source'].get('perc_id',''),compara_target_perc_id=hh['target'].get('perc_id',''),global_identity_percent=align(h,dog),human_length=h.get('sequence',{}).get('length',''),dog_length=dog.get('sequence',{}).get('length',''),dog_reviewed=dog.get('entryType',''),evidence='Ensembl xrefs gene -> Compara -> UniProt IDMapping/gene symbol ranked bridge',identity_basis='global BLOSUM62; gap open -10 extend -0.5; uncommon residues score X, identity uses original residues/all alignment columns'))
 if rows:return rows
 # Evidence queries do not imply proven evolutionary loss when no orthologue is returned.
 family=en('genetree/member/id/'+ids[0]) if ids and g in ['LCN1','PRR4','LACRT','OPRPN','PROL1','PIP','SCGB2A1','KRT1','KRT5','TF'] else {}
 d={};status='UNRESOLVED_ID_BRIDGE';evidence='No verified bridge; no claim of evolutionary loss'
 if g in ['LCN1','Can f 1']:
  d=entry('O18873');h=(gene('LCN1',9606) or [{}])[0]
  hf={x['id'] for x in h.get('uniProtKBCrossReferences',[]) if x['database']=='InterPro'};df={x['id'] for x in d.get('uniProtKBCrossReferences',[]) if x['database']=='InterPro'}
  if hf&df:status='PARALOG_OR_FAMILY_HOMOLOG';evidence='Shared InterPro '+','.join(sorted(hf&df))+'; not evidence of one-to-one orthology'
 if g=='IGHG':status='IG_VARIABLE_OR_CONSTANT_MULTILOCUS';evidence='Immunoglobulin constant-region multiple loci; gene-tree single-gene mapping inappropriate';hp=search('(organism_id:9606) AND (gene:IGHG*)');h=hp[0] if hp else {}
 if ids and not hom and family and status!='PARALOG_OR_FAMILY_HOMOLOG':
  status='TRUE_LINEAGE_ABSENCE_OR_UNANNOTATED_IN_DOG';evidence='Human ENSG resolved; no canine Compara orthologue returned; gene tree archived. Cannot distinguish true loss from annotation absence.'
 return [dict(anchor=g,human_gene=hg,human_uniprot=h.get('primaryAccession',''),human_ensembl=';'.join(ids),dog_gene=sym(d),dog_uniprot=d.get('primaryAccession',''),dog_ensembl='',candidate_count=int(bool(d)),relation_type='unmapped',verification_status=status,global_identity_percent=align(h,d),human_length=h.get('sequence',{}).get('length',''),dog_length=d.get('sequence',{}).get('length',''),evidence=evidence,identity_basis='global BLOSUM62; identical/all alignment columns including gaps')]

def resolve_cached(g):
 folder=OUT/'gene_mapping_receipts';folder.mkdir(exist_ok=True)
 p=folder/(hashlib.sha256(g.encode()).hexdigest()[:20]+'.json')
 if p.exists():return json.loads(p.read_text())['rows']
 try:rows=resolve(g)
 except Exception as e:
  with (ROOT/'manifests/mapping_unit_errors.jsonl').open('a') as f:f.write(json.dumps({'gene':g,'error':repr(e)})+'\n')
  rows=[dict(anchor=g,relation_type='unmapped',verification_status='UNRESOLVED_ID_BRIDGE',human_uniprot='',dog_uniprot='',evidence='Per-gene engine error preserved in mapping_unit_errors.jsonl; not biological absence')]
 temp=p.with_suffix('.tmp');temp.write_text(json.dumps({'gene':g,'mapping_version':'canonical_ensg_v3','rows':rows},indent=2));temp.replace(p)
 return rows

def main():
 with cf.ThreadPoolExecutor(max_workers=5) as pool:rows=[r for rr in pool.map(resolve_cached,GENES) for r in rr]
 pd.DataFrame([{**r,'mapping_status':r['verification_status']} for r in rows]).to_csv(OUT/'anchor_families_audit.tsv',sep='\t',index=False)
 pd.DataFrame([{**r,'mapping_status':r['verification_status']} for r in rows]).to_csv(OUT/'unified_ortholog_map.tsv',sep='\t',index=False)
 (OUT/'uniprot_candidates.json').write_text(json.dumps({'all_current_entries':list(ENTRIES.values())},indent=2))
 print('Anchors completed',len(rows),flush=True)
 if (OUT/'curated_cohorts').exists():extend(rows)
def resolve_unit(u):
 pid,g,name,species=u;tax=9615 if re.search('canis|dog|canine',species,re.I) else 9606;p={}
 if not g:
  tokens=re.split('[;| ]',pid)
  token=next((t for t in tokens if re.match(r'^[A-Z0-9]{6,10}(-\d+)?$',t)), '')
  if token:p=entry(token.split('-')[0]);g=sym(p)
  if not g:
   label=next((t for t in tokens if re.match(r'^[A-Z0-9]+_[A-Z0-9]+$',t)), '')
   if label:
    p=ENTRY_LABELS.get(label) or next((x for x in list(ENTRIES.values()) if x.get('uniProtkbId')==label),{}) or entry(label);g=sym(p)
  if not g and name:
   rr=search(f'(organism_id:{tax}) AND (protein_name:"{name.replace(chr(34), "")}")');gg={sym(x) for x in rr if sym(x)}
   if len(gg)==1:g=next(iter(gg))
 return u,g,p.get('organism',{}).get('taxonId','')
def extend(rows):
 cache={r['anchor']:[z for z in rows if z['anchor']==r['anchor']] for r in rows};coverage=[];extra=[];files={}
 for path in sorted((OUT/'curated_cohorts').glob('*.tsv')):
  if path.name.startswith('._'):continue
  df=pd.read_csv(path,sep='\t',dtype=str).fillna('');files[path.stem]=list(df[['protein_id_raw','gene_symbol_raw','protein_name_raw','species']].drop_duplicates().itertuples(index=False,name=None))
 units=sorted({u for uu in files.values() for u in uu})
 with cf.ThreadPoolExecutor(max_workers=5) as pool:resolved={u:(g,tax) for u,g,tax in pool.map(resolve_unit,units)}
 genes=sorted({g for g,tax in resolved.values() if g and g not in cache and not re.fullmatch(r'(?:IGH[VDJC][A-Z0-9-]*|IGH[AGMDE][0-9]*(?:P[0-9]+)?|IG[KL][VJC][A-Z0-9-]*)',g,re.I)})
 with cf.ThreadPoolExecutor(max_workers=5) as pool:
  for g,rr in zip(genes,pool.map(resolve_cached,genes)):cache[g]=rr
 for cohort,uu in files.items():
  mapped=eligible=0
  for u in uu:
   pid,rawg,name,species=u;g,tax=resolved[u];ig=bool(re.fullmatch(r'(?:IGH[VDJC][A-Z0-9-]*|IGH[AGMDE][0-9]*(?:P[0-9]+)?|IG[KL][VJC][A-Z0-9-]*)',g,re.I) or re.search(r'immunoglobulin\s+(?:heavy|light|kappa|lambda|gamma|alpha|mu|delta|epsilon)|immunoglobulin.*(?:constant|variable|chain)',name,re.I))
   if ig:rr=[dict(verification_status='IG_VARIABLE_OR_CONSTANT_MULTILOCUS',relation_type='unmapped')]
   else:rr=cache.get(g,[dict(verification_status='UNRESOLVED_ID_BRIDGE',relation_type='unmapped')])
   if not ig:eligible+=1;mapped+=int(any(r['verification_status']=='COMPARA_VERIFIED_ORTHOLOG' for r in rr))
   for r in rr:extra.append({**r,'cohort_id':cohort,'protein_id_raw':pid,'gene_symbol_raw':rawg,'protein_name_raw':name,'source_species':species,'accession_actual_taxid':tax})
  coverage.append(dict(cohort_id=cohort,protein_count=len(uu),non_ig_total=eligible,mapped_count=mapped,mapping_coverage_percent=round(100*mapped/eligible,3) if eligible else 0))
 pd.DataFrame([{**r,'mapping_status':r['verification_status']} for r in rows+extra]).to_csv(OUT/'unified_ortholog_map.tsv',sep='\t',index=False)
 pd.DataFrame(coverage).to_csv(OUT/'mapping_coverage.tsv',sep='\t',index=False)
 old=json.loads((OUT/'uniprot_candidates.json').read_text());old.update({'extended_entries':list(ENTRIES.values())});(OUT/'uniprot_candidates.json').write_text(json.dumps(old,indent=2))
 print('Cohort input rows',len(extra),flush=True)
if __name__=='__main__':
 import sys
 if '--extend' in sys.argv:extend(pd.read_csv(OUT/'anchor_families_audit.tsv',sep='\t',dtype=str).fillna('').to_dict('records'))
 else:main()
 import runpy
 runpy.run_path(str(ROOT/'src/reconcile_ortholog_outputs.py'))
 runpy.run_path(str(ROOT/'src/repair_alias_inputs.py'))
 runpy.run_path(str(ROOT/'src/reconcile_ortholog_outputs.py'))
