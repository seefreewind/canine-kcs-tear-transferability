from pathlib import Path
import hashlib,json,gzip,sys
import numpy as np
import pandas as pd
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'src'))
from gate2_epitope_and_domain_audit import global_alignment,alignment_metrics,chain_sequence,projected_window,profiles
from gate2_translational_triage import replay, classify_sequence_risk

def test_all_distributed_inputs_match_original_or_lossless_gzip():
 for x in json.loads((R/'release_data_inventory.json').read_text()):
  b=(R/x['path']).read_bytes();assert hashlib.sha256(b).hexdigest()==x['distributed_sha256'],x['path']
  if x['compressed']:b=gzip.decompress(b)
  assert hashlib.sha256(b).hexdigest()==x['original_sha256'],x['path']

def test_taxon_sequence_integrity_and_three_way_identity_audit():
 d=pd.read_csv(R/'data/processed/gate2/target_panel_sequences.tsv',sep='\t',dtype=str,keep_default_na=False)
 for x in d.to_dict('records'):
  if x['sequence']:
   assert x['taxon'] in {'9606','9615'}
   assert hashlib.sha256(x['sequence'].encode()).hexdigest()==x['sequence_sha256']
 assert {'LCN1__Canf1','LCN1__GENE_ENSCAFG00845009522','OBP2B__Canf1_INTERNAL'} <= set(d.pair_id)
 assert {'LCN1','Can f 1'}.intersection(set(d.target_label))

def test_dual_track_mutually_exclusive_41_target_triage():
 d=pd.read_csv(R/'data/processed/gate2/translational_triage_master.tsv',sep='\t',dtype=str,keep_default_na=False)
 assert len(d)==41
 for t in ['Primary_All_Bidirectional','Sensitivity_No_IOVS']:
  assert d[t+'__category'].value_counts().to_dict()=={'CAT3':30,'CAT2':7,'CAT4':2,'CAT5':2}

def test_deterministic_byte_equivalent_triage_replay():
 a=replay();b=replay();assert a==b
 for n,content in a.items():assert content==(R/'data/processed/gate2'/n).read_bytes(),n

def test_alignment_and_window_boundaries():
 seq='ACDEFGHIKLMNPQRSTVWY';a,b,_=global_alignment(seq,seq)
 m=alignment_metrics(a,b);assert m['identity_percent']==100 and m['positives_percent']==100
 assert alignment_metrics('A'*20,'C'*20)['identity_percent']==0
 row={'sequence':seq,'length':str(len(seq)),'signal_status':'SIGNAL_ANNOTATED_EXACT','signal_start':'1','signal_end':'3'}
 assert chain_sequence(row,'mature')[0]==seq[3:]
 assert projected_window(seq,seq,1)['identity_percent']==100

def test_scales_are_deterministic():
 seq='ACDEFGHIKLMNPQRSTVWY'*2
 a=profiles(seq);profiles.cache_clear();b=profiles(seq)
 for key in a:
  if isinstance(a[key],np.ndarray):np.testing.assert_array_equal(a[key],b[key])
  else:assert a[key]==b[key]

def test_missing_signal_and_threshold_policy():
 assert chain_sequence({'sequence':'ACDEFGHIKLMNPQRSTVWY'},'mature')[0]==''
 assert classify_sequence_risk(90,85,.8)=='LOW'
 assert classify_sequence_risk(90,50,.8)=='HIGH'
 assert classify_sequence_risk(90,85,.8,mature_boundary_evaluable=False)=='NA'
