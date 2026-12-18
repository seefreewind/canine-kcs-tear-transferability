from pathlib import Path
import hashlib,json,re
import pandas as pd
import pytest
ROOT=Path(__file__).resolve().parents[1]
@pytest.mark.parametrize('directory',['data/raw','data/processed','src','tests','reports','manifests'])
def test_directories(directory):assert (ROOT/directory).is_dir()
@pytest.mark.parametrize('file',['data/processed/prisma_audit_ledger.csv','data/processed/unified_ortholog_map.tsv','data/processed/anchor_families_audit.tsv','data/processed/asset_inventory.csv','reports/gate0_feasibility_summary.md','reports/manual_download_needed.md','requirements_lock.txt','manifests/gate0_sha256.json'])
def test_outputs(file):assert (ROOT/file).is_file() and (ROOT/file).stat().st_size>0

def test_ledger_contract():
 d=pd.read_csv(ROOT/'data/processed/prisma_audit_ledger.csv')
 assert d.record_id.is_unique
 assert d.verified_accession_or_doi.notna().all()
 assert set(d.inclusion_status)<=set(['INCLUDE_READY','INCLUDE_NEEDS_MANUAL_SUPP','EXCLUDE'])
 assert set(d.layer)<=set(['L1_Baseline','L2_Canine_Disease','L3_Human_DED','L4_GEO_Aux'])
 assert d[['species','disease_subtype','sampling_method','platform','normalization_basis']].notna().all().all()
 assert d.loc[d.inclusion_status=='INCLUDE_READY','has_processed_table'].all()

def test_anchors_covered():
 d=pd.read_csv(ROOT/'data/processed/anchor_families_audit.tsv',sep='\t')
 required={'LCN1','Can f 1','LYZ','LTF','PRR4','OPRPN','PROL1','LACRT','PIP','SCGB2A1','S100A8','S100A9','S100A12','MMP9','HSPB1','KRT1','KRT5','ANXA1','ALB','TF','IGHG','C3','SERPINA1'}
 assert required<=set(d.anchor)
 assert d.verification_status.notna().all()

def test_primary_accessions_only():
 candidates=json.loads((ROOT/'data/processed/uniprot_candidates.json').read_text())
 primary={x['primaryAccession'] for rr in candidates.values() for x in rr}
 assert primary, 'No UniProt evidence retrieved'
 for file in ['unified_ortholog_map.tsv','anchor_families_audit.tsv']:
  d=pd.read_csv(ROOT/'data/processed'/file,sep='\t',dtype=str).fillna('')
  for col in ['human_uniprot','dog_uniprot']:
   assert {a for v in d[col] for a in v.split(';') if a}<=primary

def test_relations():
 d=pd.read_csv(ROOT/'data/processed/unified_ortholog_map.tsv',sep='\t')
 assert set(d.relation_type)<={'ortholog_one2one','ortholog_one2many','ortholog_many2many','paralog_functional_substitute','unmapped'}

def test_no_raw_spectra():
 for p in (ROOT/'data/raw').rglob('*'):
  if p.is_file():
   assert not re.search(r'\.(raw|wiff|mzml|mzxml|mgf|baf)(\.|$)',p.name,re.I)
   assert p.stat().st_size<100_000_000

def test_manifest():
 latest=ROOT/'manifests/gate0_6_sha256.json'
 m=json.loads((latest if latest.exists() else ROOT/'manifests/gate0_5_sha256.json').read_text())
 files={str(p.relative_to(ROOT)) for d in ['data/raw','data/processed'] for p in (ROOT/d).rglob('*') if p.is_file() and not p.name.startswith('._') and 'data/processed/gate1/' not in str(p.relative_to(ROOT)) and 'data/processed/gate1_5/' not in str(p.relative_to(ROOT))}
 assert files==set(m)
 for p,h in m.items():assert hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h
 historical=json.loads((ROOT/'manifests/gate0_5_sha256.json').read_text())
 for p,h in historical.items():assert hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h

def test_ready_assets_have_evidence():
 registry=pd.read_csv(ROOT/'data/processed/cohort_registry.tsv',sep='\t',dtype=str).fillna('')
 for row in registry[registry.inclusion_status=='INCLUDE_READY'].itertuples():
  assert (ROOT/row.source_path.split('#')[0]).is_file()
  assert (ROOT/'data/processed/curated_cohorts'/(row.cohort_id+'.tsv')).is_file()

def test_core_direction_is_source_table():
 from lxml import etree
 p=ROOT/'data/raw/pmc_papers/PMC8304416.xml'
 if p.exists():
  root=etree.parse(str(p));text=' '.join(root.xpath('.//table-wrap[@id="T1"]')[0].itertext())
  assert 'Downregulated' in text and 'Upregulated' in text
