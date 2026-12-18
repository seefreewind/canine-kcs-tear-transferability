from pathlib import Path
import hashlib,json
import pandas as pd
R=Path(__file__).resolve().parents[1];O=R/'data/processed/gate2'
def test_historical_manifest_bytes_unchanged():
 for name,digest in json.loads((O/'historical_manifest_fingerprints.json').read_text()).items():
  assert hashlib.sha256((R/name).read_bytes()).hexdigest()==digest

def test_gate2_manifest_exhaustive_and_correct():
 m=json.loads((R/'manifests/gate2_sha256.json').read_text());assert m
 for name,digest in m.items():assert hashlib.sha256((R/name).read_bytes()).hexdigest()==digest,name
 files={str(p.relative_to(R))for d in [O,R/'data/raw/gate2']for p in d.rglob('*')if p.is_file()and not p.name.startswith('._')}
 assert files<=set(m)

def test_required_deliverables_exist():
 for n in ['target_panel_sequences.tsv','sequence_epitope_conservation.tsv','predicted_epitope_segments.tsv','translational_triage_master.tsv','comparison_vs_2025_paradigm.tsv','veterinary_clinical_assay_guide.tsv']:
  d=pd.read_csv(O/n,sep='\t',dtype=str).fillna('');assert len(d)>0,n

def test_authoritative_canonical_selection_regression():
 d=pd.read_csv(O/'target_panel_sequences.tsv',sep='\t',dtype=str).fillna('')
 p=d[d.is_primary_for_analysis.str.lower().eq('true')]
 human=p[p.taxon.eq('9606')];assert len(human)>0
 assert human.sequence_role.eq('CANONICAL_UNIPROT').all()
 lcn=p[p.target_label.eq('LCN1')]
 assert set(lcn.loc[lcn.taxon.eq('9606'),'protein_accession'])=={'P31025'}
 assert set(lcn.loc[lcn.taxon.eq('9615'),'protein_accession'])=={'O18873'}
