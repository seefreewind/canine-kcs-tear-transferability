from pathlib import Path
import json,hashlib,sys
import pandas as pd
R=Path(__file__).resolve().parents[1];O=R/'data/processed/gate1_5'
sys.path.insert(0,str(R/'src'))
def read(n):return pd.read_csv(O/n,sep='\t',dtype=str).fillna('')
def truth(v):return str(v).lower() in ['true','1','yes']
def test_history_is_unchanged():
 for filename,digest in json.loads((O/'historical_manifest_fingerprints.json').read_text()).items():
  p=R/'manifests'/filename;assert hashlib.sha256(p.read_bytes()).hexdigest()==digest
  for name,h in json.loads(p.read_text()).items():assert hashlib.sha256((R/name).read_bytes()).hexdigest()==h

def test_new_cohort_contracts():
 d=read('new_cohort_registry.tsv');assert d.cohort_id.is_unique
 for x in d.itertuples():
  assert int(x.n_sig_up)>=1 and int(x.n_sig_down)>=1
  assert int(x.n_cases)>0 and int(x.n_controls)>0
  assert all(truth(getattr(x,k)) for k in ['healthy_control_verified','human_tear_verified','lcms_discovery_verified','bidirectional_verified'])
  assert x.subtype_group in ['A','B','C'] and x.parent_study_id and x.source_threshold and x.threshold_evidence
  p=R/x.source_table_path;assert hashlib.sha256(p.read_bytes()).hexdigest()==x.source_table_sha256

def test_four_states_require_evidence():
 d=read('cohort4state_long.tsv')
 assert set(d.four_state)<={'SIG_UP','SIG_DOWN','QUANTIFIED_NS','NOT_DETECTED_OR_NOT_REPORTED'}
 x=d[d.four_state.eq('QUANTIFIED_NS')]
 assert x.full_table_verified.map(truth).all() and x.state_evidence.ne('').all() and x.full_table_evidence.ne('').all()
 if 'observation_status' in x:assert not x.observation_status.eq('QUANTIFIED_NO_CONTRAST_TEST').any()
 assert not d.duplicated(['cohort_id','protein_id_raw','gene_symbol_raw','protein_name_raw']).any()

def test_stage_manifest():
 m=json.loads((R/'manifests/gate1_5_sha256.json').read_text());assert m
 for name,h in m.items():assert hashlib.sha256((R/name).read_bytes()).hexdigest()==h
 files={str(p.relative_to(R)) for p in O.rglob('*') if p.is_file() and not p.name.startswith('._')}
 assert files<=set(m)

def test_deterministic_replay():
 import gate1_5_reintegrate as integration
 import gate1_5_cross_species_audit as cross
 for module in [integration,cross]:
  a=module.replay();b=module.replay();assert a==b
  for filename,payload in a.items():assert (O/filename).read_bytes()==payload

def test_incremental_mapping_never_guesses_a_multilocus_gene():
 d=read('ortholog_map_gate1_5_delta.tsv')
 assert set(d.canonical_resolution_status)<={'RESOLVED_UNIQUE_HUMAN_GENE','AMBIGUOUS_HUMAN_MULTILOCUS_OR_GROUP','UNRESOLVED_HUMAN_CANONICAL_ID','PARTIALLY_RESOLVED_GROUP_NOT_UNIQUE'}
 # Only entries independently canonicalized to one human gene may be paired.
 if 'strict_pair_eligible' in d:
  paired=d[d.strict_pair_eligible.map(truth)]
  assert paired.canonical_resolution_status.eq('RESOLVED_UNIQUE_HUMAN_GENE').all()
  assert paired.evidence_tier.isin(['TIER1_ENSEMBL_COMPARA','TIER2_NCBI_OR_HCOP_ORTHOLOG']).all()

def test_four_state_parent_counts_do_not_double_count_subgroups():
 d=read('canine_kcs_and_anchors_4state_matrix.tsv')
 keys=['panel_kind','panel_label','scope_analysis','subtype_group','source_sensitivity']
 assert not d.duplicated(keys).any()
 for r in d.itertuples():
  count=sum(int(getattr(r,k)) for k in ['n_SIG_UP','n_SIG_DOWN','n_QUANTIFIED_NS','n_NOT_DETECTED_OR_NOT_REPORTED','n_PARENT_SIG_CONFLICT'])
  assert count==int(r.parent_state_denominator)
  assert int(r.actual_human_measured_or_sig_parent_count)<=int(r.parent_state_denominator)

def test_probabilities_and_fdr():
 d=pd.read_csv(O/'concordance_permutation_tests.tsv',sep='\t')
 pcols=[c for c in d if c.startswith('p_')]
 assert pcols
 for c in pcols:
  x=pd.to_numeric(d[c],errors='coerce');assert x.dropna().between(0,1).all()
  qcol='fdr_'+c[2:]
  if qcol in d:
   q=pd.to_numeric(d[qcol],errors='coerce');mask=x.notna()
   assert q[mask].notna().all() and (q[mask]+1e-12>=x[mask]).all()


def test_compartment_annotations_are_traceable_and_fdr_valid():
 d=read('protein_compartment_annotations.tsv');digests={}
 for r in d.itertuples():
  if r.annotation_source_path:
   p=R/r.annotation_source_path
   if str(p) not in digests:digests[str(p)]=hashlib.sha256(p.read_bytes()).hexdigest()
   assert digests[str(p)]==r.annotation_source_sha256
   assert r.annotation_entry_jsonpath
  assert isinstance(json.loads(r.evidence_json),list)
 obj=json.loads((O/'flux_and_leakage_decoupling.json').read_text())
 for group in obj['group_results']:
  for t in group['tests']:
   p=t['p_value'];q=t.get('q_value')
   if p is not None:assert 0<=p<=1 and q is not None and p-1e-12<=q<=1
