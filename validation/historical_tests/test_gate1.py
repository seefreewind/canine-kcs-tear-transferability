from pathlib import Path
import json,hashlib,sys
import pandas as pd
import numpy as np
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'data/processed/gate1'
sys.path.insert(0,str(ROOT/'src'))
def tsv(name):return pd.read_csv(OUT/name,sep='\t',dtype=str).fillna('')
def test_waiver_preserves_original_status():
 w=json.loads((ROOT/'manifests/gate0_6_waiver.json').read_text())
 assert set(w['genes'])=={'CST1','CST4','GBP2','ST13P4','NCCRP1'} and len(w['records'])==5
 assert all(r['evidence_tier']=='UNRESOLVED_ID_BRIDGE' for r in w['records'])
 for name,digest in w['historical_manifests'].items():assert hashlib.sha256((ROOT/'manifests'/name).read_bytes()).hexdigest()==digest

def test_gate1_manifest():
 m=json.loads((ROOT/'manifests/gate1_sha256.json').read_text());assert m
 for path,digest in m.items():assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==digest
 files={str(p.relative_to(ROOT)) for p in OUT.rglob('*') if p.is_file() and not p.name.startswith('._')}
 assert files<=set(m)

def test_design_complete():
 d=pd.read_csv(OUT/'cohort_design_matrix.csv',dtype=str).fillna('');r=pd.read_csv(ROOT/'data/processed/cohort_registry.tsv',sep='\t',dtype=str)
 assert d.cohort_id.is_unique and set(d.cohort_id)==set(r.cohort_id)
 assert d.parent_study_id.ne('').all()
 for prefix in ['Perumal2016','Soria2017']:
  x=d[d.cohort_id.str.startswith(prefix)];assert x.parent_study_id.nunique()==1

def test_permutation_probabilities():
 d=pd.read_csv(OUT/'concordance_permutation_tests.tsv',sep='\t')
 pcols=[c for c in d if c.startswith('p_')]
 assert pcols
 for c in pcols:
  x=pd.to_numeric(d[c],errors='coerce').dropna();assert x.between(0,1).all()

def test_flux_analytic_boundaries():
 from gate1_compartment_flux_decoupling import flux_ratio,critical_fraction_fold
 import pytest,math
 assert flux_ratio(1,.64)==.64
 assert critical_fraction_fold(.64)==1.5625
 assert flux_ratio(critical_fraction_fold(.64),.64)==1
 assert flux_ratio(0,.64)==0 and math.isinf(critical_fraction_fold(0))
 with pytest.raises(ValueError):flux_ratio(-1,.64)

def test_permutation_replay_and_fdr():
 import gate1_cross_species_concordance as analysis
 a=analysis.replay();b=analysis.replay()
 assert a==b
 d=pd.read_csv(OUT/'concordance_permutation_tests.tsv',sep='\t')
 for pcol in [c for c in d if c.startswith('p_')]:
  qcol='fdr_'+pcol[2:];assert qcol in d
  p=pd.to_numeric(d[pcol],errors='coerce');q=pd.to_numeric(d[qcol],errors='coerce');mask=p.notna()
  assert q[mask].notna().all() and (q[mask]+1e-12>=p[mask]).all()

def test_compartment_evidence_traceable():
 d=tsv('protein_compartment_annotations.tsv')
 assert len(d)>0 and d.source_path.ne('').all() and d.source_sha256.ne('').all()
 for row in d.itertuples():
  p=Path(row.source_path);p=p if p.is_absolute() else ROOT/p
  assert p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==row.source_sha256
  assert row.annotation_entry_jsonpath and row.evidence_json

def test_parent_votes_and_symbol_keys():
 d=tsv('gene_direction_evidence.tsv');assert len(d)==617
 strict=d[d.strict_pair_eligible.str.lower().eq('true')]
 assert strict.ortholog_key.eq(strict.human_gene_symbol).all()
 h=tsv('human_subtype_consensus.tsv')
 for r in h.itertuples():
  up=int(r.n_up);down=int(r.n_down);reported=int(r.n_reported)
  assert up+down<=reported<=int(r.eligible_parent_study_count)
  if up+down:assert abs(float(r.DCI)-(up-down)/(up+down))<1e-8
  else:assert r.DCI in ['', 'NA']

def test_zero_overlap_remains_a_valid_overlap_test():
 d=pd.read_csv(OUT/'concordance_permutation_tests.tsv',sep='\t')
 x=d[(d.overlap_n==0)&(d.canine_gene_count>0)&(d.target_gene_count>0)]
 assert len(x)>0
 assert x.p_overlap_empirical.eq(1).all() and x.p_overlap_hypergeom.eq(1).all()
 assert x.sign_concordance.isna().all() and x.p_sign_binomial.isna().all()
