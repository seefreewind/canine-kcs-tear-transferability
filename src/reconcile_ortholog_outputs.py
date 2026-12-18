"""Reconcile live first-pass receipts with current primary-entry snapshots and family-only evidence."""
import json,hashlib
import pandas as pd
from common import RAW,OUT
entries={}
def walk(x):
 if isinstance(x,dict):
  if x.get('primaryAccession') and x.get('entryType','').startswith('UniProtKB'):entries[x['primaryAccession']]=x
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
registry=OUT/'uniprot_candidates.json'
if registry.exists():
 try:walk(json.loads(registry.read_text()))
 except (ValueError,UnicodeError):pass
for p in (RAW/'api_snapshots').glob('*.json'):
 if p.name.startswith('._'):continue
 try:walk(json.loads(p.read_text()))
 except (ValueError,UnicodeError):pass
probe=json.loads((OUT/'core_tree_probe.json').read_text()) if (OUT/'core_tree_probe.json').exists() else {}
targeted=json.loads((OUT/'bridge_targeted_receipt.json').read_text()) if (OUT/'bridge_targeted_receipt.json').exists() else {}
for file in ['anchor_families_audit.tsv','unified_ortholog_map.tsv']:
 d=pd.read_csv(OUT/file,sep='\t',dtype=str).fillna('')
 for i,r in d.iterrows():
  g=r.get('anchor')
  if g=='PRR4' and (OUT/'PRR4_locus_lookup.json').exists():
   loc=json.loads((OUT/'PRR4_locus_lookup.json').read_text())
   primary=[gid for gid,v in loc.items() if v.get('display_name')=='PRR4' and v.get('seq_region_name')=='12' and v.get('assembly_name')=='GRCh38']
   if primary:r=r.copy();r['human_ensembl']=';'.join(primary);d.loc[i,'human_ensembl']=r['human_ensembl']
  pr=probe.get(g,{}).get('all_dog_homologies',{}).get('data',[])
  tg=targeted.get(g,{})
  if g in ['KRT1','KRT5','TF'] and pr and all(not x.get('homologies') for x in pr) and tg.get('homologies_count',0)>0 and tg.get('canid_homologies') and all(x['target']['taxon_id']!=9615 for x in tg['canid_homologies']):
   d.loc[i,'verification_status']='TRUE_LINEAGE_ABSENCE_OR_UNANNOTATED_IN_DOG';d.loc[i,'mapping_status']='TRUE_LINEAGE_ABSENCE_OR_UNANNOTATED_IN_DOG'
   d.loc[i,'evidence']='Successful canonical ENSG Compara queries have no taxid9615 reference orthologue; unfiltered orthologues include dingo taxid286419. Annotation/Compara omission, NOT proof of lineage loss; dingo not substituted for dog. GeneTree API unavailable. See core_tree_probe.json and bridge_targeted_receipt.json.'
  if r.get('human_uniprot') and r.get('verification_status') in ['UNRESOLVED_ID_BRIDGE','TRUE_LINEAGE_ABSENCE_OR_UNANNOTATED_IN_DOG']:
   ids=[x for x in r.get('human_ensembl','').split(';') if x];verified=[]
   for gid in ids:
    url='https://rest.ensembl.org/homology/id/human/'+gid;params={'content-type':'application/json','target_species':'canis_lupus_familiaris','type':'orthologues','sequence':'none'}
    key=hashlib.sha256((url+json.dumps(params,sort_keys=True)).encode()).hexdigest()[:24]+'.json';pp=RAW/'api_snapshots'/key
    obj=json.loads(pp.read_text()) if pp.exists() else {}
    data=[z for z in obj.get('data',[]) if z.get('id')==gid]
    verified.append(bool(data) and all(not z.get('homologies') for z in data))
   if verified and all(verified) and not (g in ['KRT1','KRT5','TF'] and tg.get('canid_homologies')):
    d.loc[i,'mapping_status']='TRUE_LINEAGE_ABSENCE_OR_UNANNOTATED_IN_DOG';d.loc[i,'verification_status']='TRUE_LINEAGE_ABSENCE_OR_UNANNOTATED_IN_DOG'
    d.loc[i,'evidence']='Canonical human UniProt GeneId -> ENSG; successful Compara query returned no canine reference orthologue. Category includes unannotated/Compara omission; NOT proof of evolutionary gene loss. Canonical GeneTree validation unavailable; symbol-based alias tree is not used as proof.'
  if g not in ['LCN1','Can f 1']:continue
  h=entries.get(r.get('human_uniprot'),{});c=entries.get(r.get('dog_uniprot'),{})
  hf={x['id'] for x in h.get('uniProtKBCrossReferences',[]) if x['database']=='InterPro'};cf={x['id'] for x in c.get('uniProtKBCrossReferences',[]) if x['database']=='InterPro'}
  if hf&cf and r.get('verification_status')!='COMPARA_VERIFIED_ORTHOLOG':
   d.loc[i,'verification_status']='PARALOG_OR_FAMILY_HOMOLOG';d.loc[i,'mapping_status']='PARALOG_OR_FAMILY_HOMOLOG';d.loc[i,'relation_type']='unmapped'
   d.loc[i,'evidence']='Shared InterPro '+','.join(sorted(hf&cf))+'; family homology only, no claim of one-to-one orthology or functional substitution'
 d.to_csv(OUT/file,sep='\t',index=False)
