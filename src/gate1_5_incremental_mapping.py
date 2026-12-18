"""Bounded incremental canonical human identity and official dog gene orthology, Gate1.5 only."""
from pathlib import Path
import json,re,hashlib,requests,threading,time,concurrent.futures as cf
import pandas as pd
ROOT=Path(__file__).resolve().parents[1];P=ROOT/'data/processed';O=P/'gate1_5';C=O/'canonical_api';C.mkdir(exist_ok=True)
LOCK=threading.RLock();REQLOCK={};LAST_NCBI=0;ENTRIES={};ENTRY_PROOF={}
T1='TIER1_ENSEMBL_COMPARA';T2='TIER2_NCBI_OR_HCOP_ORTHOLOG';UN='UNRESOLVED_ID_BRIDGE';IG='IG_MULTILOCUS'
def js(x):return json.dumps(x,ensure_ascii=False,sort_keys=True)
def atomic_json(path,obj):
 tmp=path.with_name(path.name+'.tmp');tmp.write_text(js(obj));tmp.replace(path)
def rel(p):return str(p.relative_to(ROOT))
def read(p):return pd.read_csv(p,sep='\t',dtype=str).fillna('')
def genes(p):return [g['geneName']['value'] for g in p.get('genes',[]) if g.get('geneName',{}).get('value')]
def tax(p):return p.get('organism',{}).get('taxonId')
def refs(p,db):return sorted({x['id'] for x in p.get('uniProtKBCrossReferences',[]) if x.get('database')==db})
def ensg(p):return sorted({z['value'].split('.')[0] for x in p.get('uniProtKBCrossReferences',[]) if x.get('database')=='Ensembl' for z in x.get('properties',[]) if z.get('key')=='GeneId'})
def rank(p):return (p.get('entryType')!='UniProtKB reviewed (Swiss-Prot)',p.get('proteinDescription',{}).get('flag')=='Fragment',-p.get('sequence',{}).get('length',0),p['primaryAccession'])
def fetch(url,params=None):
 global LAST_NCBI
 key=hashlib.sha256((url+js(params)).encode()).hexdigest()[:24];path=C/(key+'.json')
 with LOCK:lock=REQLOCK.setdefault(key,threading.RLock())
 with lock:
  if path.exists():m=json.loads(path.read_text());return m.get('data') if m.get('ok') else None,rel(path)
  old=ROOT/'data/raw/gate0_6'/(key+'.receipt.json');oldbody=old.with_name(key+'.body');m={'url':url,'params':params,'ok':False}
  if old.exists() and oldbody.exists():
   info=json.loads(old.read_text());m.update(ok=info.get('ok',False),status=info.get('status'),reused_receipt=rel(old))
   if m['ok']:
    try:m['data']=json.loads(oldbody.read_text())
    except (ValueError,UnicodeError):m['ok']=False
  else:
   try:
    if 'api.ncbi' in url:
     with LOCK:time.sleep(max(0,.36-(time.monotonic()-LAST_NCBI)));LAST_NCBI=time.monotonic()
    r=requests.get(url,params=params,timeout=(7,20),headers={'User-Agent':'TearProteomics-Gate1.5/1.0'});m.update(status=r.status_code,ok=r.ok,final_url=r.url)
    try:m['data']=r.json()
    except ValueError:m.update(ok=False,error='Non-JSON API response',body_preview=r.text[:500])
   except requests.RequestException as ex:m['error']=str(ex)
  atomic_json(path,m);return m.get('data') if m.get('ok') else None,rel(path)
def en(path,params=None):return fetch('https://rest.ensembl.org/'+path,{'content-type':'application/json',**(params or {})})
def load_entries():
 global ENTRIES
 z=json.loads((P/'uniprot_candidates_v2.json').read_text());ENTRIES={p['primaryAccession']:p for vv in z.values() for p in vv};ENTRY_PROOF.update({a:'data/processed/uniprot_candidates_v2.json' for a in ENTRIES})
 for file in [P/'gate1/gate1_rehydrated_uniprot_entries.json',P/'gate1/gate1_rescue_uniprot_entries.json',O/'incremental_uniprot_entries.json']:
  if file.exists():
   pp=json.loads(file.read_text());ENTRIES.update(pp);ENTRY_PROOF.update({a:rel(file) for a in pp})
def tokens(raw):return sorted({re.sub('-[0-9]+$','',x) for x in re.split('[;|,\\s]+',raw) if re.fullmatch(r'[A-Z0-9]{6}(?:[A-Z0-9]{4})?(?:-[0-9]+)?|[A-Z0-9]+_HUMAN',x)})
def token_index():
 idx={}
 for p in ENTRIES.values():
  for tok in [p['primaryAccession'],p.get('uniProtkbId','')]+p.get('secondaryAccessions',[]):
   if tok:idx.setdefault(tok,[]).append(p)
 return idx

