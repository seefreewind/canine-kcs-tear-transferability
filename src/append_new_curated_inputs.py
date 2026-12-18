"""Append late-frozen cohorts only; reuse already validated per-gene map rows."""
import json,re,concurrent.futures as cf
import pandas as pd
from build_ortholog_map import OUT,resolve_unit,resolve_cached,search,idmap,ENTRIES,ENTRY_LABELS,homolog,RAW,hashlib
p=OUT/'unified_ortholog_map.tsv';d=pd.read_csv(p,sep='\t',dtype=str).fillna('')
keys=['cohort_id','protein_id_raw','gene_symbol_raw','protein_name_raw','source_species']
known=set(d[keys].itertuples(index=False,name=None));cache={}
for g,f in d.groupby('anchor'):
 if not g:continue
 anchors=f[f.cohort_id=='']
 cols=[c for c in f.columns if c not in keys+['accession_actual_taxid','resolved_input_gene','is_immunoglobulin']]
 cache[g]=(anchors if len(anchors) else f)[cols].drop_duplicates().to_dict('records')
new=[]
for path in (OUT/'curated_cohorts').glob('*.tsv'):
 if path.name.startswith('._'):continue
 frame=pd.read_csv(path,sep='\t',dtype=str).fillna('')
 for _,r in frame[['protein_id_raw','gene_symbol_raw','protein_name_raw','species']].drop_duplicates().iterrows():
  key=(path.stem,r.protein_id_raw,r.gene_symbol_raw,r.protein_name_raw,r.species)
  if key not in known:new.append((key,r));known.add(key)
labels=sorted({t for _,u in new for t in re.split('[;| ]',u.protein_id_raw) if re.fullmatch(r'[A-Z0-9]+_[A-Z0-9]+',t)})
if labels:
 rr=idmap(labels,source='UniProtKB_AC-ID')
 for item in rr:
  ent=item.get('to',{})
  if isinstance(ent,dict) and ent.get('primaryAccession'):
   ENTRIES[ent['primaryAccession']]=ent;ENTRY_LABELS[item.get('from','')]=ent
 (OUT/'source_entryname_idmapping_receipt.json').write_text(json.dumps({'source':'UniProtKB_AC-ID','input_ids':labels,'results':rr,'batch_result_state':'RESULTS_AVAILABLE' if rr else 'EMPTY_OR_UNAVAILABLE; consult API receipts; no absence inferred','fallback':'Official individual entry-name lookup when batch does not resolve an input'},indent=2))
units=[(u.protein_id_raw,u.gene_symbol_raw,u.protein_name_raw,u.species) for _,u in new]
with cf.ThreadPoolExecutor(max_workers=5) as pool:resolved={u:(g,tax) for u,g,tax in pool.map(resolve_unit,units)}
original_gene=__import__('build_ortholog_map').gene
def source_aware_gene(g,tax):
 if tax==9606:
  known=[p for p in list(ENTRIES.values()) if p.get('organism',{}).get('taxonId')==9606 and __import__('build_ortholog_map').sym(p)==g]
  if known:return sorted(known,key=__import__('build_ortholog_map').rank)
 return original_gene(g,tax)
__import__('build_ortholog_map').gene=source_aware_gene
needed=sorted({g for g,tax in resolved.values() if g and g not in cache and not re.fullmatch(r'(?:IGH[VDJC][A-Z0-9-]*|IGH[AGMDE][0-9]*(?:P[0-9]+)?|IG[KL][VJC][A-Z0-9-]*)',g,re.I)})
print('Late source units',len(new),'new gene units',len(needed),flush=True)
# Prefetch official Compara targets and bridge all canine gene IDs in one API job.
with cf.ThreadPoolExecutor(max_workers=5) as pool:hh=list(pool.map(homolog,needed))
target_ids=sorted({h['target']['id'] for ids,hom in hh for h in hom})
if target_ids:
 mapped=idmap(target_ids)
 if mapped is not None:
  for gid in target_ids:
   key=hashlib.sha256(gid.encode()).hexdigest()[:24]
   path=RAW/'api_snapshots'/('idmapping_'+key+'.json')
   if not path.exists():path.write_text(json.dumps({'results':[m for m in mapped if m.get('from')==gid],'batch_source_ids':target_ids,'derived_bridge_cache':True,'mapping_attempt_state':'BATCH_RESULTS_AVAILABLE' if mapped else 'BATCH_RESPONSE_UNAVAILABLE_FALLBACK_GENE_SEARCH'}))
print('Prefetched Compara targets',len(target_ids),flush=True)
with cf.ThreadPoolExecutor(max_workers=5) as pool:
 for gene,rr in zip(needed,pool.map(resolve_cached,needed)):cache[gene]=rr
added=[]
for key,u in new:
 unit=(u.protein_id_raw,u.gene_symbol_raw,u.protein_name_raw,u.species);g,tax=resolved[unit]
 if not g:
  base=re.sub(r'\s+isoform\s+\S+$','',u.protein_name_raw,flags=re.I)
  if base!=u.protein_name_raw:
   rr=search(f'(organism_id:9615) AND (protein_name:"{base}")');gg={next((z['geneName']['value'] for z in x.get('genes',[]) if 'geneName' in z),'') for x in rr};gg.discard('')
   if len(gg)==1:g=next(iter(gg))
 ig=bool(re.search(r'immunoglobulin.*(?:heavy|light|constant|variable|gamma|chain)',u.protein_name_raw,re.I) or re.fullmatch(r'(?:IGH[VDJC][A-Z0-9-]*|IGH[AGMDE][0-9]*(?:P[0-9]+)?|IG[KL][VJC][A-Z0-9-]*)',g,re.I))
 if ig:rr=[dict(anchor=g,relation_type='unmapped',verification_status='IG_VARIABLE_OR_CONSTANT_MULTILOCUS')]
 elif g:
  if g not in cache:cache[g]=resolve_cached(g)
  rr=cache[g]
 else:rr=[dict(anchor='',relation_type='unmapped',verification_status='UNRESOLVED_ID_BRIDGE',evidence='Source accession/name could not be normalized from official UniProt')]
 for row in rr:
  added.append({**row,**dict(zip(keys,key)),'accession_actual_taxid':tax,'mapping_status':row.get('mapping_status',row.get('verification_status',''))})
pd.concat([d,pd.DataFrame(added)],ignore_index=True).to_csv(p,sep='\t',index=False)
(OUT/'late_cohort_mapping_receipt.json').write_text(json.dumps([{'key':k,'gene_raw':u.gene_symbol_raw} for k,u in new],indent=2))
print('Added late units',len(new),'mapping rows',len(added))
