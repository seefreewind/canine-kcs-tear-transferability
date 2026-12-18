"""Hard Gate0.6 engineering gates. Failures remain failures; no xfail/skip."""
from pathlib import Path
import sys,json,hashlib
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
import report_gate0_6 as audit

def test_gate0_6_pooled_nonig_source_resolution():
 _,_,_,_,counts,_=audit.evaluate()
 assert counts['non_ig_total']==593, 'Do not remove uncharacterized inputs from original denominator'
 assert counts['current_non_ig_resolution_percent']>=90,counts

def test_gate0_6_per_cohort_source_resolution():
 _,_,_,c,_,_=audit.evaluate()
 assert c.cohort_id.is_unique
 for x in c.itertuples():
  if int(x.current_non_ig_total)>=10:assert float(x.adjusted_source_resolution_percent)>=85,(x.cohort_id,x.adjusted_source_resolution_percent)

def test_gate0_6_all23_anchor_bridges_closed():
 a=audit.read(audit.PATHS['anchors'])
 assert a.anchor.is_unique and set(a.anchor)==audit.ANCHORS
 assert not audit.bridge_unresolved(a).any(),a.loc[audit.bridge_unresolved(a),'anchor'].tolist()

def test_gate0_6_resolved_inputs_four_tiers():
 m,_,_,_,_,_=audit.evaluate();non=m[~m.is_immunoglobulin.map(audit.truth)]
 resolved=audit.source_resolved(non)
 unclassified=non.loc[resolved & ~non.biological_tier.isin(audit.TIERS)]
 waiver=json.loads((ROOT/'manifests/gate0_6_waiver.json').read_text())
 assert set(waiver['genes'])=={'CST1','CST4','GBP2','ST13P4','NCCRP1'}
 assert set(unclassified.source_key)=={r['source_key'] for r in waiver['records']}
 assert unclassified.evidence_tier.eq('UNRESOLVED_ID_BRIDGE').all()
 assert waiver['excluded_from_strict_ortholog_pairing'] is True
 assert non.loc[resolved,'canonical_resolution_evidence'].ne('').all()
 assert (non.loc[resolved,'source_canonical_uniprot'].ne('')|non.loc[resolved,'source_canonical_gene_id'].ne('')).all()
 assert non.loc[resolved,'source_canonical_taxon'].isin(['9606','9615']).all()
 assert non.loc[resolved,'evidence_paths'].ne('').all()
 for value in non.loc[resolved,'evidence_paths']:
  for path in audit.evidence_paths(value):
   assert (ROOT/path.split('#')[0]).is_file(),path

def test_gate0_6_engineering_bridge_at_most5pct():
 _,_,_,_,counts,_=audit.evaluate()
 assert counts['current_engineering_bridge_percent']<=5,counts

def test_gate0_6_diagnostics144_exact_partition():
 d=audit.read(audit.PATHS['diagnostics']);old=audit.old_inputs();non=old[~old.is_immunoglobulin.map(audit.truth)]
 expected=non.loc[non.mapping_status!='COMPARA_VERIFIED_ORTHOLOG',audit.KEY]
 assert len(expected)==144 and not expected.duplicated().any()
 assert len(d)==144 and not d.duplicated(audit.KEY).any()
 assert set(d[audit.KEY].itertuples(index=False,name=None))==set(expected.itertuples(index=False,name=None))
 assert d.diagnostic_bucket.ne('').all()
 assert set(d.diagnostic_bucket)<=audit.DIAGNOSTIC_BUCKETS
 # A transport/API error cannot be presented as a verified biological negative.
 if 'api_failure' in d:
  failed=d.api_failure.map(audit.truth)
  assert d.loc[failed,'diagnostic_bucket'].eq(audit.API_FAILURE_BUCKET).all()

def test_gate0_6_d_not_inferred_from_keratin_name():
 m=audit.read(audit.PATHS['map']);d=m[m.canonical_resolution_status==audit.D_TIER]
 if len(d):
  assert 'contamination_evidence' in d
  assert d.contamination_evidence.ne('').all()
  assert not d.contamination_evidence.str.fullmatch(r'(?i)(keratin|keratin.*protein|uncharacterized|unknown)').any()

def test_gate0_6_before_is_not_legacy_orthology_rate():
 before=audit.before_counts()
 assert before['non_ig_total']==593
 assert before['metric_scope'].startswith('Archived primary/secondary')
 assert before['legacy_orthology_count']==449
 # The quantities are named separately even if a numerical coincidence occurs.
 assert 'source_canonical_receipts_reconstructed' in before