def warm(raw):
 load_entries();idx=token_index();needed=sorted({tok for v in raw.protein_id_raw for tok in tokens(v) if tok not in idx});chunks=[needed[i:i+70] for i in range(0,len(needed),70)]
 def batch(ts):
  q='(organism_id:9606) AND ('+' OR '.join(('id:' if '_HUMAN' in t else 'accession:')+t for t in ts)+')'
  obj,path=fetch('https://rest.uniprot.org/uniprotkb/search',{'query':q,'format':'json','size':500,'fields':'accession,id,gene_names,organism_id,protein_name,xref_geneid,xref_ensembl,length'})
  return obj,path,ts
 new={};audit=[]
 with cf.ThreadPoolExecutor(max_workers=4) as ex:
  for obj,path,ts in ex.map(batch,chunks):
   pp=obj.get('results',[]) if isinstance(obj,dict) else []
   for p in pp:
    if tax(p)==9606 and p.get('primaryAccession'):new[p['primaryAccession']]=p;ENTRY_PROOF[p['primaryAccession']]=path
   audit.append({'query_tokens':ts,'response_path':path,'returned_primary_count':len(pp),'api_success':isinstance(obj,dict) and 'results' in obj})
 ENTRIES.update(new)
 # Batched selected-field search omits secondary accession arrays. Resolve remaining
 # actual identifiers by official current-entry endpoint, preserving redirect/multilocus.
 remaining=[t for t in needed if t not in token_index()]
 def direct(t):
  obj,path=fetch('https://rest.uniprot.org/uniprotkb/'+t+'.json');return t,obj,path
 with cf.ThreadPoolExecutor(max_workers=4) as ex:
  for tok,obj,path in ex.map(direct,remaining):
   if isinstance(obj,dict) and tax(obj)==9606 and obj.get('primaryAccession'):
    a=obj['primaryAccession'];new[a]=obj;ENTRIES[a]=obj;ENTRY_PROOF[a]=path
   audit.append({'query_tokens':[tok],'response_path':path,'official_current_entry_direct':True,'api_success':isinstance(obj,dict) and bool(obj.get('primaryAccession'))})
 existing=json.loads((O/'incremental_uniprot_entries.json').read_text()) if (O/'incremental_uniprot_entries.json').exists() else {};existing.update(new);(O/'incremental_uniprot_entries.json').write_text(js(existing));history=json.loads((O/'canonical_query_receipt.json').read_text()).get('queries',[]) if (O/'canonical_query_receipt.json').exists() else [];combined={js([q.get('query_tokens'),q.get('response_path')]):q for q in history+audit};atomic_json(O/'canonical_query_receipt.json',{'needed_tokens_latest_pass':len(needed),'queries':list(combined.values()),'rule':'Actual current primary accession or secondary identifier, taxon9606; search failure or no hits never biological absence'});print('Canonical API batches',len(chunks),'new entries',len(new),flush=True)
 return token_index()
def canonical(row,idx):
 pp={p['primaryAccession']:p for t in tokens(row['protein_id_raw']) for p in idx.get(t,[]) if tax(p)==9606};method='Current human primary/secondary accession or entryName'
 if not pp and row.get('gene_symbol_raw') and ';' not in row['gene_symbol_raw']:
  symbol=row['gene_symbol_raw'];pp={p['primaryAccession']:p for p in ENTRIES.values() if tax(p)==9606 and any(symbol in [g.get('geneName',{}).get('value','')]+[x['value'] for x in g.get('synonyms',[])] for g in p.get('genes',[]))};method='Exact current official human primary geneName/synonym bridge from source gene'
 syms={g for p in pp.values() for g in genes(p)}
 ts=tokens(row['protein_id_raw']);missing=[t for t in ts if not any(tax(x)==9606 for x in idx.get(t,[]))]
 if len(ts)>1 and missing:return None,'PARTIALLY_RESOLVED_GROUP_NOT_UNIQUE',sorted(syms),method+'; unresolved group members: '+','.join(missing)
 if not pp:return None,'UNRESOLVED_HUMAN_CANONICAL_ID',[],method
 if len(syms)!=1:return None,'AMBIGUOUS_HUMAN_MULTILOCUS_OR_GROUP',sorted(syms),method
 # A shared group with one unique gene is allowed; reviewed primary outranks isoforms.
 return sorted(pp.values(),key=rank)[0],'RESOLVED_UNIQUE_HUMAN_GENE',sorted(syms),method

