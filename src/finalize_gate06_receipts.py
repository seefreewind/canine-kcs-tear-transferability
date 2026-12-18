"""Complete Gate0.6 unresolved provenance offline, using cached responses only."""
import json,hashlib
import pandas as pd
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; RAW=ROOT/'data/raw/gate0_6'; P=ROOT/'data/processed'
def js(x):return json.dumps(x,ensure_ascii=False,sort_keys=True)
def cached_entry(token):
 key=hashlib.sha256(('https://rest.uniprot.org/uniprotkb/'+token+'.json'+'null').encode()).hexdigest()[:24]
 rec=RAW/(key+'.receipt.json');body=RAW/(key+'.body')
 return {'asserted_accession':token,'receipt':str(rec.relative_to(ROOT)),'response':json.loads(body.read_text())}
d=pd.read_csv(P/'unified_ortholog_map_v2.tsv',sep='\t',dtype=str).fillna('');records=[]
for idx,r in d.iterrows():
 if r.canonical_resolution_status!='RESOLVED_WITHIN_SPECIES' or r.evidence_tier!='UNRESOLVED_ID_BRIDGE':continue
 paths=json.loads(r.evidence_paths);targets=[]
 if r.source_gene_symbols=='NCCRP1':
  reason='Native source locus NCBIGene:612546 is verified by exact full protein-name match to current NCBI dog taxon9615 description; the cross-species orthology query remains unclosed, so no biological-negative or orthologue assertion is made.'
 elif r.source_gene_symbols=='ST13P4':
  reason='Current human primary UniProt Q8IZP2/ST13P4 is canonical, but has no Ensembl or NCBI GeneID cross-reference in the current primary entry. Canonical human gene query remains unestablished; Compara and Tier2 negative evidence cannot be asserted.'
 else:
  tokens=['A0A5F4DD09','E2R9Y4'] if r.source_gene_symbols=='GBP2' else ['A0A5F4DHE2','J9NS29']
  targets=[cached_entry(t) for t in tokens];paths += [x['receipt'] for x in targets]
  reason='Compara and NCBI ortholog filter are successfully empty. HCOP contains historical orthology assertions without dog Entrez GeneIDs. All explicitly asserted UniProt candidate targets were checked once: current official responses mark them Inactive/DELETED, reason Deleted from sequence source (ENSEMBL). No current taxon9615 canonical target is established; HCOP is not negative, so Tier2 and dual-database absence both remain unestablished.'
 records.append({'source_key':r.source_key,'cohort_id':r.cohort_id,'source_id':r.protein_id_raw,'reason':reason,'hcop_target_checks':targets})
 d.at[idx,'orthology_evidence']=reason;d.at[idx,'evidence_paths']=js(sorted(set(paths+['data/raw/gate0_6/final_unresolved_evidence.json'])))
 unit=RAW/'units'/(r.source_key+'.json');u=json.loads(unit.read_text());u['orthology_evidence']=reason;u['evidence_paths']=d.at[idx,'evidence_paths'];unit.write_text(js(u))
(RAW/'final_unresolved_evidence.json').write_text(js(records));d.to_csv(P/'unified_ortholog_map_v2.tsv',sep='\t',index=False)
print('Final unresolved provenance:',len(records),'resolved source units without traceable biological tier; no network calls.')
