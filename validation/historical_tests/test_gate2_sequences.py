"""Independent Gate2 evidence/taxonomy and preset-primary contracts."""
from pathlib import Path
import json,re,hashlib,io
import pandas as pd
from Bio import SeqIO
R=Path(__file__).resolve().parents[1];O=R/'data/processed/gate2'
def rows():return pd.read_csv(O/'target_panel_sequences.tsv',sep='\t',dtype=str).fillna('')
def truth(x):return str(x).lower()=='true'
def test_sequence_hash_length_and_taxon_from_official_source():
 d=rows();seen=set()
 for x in d.to_dict('records'):
  if not x['sequence']:continue
  assert len(x['sequence'])==int(float(x['length']))
  assert hashlib.sha256(x['sequence'].encode()).hexdigest()==x['sequence_sha256']
  assert x['taxon'] in ['9606','9615']
  key=(x['sequence_evidence_path'],x['protein_accession'],x['taxon'])
  if key in seen:continue
  seen.add(key);text=(R/x['sequence_evidence_path']).read_text()
  if text.lstrip().startswith('{'):
   z=json.loads(text);assert str(z['organism']['taxonId'])==x['taxon'];assert z['sequence']['value']==x['sequence']
  elif text.startswith('LOCUS'):
   rr=list(SeqIO.parse(io.StringIO(text),'genbank'));pp=[p for p in rr if p.id==x['protein_accession']];assert len(pp)==1;tax={v for f in pp[0].features if f.type=='source' for v in f.qualifiers.get('db_xref',[])};assert 'taxon:'+x['taxon'] in tax;assert str(pp[0].seq)==x['sequence'];assert re.fullmatch(r'[NXY]P_[0-9]+\.[0-9]+',pp[0].id)
  elif text.startswith('>'):
   head=text.splitlines()[0];assert '|'+x['protein_accession']+'|' in head;assert 'OX='+x['taxon'] in head
  else:raise AssertionError('Unrecognized official sequence evidence '+x['sequence_evidence_path'])
def test_one_primary_per_available_gene_pair_side_and_no_missing_primary():
 d=rows()
 for key,g in d.groupby(['pair_id','sequence_side']):
  valid=g[g.sequence.ne('')];p=g[g.is_primary_for_analysis.map(truth)]
  assert len(p)==(1 if len(valid) else 0)
  if len(p):assert p.iloc[0].sequence and p.iloc[0].analysis_sequence_role=='PRIMARY'
  assert not g[g.analysis_sequence_role.eq('ALT_SENSITIVITY_ONLY')].is_primary_for_analysis.map(truth).any()
  assert set(g.primary_selection_rule.str.contains('never identity-based'))=={True}
def test_primary_prefers_canonical_uniprot_then_fallback_refseq_without_identity():
 d=rows()
 for key,g in d[d.sequence.ne('')].groupby(['pair_id','sequence_side']):
  p=g[g.is_primary_for_analysis.map(truth)].iloc[0];valid=g
  canonical=valid[valid.sequence_role.isin(['CANONICAL_UNIPROT','GENE_LINKED_UNIPROT_MODEL'])]
  if len(canonical):
   reviewed=canonical[canonical.sequence_evidence_path.map(lambda p:json.loads((R/p).read_text()).get('entryType')=='UniProtKB reviewed (Swiss-Prot)')]
   valid=reviewed if len(reviewed) else canonical
   complete=valid[~valid.protein_completeness.isin(['FRAGMENT','REFSEQ_PARTIAL'])]
   if len(complete):valid=complete
  else:
   select=valid[valid.refseq_select_or_mane.map(truth)] if 'refseq_select_or_mane' in valid else valid.iloc[0:0]
   if len(select):valid=select
   complete=valid[~valid.protein_completeness.isin(['FRAGMENT','REFSEQ_PARTIAL'])]
   if len(complete):valid=complete
   curated=valid[valid.protein_accession.str.startswith('NP_')]
   if len(curated):valid=curated
  maxlen=pd.to_numeric(valid.length).max();valid=valid[pd.to_numeric(valid.length).eq(maxlen)]
  assert p.protein_accession==sorted(valid.protein_accession)[0]
def test_annotation_coordinate_transfer_requires_exact_same_sequence_proxy():
 d=rows()
 for x in d[d.annotation_source_relation.eq('EXACT_SEQUENCE_IDENTITY_SAME_GENE_UNIPROT_ANNOTATION_PROXY')].to_dict('records'):
  assert x['annotation_proxy_source_sequence_sha256']==x['sequence_sha256']
  z=json.loads((R/x['annotation_proxy_source_evidence_path']).read_text());assert z['sequence']['value']==x['sequence']
 for x in d[d.signal_status.eq('SIGNAL_ANNOTATED_EXACT')].to_dict('records'):
  assert 1<=int(float(x['signal_start']))<=int(float(x['signal_end']))<=int(float(x['length']))
 assert not d.signal_status.eq('VERIFIED_NO_SIGNAL').any()
def test_igg_is_not_forced_and_only_gene_supported_pairs_are_formal():
 d=rows();assert not d.target_label.eq('IgG').any()
 a=pd.read_csv(O/'candidate_sequence_audit.tsv',sep='\t',dtype=str).fillna('');assert a[a.target_label.eq('IgG')].gene_orthology_status.eq('IG_MULTILOCUS_NO_FORCED_PAIR').all()
 assert d[d.pair_id.eq('OBP2B__Canf1_INTERNAL')].taxon.eq('9615').all()
