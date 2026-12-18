"""144 mutually exclusive original non-Ig failures; repairs are a separate outcome."""
import json
from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
KEYS=['cohort_id','protein_id_raw','gene_symbol_raw','protein_name_raw','source_species']
def diagnose(v2=None,old=None):
 p=ROOT/'data/processed'
 if old is None:old=pd.read_csv(p/'unified_ortholog_map.tsv',sep='\t',dtype=str).fillna('')
 if v2 is None:v2=pd.read_csv(p/'unified_ortholog_map_v2.tsv',sep='\t',dtype=str).fillna('')
 lookup={tuple(r[k] for k in KEYS):r for r in v2.to_dict('records')};out=[]
 for key,g in old[old.cohort_id!=''].groupby(KEYS,dropna=False):
  if g.is_immunoglobulin.str.lower().eq('true').any() or g.mapping_status.eq('COMPARA_VERIFIED_ORTHOLOG').any():continue
  r=lookup[key];tier=r['evidence_tier'];resolved=r['canonical_resolution_status']=='RESOLVED_WITHIN_SPECIES'
  if tier=='IG_MULTILOCUS' or r['canonical_resolution_status']=='EXCLUDED_CONTAMINANT_OR_FRAGMENT':bucket='D';why=r.get('contamination_evidence','')
  elif resolved and tier=='TIER2_NCBI_OR_HCOP_ORTHOLOG' and r['compara_status']=='SUCCESS_EMPTY':bucket='B';why='Source canonical resolved; successful empty Compara query; positive official dog taxid9615 NCBI/HCOP orthology assertion'
  elif resolved and tier in ['TRUE_ABSENCE_OR_UNANNOTATED_IN_DOG','TIER3_PARALOG_OR_FAMILY_ONLY']:bucket='C';why=r['orthology_evidence']
  else:bucket='A';why='Canonical/identifier or orthology-query engineering gap: '+r['canonical_resolution_evidence']+'; '+r['orthology_evidence']
  status='REPAIRED_TIER1' if tier=='TIER1_ENSEMBL_COMPARA' else ('REPAIRED_TIER2' if tier=='TIER2_NCBI_OR_HCOP_ORTHOLOG' else ('ENGINEERING_UNCLOSED' if tier=='UNRESOLVED_ID_BRIDGE' else 'BIOLOGICAL_OR_EXCLUSION_CLASSIFIED'))
  out.append({**dict(zip(KEYS,key)),'source_key':r['source_key'],'initial_bucket':bucket,'original_bucket':bucket,'diagnostic_reason':why,'canonical_resolution_status':r['canonical_resolution_status'],'source_canonical_uniprot':r['source_canonical_uniprot'],'source_canonical_gene_id':r['source_canonical_gene_id'],'source_canonical_taxon':r['source_canonical_taxon'],'source_hit_taxon':r['source_hit_taxon'],'legacy_statuses':';'.join(sorted(set(g.mapping_status))),'repair_status':status,'final_evidence_tier':tier,'compara_status':r['compara_status'],'ncbi_status':r['ncbi_status'],'hcop_status':r['hcop_status'],'contamination_evidence':r.get('contamination_evidence',''),'evidence_paths':r['evidence_paths']})
 d=pd.DataFrame(out);assert len(d)==144,(len(d),'not original593−449')
 d.to_csv(ROOT/'reports/unmapped_diagnostics.tsv',sep='\t',index=False)
 print('Original144 diagnostic buckets',d.initial_bucket.value_counts().to_dict(),flush=True)
 return d
if __name__=='__main__':diagnose()