def old_maps():
 rows=[]
 for p in [P/'unified_ortholog_map_v2.tsv',P/'anchor_families_audit_v2.tsv',P/'gate1/gene_direction_evidence.tsv']:
  rows += read(p).to_dict('records')
 priority={T1:0,T2:1,'TIER3_PARALOG_OR_FAMILY_ONLY':2,'TRUE_ABSENCE_OR_UNANNOTATED_IN_DOG':3,UN:4,IG:5};index={}
 for r in sorted(rows,key=lambda r:priority.get(r.get('evidence_tier'),9)):
  a=r.get('human_canonical_uniprot','')
  if a and a not in index:index[a]=r
 return index

def dog_bridge(gid,nid=''):
 pp=[p for p in ENTRIES.values() if tax(p)==9615 and (gid in ensg(p) or (nid and nid in refs(p,'GeneID')))];return sorted(pp,key=rank)[0]['primaryAccession'] if pp else ''

def orthology(p,old):
 acc=p['primaryAccession'];cache=O/'ortholog_units';cache.mkdir(exist_ok=True);file=cache/(acc+'.json')
 if file.exists():return json.loads(file.read_text())
 if acc in old:
  r=old[acc];out={'evidence_tier':r['evidence_tier'],'ortholog_targets_json':r['ortholog_targets_json'],'dog_canonical_uniprot':r.get('dog_canonical_uniprot',''),'relation_type':r.get('relation_type',''),'evidence_paths':js(sorted(set(json.loads(r.get('evidence_paths','[]'))+['data/processed/unified_ortholog_map_v2.tsv']))),'orthology_status':'REUSED_FROZEN_OFFICIAL_EVIDENCE'};atomic_json(file,out);return out
 paths=[];links=[];ids=ensg(p);symbol=genes(p)[0];validids=[]
 if len(ids)>1:
  for gid in ids:
   data,path=en('lookup/id/'+gid);paths.append(path)
   aliases={symbol}|{x['value'] for g in p.get('genes',[]) for x in g.get('synonyms',[])}
   if isinstance(data,dict) and data.get('display_name') in aliases:validids.append(gid)
  ids=validids
 if not ids:
  obj,path=en('xrefs/symbol/homo_sapiens/'+symbol,{'object_type':'gene'});paths.append(path)
  for rec in obj if isinstance(obj,list) else []:
   gid=rec.get('id','')
   if not gid.startswith('ENSG'):continue
   loc,path=en('lookup/id/'+gid);paths.append(path)
   if isinstance(loc,dict) and loc.get('display_name')==symbol:ids.append(gid)
 complete=bool(ids)
 for gid in sorted(set(ids)):
  obj,path=en('homology/id/human/'+gid,{'target_species':'canis_lupus_familiaris','type':'orthologues','sequence':'none'});paths.append(path);data=[x for x in obj.get('data',[]) if x.get('id')==gid] if isinstance(obj,dict) else []
  if not data:complete=False;continue
  for h in data[0].get('homologies',[]):
   d=h.get('target',{})
   if d.get('taxon_id')!=9615:continue
   dg=d['id'];links.append({'human_uniprot':acc,'human_ensembl':gid,'dog_ensembl':dg,'dog_taxon':9615,'dog_uniprot':dog_bridge(dg),'relation_type':h['type'],'evidence_tier':T1,'evidence_path':path,'source':'Ensembl Compara'})
 tier=T1 if links else UN;status='COMPARA_ORTHOLOG_PRESENT' if links else ('COMPARA_SUCCESS_EMPTY' if complete else 'API_OR_HUMAN_GENE_QUERY_INCOMPLETE')
 if not links and complete:
  for nid in refs(p,'GeneID'):
   obj,path=fetch('https://api.ncbi.nlm.nih.gov/datasets/v2/gene/id/'+nid+'/orthologs',{'taxon_filter':'9615'});paths.append(path)
   for rr in obj.get('reports',[]) if isinstance(obj,dict) else []:
    d=rr.get('gene',{})
    if str(d.get('tax_id'))=='9615' and any(x.get('method')=='NCBI Ortholog' for x in d.get('gene_groups',[])):
     did=(d.get('ensembl_gene_ids') or [''])[0];links.append({'human_uniprot':acc,'human_ncbi_gene_id':nid,'human_ensembl_ids':ids,'dog_ncbi_gene_id':d['gene_id'],'dog_ensembl_ids':d.get('ensembl_gene_ids',[]),'dog_uniprot':dog_bridge(did,str(d['gene_id'])),'dog_taxon':9615,'dog_symbol':d.get('symbol',''),'relation_type':'NCBI_Ortholog_cardinality_unspecified','evidence_tier':T2,'source':'NCBI Ortholog','evidence_path':path,'assembly_annotations':d.get('annotations',[])})
  if links:tier=T2;status='NCBI_ORTHOLOG_PRESENT_AFTER_COMPARA_EMPTY'
  else:status='NO_VERIFIED_DOG_ORTHOLOG_NOT_A_BIOLOGICAL_ABSENCE_CLAIM'
 out={'evidence_tier':tier,'ortholog_targets_json':js(links),'dog_canonical_uniprot':';'.join(sorted({x['dog_uniprot'] for x in links if x.get('dog_uniprot')})),'relation_type':';'.join(sorted({x['relation_type'] for x in links})),'evidence_paths':js(sorted(set(paths))),'orthology_status':status};atomic_json(file,out);return out

