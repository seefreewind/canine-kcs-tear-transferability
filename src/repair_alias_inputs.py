"""Affected-unit canonical-symbol repair from current UniProt primary entries only."""
import json,re,concurrent.futures as cf
import pandas as pd
from build_ortholog_map import OUT,resolve_cached,sym
p=OUT/'unified_ortholog_map.tsv';d=pd.read_csv(p,sep='\t',dtype=str).fillna('')
entries={x['primaryAccession']:x for rr in json.loads((OUT/'uniprot_candidates.json').read_text()).values() for x in rr}
entries.update({x['uniProtkbId']:x for x in list(entries.values()) if x.get('uniProtkbId')})
label_receipt=OUT/'source_entryname_idmapping_receipt.json'
if label_receipt.exists():
 for m in json.loads(label_receipt.read_text()).get('results',[]):
  if isinstance(m.get('to'),dict) and m['to'].get('primaryAccession'):entries[m.get('from','')]=m['to']

fields=['cohort_id','protein_id_raw','gene_symbol_raw','protein_name_raw','source_species','accession_actual_taxid']
cache={}
for g,f in d.groupby('anchor'):
 if not g:continue
 anchors=f[f.cohort_id==''];cols=[c for c in f.columns if c not in fields+['resolved_input_gene','is_immunoglobulin','input_resolution_evidence']]
 cache[g]=(anchors if len(anchors) else f)[cols].drop_duplicates().to_dict('records')
def norm_name(v):return re.sub(r'\s+',' ',v.strip()).casefold()
def actual_genes(pp,raw_symbol=''):
 all_genes=set();matched=set()
 for p in pp:
  for g in p.get('genes',[]):
   name=g.get('geneName',{}).get('value','')
   if not name:continue
   all_genes.add(name)
   aliases=[name]+[x.get('value','') for x in g.get('synonyms',[])]
   if raw_symbol and any(x.casefold()==raw_symbol.casefold() for x in aliases):matched.add(name)
 return matched or all_genes

def entry_names(p):
 desc=p.get('proteinDescription',{});out=[]
 for block in [desc.get('recommendedName',{})]+desc.get('alternativeNames',[])+desc.get('submissionNames',[]):
  if block.get('fullName',{}).get('value'):out.append(block['fullName']['value'])
  out.extend(z['value'] for z in block.get('shortNames',[]) if z.get('value'))
 return out
name_index={}
for ent in entries.values():
 tax=ent.get('organism',{}).get('taxonId');g=sym(ent)
 if tax not in [9606,9615] or not g:continue
 for name in entry_names(ent):name_index.setdefault((tax,norm_name(name)),[]).append(ent)
affected={};ambiguous={};receipts=[];normalization_evidence={}
for key,f in d[d.cohort_id!=''].groupby(fields[:-1],dropna=False):
 source=f.iloc[0];tokens=re.split('[;| ]',source.protein_id_raw);pp=[entries[t.split('-')[0]] for t in tokens if t.split('-')[0] in entries]
 pp=[x for x in pp if x.get('organism',{}).get('taxonId') in [9606,9615]]
 genes=actual_genes(pp,source.gene_symbol_raw)
 evidence='current UniProt primary geneName of source accession, raw symbol retained'
 if not genes and not source.protein_id_raw and not source.gene_symbol_raw and source.protein_name_raw:
  tax=9615 if re.search('canis|dog|canine',source.source_species,re.I) else 9606
  pp=name_index.get((tax,norm_name(source.protein_name_raw)),[])
  evidence='Exact normalized current UniProt recommended/alternative protein name, source taxon matched, unique gene; raw fields retained'
  if not pp and tax==9615:
   pp=name_index.get((9606,norm_name(source.protein_name_raw)),[])
   evidence='Exact current HUMAN canonical recommended/alternative protein name identifies reference gene; canine transfer status reused from official Compara dictionary; source species and accession taxon NOT inferred from human reference'
  genes=actual_genes(pp,source.gene_symbol_raw)
 if len(genes)>1:
  ambiguous[key]=sorted(genes)
  receipts.append(dict(cohort_id=source.cohort_id,protein_id_raw=source.protein_id_raw,distinct_source_genes=sorted(genes),evidence='Source protein group spans multiple current primary genes; first accession is not selected silently'))
  continue
 if len(genes)!=1:
  if source.get('mapping_status') in ['IG_VARIABLE_OR_CONSTANT_MULTILOCUS','UNRESOLVED_ID_BRIDGE'] and source.gene_symbol_raw and re.match(r'^IG(?:SF|LON)',source.gene_symbol_raw,re.I):genes={source.gene_symbol_raw}
  else:continue
 canon=next(iter(genes))
 if canon and canon!=source.anchor:
  affected[key]=(canon,source);normalization_evidence[key]=evidence
  receipts.append(dict(cohort_id=source.cohort_id,protein_id_raw=source.protein_id_raw,source_symbol=source.gene_symbol_raw,canonical_symbol=canon,primary_accessions=[x['primaryAccession'] for x in pp],evidence=evidence))