(OUT/'uniprot_candidates.json').write_text(json.dumps({'all_current_entries':list(entries.values())},indent=2))
print('Current primary entries archived',len(entries))
# Coverage excludes actual antibody loci only, not immunoglobulin-superfamily adhesion proteins.
import re
antibody_gene=re.compile(r'^(?:IGH[VDJC][A-Z0-9-]*|IGH[AGMDE][0-9]*(?:P[0-9]+)?|IG[KL][VJC][A-Z0-9-]*)$',re.I)
antibody_name=re.compile(r'immunoglobulin\s+(?:heavy|light|kappa|lambda|gamma|alpha|mu|delta|epsilon)|immunoglobulin.*(?:constant|variable|chain)',re.I)
d=pd.read_csv(OUT/'unified_ortholog_map.tsv',sep='\t',dtype=str).fillna('')
d['is_immunoglobulin']=[bool(antibody_gene.fullmatch(r.get('anchor') or r.get('gene_symbol_raw','')) or antibody_name.search(r.get('protein_name_raw',''))) for r in d.to_dict('records')]
wrong=(~d.is_immunoglobulin) & (d.mapping_status=='IG_VARIABLE_OR_CONSTANT_MULTILOCUS') & (d.cohort_id!='')
d.loc[wrong,'mapping_status']='UNRESOLVED_ID_BRIDGE'
d.loc[wrong,'verification_status']='UNRESOLVED_ID_BRIDGE'
d.loc[wrong,'evidence']='Not an antibody locus; immunoglobulin-superfamily membership does not exclude from mapping denominator. Orthology unresolved unless separately verified.'
d.to_csv(OUT/'unified_ortholog_map.tsv',sep='\t',index=False)
coverage=[]
co=d[d.cohort_id!=''] if 'cohort_id' in d else d.iloc[:0]
for cohort,dd in co.groupby('cohort_id'):
 keys=['protein_id_raw','gene_symbol_raw','protein_name_raw','source_species']
 units=[]
 for key,g in dd.groupby(keys,dropna=False):
  ig=bool(g.is_immunoglobulin.any());mapped=bool((g.mapping_status=='COMPARA_VERIFIED_ORTHOLOG').any())
  units.append((ig,mapped))
 eligible=sum(not ig for ig,mp in units);mapped=sum(not ig and mp for ig,mp in units)
 coverage.append(dict(cohort_id=cohort,protein_count=len(units),non_ig_total=eligible,mapped_count=mapped,mapping_coverage_percent=round(100*mapped/eligible,3) if eligible else 0))
pd.DataFrame(coverage).to_csv(OUT/'mapping_coverage.tsv',sep='\t',index=False)
print('Coverage recomputed',len(coverage),'cohorts; antibody-specific denominator')