def bridge(raw):
 idx=warm(raw);old=old_maps();rows=[];resolved={};todo={}
 unique=raw[['protein_id_raw','gene_symbol_raw','protein_name_raw']].drop_duplicates()
 for r in unique.to_dict('records'):
  key=hashlib.sha256(js([r[k] for k in ['protein_id_raw','gene_symbol_raw','protein_name_raw']]).encode()).hexdigest()[:24];p,status,syms,method=canonical(r,idx);base={**r,'source_identity_key':key,'canonical_resolution_status':status,'human_gene_symbol_candidates_json':js(syms),'canonical_resolution_evidence':method,'human_canonical_taxon':tax(p) if p else '', 'human_canonical_uniprot':p['primaryAccession'] if p else '','ortholog_key':syms[0] if p and len(syms)==1 else '','stable_gene_id':';'.join('NCBIGene:'+x for x in refs(p,'GeneID')) or ';'.join(ensg(p)) if p else '','evidence_tier':UN,'strict_pair_eligible':False,'ortholog_targets_json':'[]','dog_canonical_uniprot':'','relation_type':'','evidence_paths':js([ENTRY_PROOF.get(p['primaryAccession'],'data/processed/gate1_5/incremental_uniprot_entries.json')]) if p else js(['data/processed/gate1_5/canonical_query_receipt.json']),'orthology_status':'HUMAN_CANONICAL_UNRESOLVED'}
  if p:
   ig=bool(re.fullmatch(r'(?:IGH[VDJC][A-Z0-9-]*|IGH[AGMDE][0-9]*(?:P[0-9]+)?|IG[KL][VJC][A-Z0-9-]*|IGLL[0-9]+)',syms[0],re.I))
   if ig:base.update(evidence_tier=IG,orthology_status='IMMUNOGLOBULIN_MULTILOCUS_EXCLUDED')
   else:todo[p['primaryAccession']]=p
  rows.append(base)
 print('Unique canonical input identities',len(rows),'unique orthology queries/reuses',len(todo),flush=True)
 with cf.ThreadPoolExecutor(max_workers=4) as ex:
  fut={ex.submit(orthology,p,old):acc for acc,p in todo.items()};n=0
  for f in cf.as_completed(fut):
   acc=fut[f]
   try:resolved[acc]=f.result()
   except Exception as err:resolved[acc]={'evidence_tier':UN,'orthology_status':'MAPPING_ENGINE_ERROR_RETAINED','orthology_error':str(err),'evidence_paths':'[]','ortholog_targets_json':'[]','dog_canonical_uniprot':'','relation_type':''}
   n+=1
   if n%100==0:print('Orthology materialized',n,'/',len(todo),flush=True)
 for r in rows:
  acc=r['human_canonical_uniprot']
  if acc in resolved:
   paths=json.loads(r['evidence_paths']);r.update(resolved[acc]);r['evidence_paths']=js(sorted(set(paths+json.loads(r['evidence_paths']))));r['strict_pair_eligible']=r['evidence_tier'] in [T1,T2]
  r['protein_accession_bridge_status']='GENE_ORTHOLOGY_ONLY_OR_PARTIAL_PROTEIN_ACCESSION' if r['strict_pair_eligible'] and not r['dog_canonical_uniprot'] else ('DOG_PROTEIN_ACCESSION_BRIDGED' if r['strict_pair_eligible'] else 'NOT_STRICTLY_PAIRED')
 out=pd.DataFrame(rows);out.to_csv(O/'ortholog_map_gate1_5_delta.tsv',sep='\t',index=False);print('Final delta',len(out),out.evidence_tier.value_counts().to_dict(),flush=True);return out
if __name__=='__main__':
 import argparse
 a=argparse.ArgumentParser();a.add_argument('--source',nargs='+',required=True);args=a.parse_args();raw=pd.concat([read(ROOT/f) for f in args.source],ignore_index=True).fillna('');bridge(raw)