needed=sorted({c for c,s in affected.values() if c not in cache})
print('Canonical source repair: changed',len(affected),'ambiguous',len(ambiguous),'new canonical targets',needed,flush=True)
if needed:
 with cf.ThreadPoolExecutor(max_workers=5) as pool:
  for g,rr in zip(needed,pool.map(resolve_cached,needed)):cache[g]=rr
result=[]
for _,r in d.iterrows():
 key=tuple(r[k] for k in fields[:-1])
 if key in ambiguous:
  rr=r.to_dict();rr.update(mapping_status='UNRESOLVED_ID_BRIDGE',verification_status='UNRESOLVED_ID_BRIDGE',relation_type='unmapped',evidence='Ambiguous source protein group across current primary genes '+','.join(ambiguous[key])+'; source group retained, no first-accession transfer',resolved_input_gene=';'.join(ambiguous[key]))
  result.append(rr)
 elif key not in affected:result.append(r.to_dict())
for key,(canon,source) in affected.items():
 for r in cache[canon]:
  result.append({**r,**{k:source.get(k,'') for k in fields},'mapping_status':r.get('mapping_status',r.get('verification_status','')),'resolved_input_gene':canon,'input_resolution_evidence':normalization_evidence[key]})
pd.DataFrame(result).to_csv(p,sep='\t',index=False)
(OUT/'alias_normalization_receipt.json').write_text(json.dumps(receipts,indent=2))
print('Source-unit alias corrections',len(affected),'new canonical gene targets',len(needed))
x=pd.read_csv(p,sep='\t',dtype=str).fillna('')
for i,r in x.iterrows():
 if not r.get('cohort_id'):continue
 tokens=re.split('[;| ]',r.get('protein_id_raw',''));pp=[entries[t.split('-')[0]] for t in tokens if t.split('-')[0] in entries]
 taxa={str(z.get('organism',{}).get('taxonId','')) for z in pp if z.get('organism',{}).get('taxonId')}
 if taxa:x.loc[i,'accession_actual_taxid']=';'.join(sorted(taxa))
blank=x.evidence.fillna('')==''
x.loc[blank & (x.mapping_status=='UNRESOLVED_ID_BRIDGE'),'evidence']='Source ID/gene or retrieved official recommended/alternative protein names did not uniquely identify a current human reference gene and canine bridge. API failures are not no-homology evidence; raw fields and API receipts retained.'
x.loc[blank & (x.mapping_status=='IG_VARIABLE_OR_CONSTANT_MULTILOCUS'),'evidence']='Actual immunoglobulin heavy/light/constant/variable-chain source; multiple loci, excluded from non-Ig transfer denominator.'
x.to_csv(p,sep='\t',index=False)
# Keep the complete current normalization receipt across idempotent passes.
normalized=[]
for key,f in x[(x.cohort_id!='') & (x.resolved_input_gene.fillna('')!='')].groupby(fields[:-1],dropna=False):
 r=f.iloc[0];canonical=sorted({g for v in f.resolved_input_gene for g in str(v).split(';') if g})
 normalized.append({**dict(zip(fields[:-1],key)),'canonical_gene_candidates':canonical,'accession_actual_taxid':r.accession_actual_taxid,'mapping_statuses':sorted(set(f.mapping_status)),'evidence':r.get('input_resolution_evidence','') or 'Current primary UniProt entry geneName/official synonyms or exact normalized canonical protein name; multiple primary genes remain ambiguous; raw source fields and source taxon retained'})
(OUT/'alias_normalization_receipt.json').write_text(json.dumps(normalized,indent=2))
