from pathlib import Path
import hashlib,json
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
CORE={'ALB','TF','MMP9','HSPB1','KRT1','KRT5','LYZ','LTF','ANXA1','C3','SERPINA1','S100A8','S100A9','S100A12'}
def read(name):return pd.read_csv(ROOT/name,sep='\t',dtype=str).fillna('')
def test_ready_cohort_contracts():
 r=read('data/processed/cohort_registry.tsv');ready=r[r.inclusion_status=='INCLUDE_READY']
 assert len(ready)>0
 required={'cohort_id','doi_or_accession','species','layer','disease_subtype','contrast_standardized','protein_id_raw','gene_symbol_raw','protein_name_raw','direction','log2fc','fold_change_raw','p_value','adj_p_value','is_significant','source_table_ref'}
 for x in ready.itertuples():
  assert x.n_cases not in ['', 'unknown'] and x.n_controls not in ['', 'unknown']
  assert (int(x.n_cases)>=0 if x.disease_subtype=='Canine-Baseline' else int(x.n_cases)>0) and int(x.n_controls)>0
  assert x.platform not in ['', 'unknown'] and x.sampling_method not in ['', 'unknown']
  assert x.normalization_basis not in ['', 'unknown'] and x.contrast_standardized
  source=ROOT/x.source_path.split('#')[0]
  assert hashlib.sha256(source.read_bytes()).hexdigest()==x.source_sha256
  d=read('data/processed/curated_cohorts/'+x.cohort_id+'.tsv')
  assert required<=set(d.columns) and len(d)>0
  assert not d.duplicated().any()
  assert set(d.direction)<={'UP','DOWN','DETECTED_BASELINE','UNCHANGED'}
  assert set(d.contrast_standardized)=={x.contrast_standardized}
def test_conserved_anchor_bridge_closed():
 a=read('data/processed/anchor_families_audit.tsv')
 assert CORE<=set(a.anchor)
 x=a[a.anchor.isin(CORE)]
 assert not (x.mapping_status=='UNRESOLVED_ID_BRIDGE').any(),x[x.mapping_status=='UNRESOLVED_ID_BRIDGE'].anchor.tolist()
 assert x.mapping_status.isin(['COMPARA_VERIFIED_ORTHOLOG','TRUE_LINEAGE_ABSENCE_OR_UNANNOTATED_IN_DOG']).all()
def test_lcn1_canf1_empirical_evidence():
 from Bio.Align import PairwiseAligner,substitution_matrices
 a=read('data/processed/anchor_families_audit.tsv');x=a[a.anchor.isin(['LCN1','Can f 1'])]
 assert set(x.anchor)=={'LCN1','Can f 1'}
 assert x.global_identity_percent.ne('').all()
 assert x.mapping_status.isin(['PARALOG_OR_FAMILY_HOMOLOG','COMPARA_VERIFIED_ORTHOLOG']).all()
 assert x.evidence.ne('').all()
 registry=json.loads((ROOT/'data/processed/uniprot_candidates.json').read_text())
 entries={p['primaryAccession']:p for group in registry.values() for p in group}
 for row in x.itertuples():
  h=entries[row.human_uniprot];d=entries[row.dog_uniprot]
  assert h['organism']['taxonId']==9606 and d['organism']['taxonId']==9615
  hs=h['sequence']['value'];ds=d['sequence']['value']
  aligner=PairwiseAligner();aligner.substitution_matrix=substitution_matrices.load('BLOSUM62');aligner.open_gap_score=-10;aligner.extend_gap_score=-0.5
  alignment=aligner.align(hs,ds)[0];indices=alignment.indices
  identity=100*sum(hs[i]==ds[j] for i,j in zip(indices[0],indices[1]) if i>=0 and j>=0)/indices.shape[1]
  assert abs(identity-float(row.global_identity_percent))<0.001
def test_freeze_policy_consistency():
 report=(ROOT/'reports/gate0_5_readiness_report.md').read_text()
 assert 'gate0_5_sha256.json' in report and '只读' in report
 m=json.loads((ROOT/'manifests/gate0_5_sha256.json').read_text())
 assert m
 for path,digest in m.items():assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==digest

def test_every_curated_input_has_mapping_receipt():
 m=read('data/processed/unified_ortholog_map.tsv')
 cols=['cohort_id','protein_id_raw','gene_symbol_raw','protein_name_raw']
 keys=set(m[cols].itertuples(index=False,name=None))
 cohorts=set()
 for path in (ROOT/'data/processed/curated_cohorts').glob('*.tsv'):
  if path.name.startswith('._'):continue
  d=pd.read_csv(path,sep='\t',dtype=str).fillna('')
  assert set(d[cols].itertuples(index=False,name=None))<=keys
  cohorts.add(path.stem)
 c=read('data/processed/mapping_coverage.tsv')
 assert set(c.cohort_id)==cohorts
 assert c.cohort_id.is_unique
 ratios=pd.to_numeric(c.mapping_coverage_percent,errors='raise')
 assert ratios.between(0,100).all()