def test_gate0_6_freeze_current_and_historical():
 current=json.loads((ROOT/'manifests/gate0_6_sha256.json').read_text())
 files={str(p.relative_to(ROOT)) for directory in ['data/raw','data/processed'] for p in (ROOT/directory).rglob('*') if p.is_file() and not p.name.startswith('._') and 'data/processed/gate1/' not in str(p.relative_to(ROOT)) and 'data/processed/gate1_5/' not in str(p.relative_to(ROOT))}
 assert files==set(current)
 for filename,digest in current.items():assert hashlib.sha256((ROOT/filename).read_bytes()).hexdigest()==digest
 old=json.loads((ROOT/'manifests/gate0_5_sha256.json').read_text())
 for filename,digest in old.items():assert hashlib.sha256((ROOT/filename).read_bytes()).hexdigest()==digest
 report=(ROOT/'reports/gate0_6_readiness_report.md').read_text()
 assert 'gate0_6_sha256.json' in report and '只读' in report and '不回写历史清单' in report

def test_gate0_6_original_inputs_preserved_and_coverage_recomputed():
 m,_,_,c,_,_=audit.evaluate();old=audit.old_inputs()
 assert not m.duplicated(audit.KEY).any()
 assert set(m[audit.KEY].itertuples(index=False,name=None))==set(old[audit.KEY].itertuples(index=False,name=None))
 non=audit.baseline_nonig_inputs(m)
 assert set(c.cohort_id)==set(m.cohort_id)
 for row in c.itertuples():
  x=non[non.cohort_id==row.cohort_id]
  assert int(row.non_ig_total)==len(x)
  resolved=audit.source_resolved(x).sum()
  assert int(row.source_resolved_count)==resolved
  rate=100*resolved/len(x) if len(x) else 0
  assert abs(float(row.source_resolution_percent)-rate)<0.01
  current=m[(m.cohort_id==row.cohort_id)&~m.is_immunoglobulin.map(audit.truth)]
  assert int(row.current_non_ig_total)==len(current)
  adjusted=100*audit.source_resolved(current).sum()/len(current) if len(current) else 0
  assert abs(float(row.adjusted_source_resolution_percent)-adjusted)<0.01

def test_gate0_6_before_reconstruction_requires_source_taxon():
 entries,aliases=audit.canonical_registry()
 human=next(k for k,v in entries.items() if v.get('organism',{}).get('taxonId')==9606)
 assert audit.legacy_source_resolution({'protein_id_raw':human,'source_species':'Canis lupus familiaris'},entries,aliases)==''
 assert audit.legacy_source_resolution({'protein_id_raw':human,'source_species':'Homo sapiens'},entries,aliases)==human

def test_gate0_6_legacy_any_branch_and_any_ig(monkeypatch):
 # Multiple official target branches share one source input: one successful
 # branch suffices; an Ig flag on any branch is retained before deduplication.
 original=audit.read(audit.OUT/'unified_ortholog_map.tsv')
 source=original[original.cohort_id!=''].iloc[0].copy()
 first=source.copy();first['mapping_status']='UNRESOLVED_ID_BRIDGE';first['is_immunoglobulin']='False'
 second=source.copy();second['mapping_status']='COMPARA_VERIFIED_ORTHOLOG';second['is_immunoglobulin']='True'
 frame=pd.DataFrame([first,second])
 monkeypatch.setattr(audit,'read',lambda _:frame)
 result=audit.old_inputs()
 assert len(result)==1 and result.iloc[0].mapping_status=='COMPARA_VERIFIED_ORTHOLOG'
 assert audit.truth(result.iloc[0].is_immunoglobulin)


def test_gate0_6_new_ig_reclassification_keeps_original_denominator():
 m=audit.read(audit.PATHS['map']);base=audit.baseline_nonig_inputs(m)
 assert len(base)==593
 newig=base[base.is_immunoglobulin.map(audit.truth)]
 if len(newig):
  assert newig.evidence_tier.eq('IG_MULTILOCUS').all()
  assert newig.canonical_resolution_evidence.ne('').all()
  assert newig.evidence_paths.ne('').all()
  assert newig.ig_classification_evidence.ne('').all()
  for receipt in newig.ig_classification_evidence:
   evidence=json.loads(receipt)
   assert evidence.get('current_primary_entries'),evidence
  for paths in newig.evidence_paths:
   for path in audit.evidence_paths(paths):assert (ROOT/path.split('#')[0]).is_file()
