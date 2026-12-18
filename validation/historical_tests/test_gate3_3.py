"""Presentation patch: source numbers and historical versions remain immutable."""
from pathlib import Path
from collections import Counter
import csv,json,hashlib,re
from PIL import Image
from docx import Document
from docx.oxml.ns import qn
R=Path(__file__).resolve().parents[1]
S=R/'manuscript/gate3_3/gate3_2_snapshot'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb')as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
def rows(n):
 with (R/n).open()as f:return list(csv.DictReader(f,delimiter='\t'))
def test_gate3_3_archived_bytes_and_manifests():
 old=json.loads((R/'manifests/gate3_2_sha256.json').read_text())
 for n,h in old.items():assert sha(S/n)==h,n
 for n,h in json.loads((R/'manuscript/gate3_3/historical_manifest_hashes.json').read_text()).items():assert sha(R/n)==h,n
 for p in (S/'manuscript').glob('reference*'):
  if p.is_file():assert sha(R/'manuscript'/p.name)==sha(p),p.name
 for n in ['Cover_Letter_PVJ.docx','manuscript_metrics.json','number_provenance.json']:
  assert sha(R/'manuscript'/n)==sha(S/'manuscript'/n),n
 assert sha(R/'supplementary/Supplementary_Tables_S1_to_S8.xlsx')==sha(S/'supplementary/Supplementary_Tables_S1_to_S8.xlsx')
def test_gate3_3_body_and_numbers_unchanged():
 old=(S/'manuscript/PVJ_Manuscript_Draft.md').read_text();new=(R/'manuscript/PVJ_Manuscript_Draft.md').read_text()
 assert old.split('## Table',1)[0]==new.split('## Table',1)[0]
 from src.gate3_verify_manuscript_numbers import verify
 assert len(verify())>=64
 def numeric(x,path=()):
  if isinstance(x,dict):return {k:v for a,b in x.items()for k,v in numeric(b,path+(a,)).items()}
  if isinstance(x,list):return {k:v for i,b in enumerate(x)for k,v in numeric(b,path+(i,)).items()}
  return {path:x}if isinstance(x,(int,float))else{}
 assert numeric(json.loads((S/'figures/gate3_figure_source_data.json').read_text()))==numeric(json.loads((R/'figures/gate3_figure_source_data.json').read_text()))
 p=json.loads((R/'figures/gate3_figure_provenance.json').read_text())
 oldp=json.loads((S/'figures/gate3_figure_provenance.json').read_text())
 assert p['sources']==oldp['sources']
 for n,h in p['sources'].items():assert sha(R/n)==h,n
def test_gate3_3_table_cleaning_and_source_projection():
 m=json.loads((R/'tables/gate3_3_table_display_provenance.json').read_text())
 for s in m['source_files']:assert sha(R/s['path'])==s['sha256']
 for p in (R/'tables').glob('Table*.tsv'):
  t=p.read_text()
  for bad in ['QUALITATIVE_RELATIVE_SPOT_VOLUME','BASELINE_NO_DISEASE_CONTRAST','MinerU','PyMuPDF','crossreactivity','rawproteinIDretained','gene_symbolleftblank','normalizedspotvolumes','Evidence_limit','N_primary','N_no_IOVS']:assert bad not in t,(p.name,bad)
  assert all(v.strip()for r in rows(str(p.relative_to(R)))for v in r.values())
 a=rows('tables/Table1_Included_Cohorts.tsv');assert len(a)==28 and len(a[0])==8
 source={r['cohort_id']:r for n in ['data/processed/cohort_registry.tsv','data/processed/gate1_5/new_cohort_registry.tsv']for r in rows(n)}
 for r,cid in zip(a,m['table1_cohort_ids_in_display_order']):
  z=source[cid];assert r['Cases / Controls (n)']==z['n_cases']+' / '+z['n_controls']
  assert r['Reference (DOI)']==z['doi_or_accession']
  if cid.startswith('JCM2025'):assert r['Comparison']=='Disease vs. Healthy Control (Baseline T1)'
 assert all(r['Species & Subtype']=='Canine — Baseline'for r in a[:3])
 b=rows('tables/Table2_Priority_Target_Triage.tsv');assert len(b)==25 and len(b[0])==10
 assert Counter(r['Triage Category']for r in b)=={'CAT2':7,'CAT4':2,'CAT5':2,'CAT3':14}
 assert [r['Triage Category']for r in b]==sorted((r['Triage Category']for r in b),key=['CAT2','CAT4','CAT5','CAT3'].index)
 master={r['target_label']:r for r in rows('data/processed/gate2/translational_triage_master.tsv')}
 from src.gate3_build_tables import range_text,TRACKS
 for r in b:
  z=master[r['Target']];assert z[TRACKS[0]+'__category']==z[TRACKS[1]+'__category']==r['Triage Category']
  assert z[TRACKS[0]+'__context_policy_target_risk']==z[TRACKS[1]+'__context_policy_target_risk']
  assert r['Mature Identity (%)']==range_text(z,'mature_identity_percent')
  assert r['Predicted Surface (%)']==range_text(z,'surface_identity_percent')
  assert all(k in r for k in ['Human Subtypes (Primary: A / B / C)','Human Subtypes (No-IOVS: A / B / C)'])
 c=rows('tables/Table3_Veterinary_Assay_Guidance.tsv');assert len(c)==8 and sum(int(r['Targets (n)*'])for r in c)==41
 assert next(r for r in c if r['Triage Category']=='CAT2'and r['Context Risk']=='NA')['Example Targets']=='HSPB1, KRT1, KRT5, LTF, LYZ, S100A12'
def test_gate3_3_word_three_rules_and_sections():
 d=Document(R/'manuscript/PVJ_Manuscript_Draft.docx');assert len(d.tables)==3
 for ti,t in enumerate(d.tables):
  # A section break occurs after each table; that section governs this table.
  following=t._tbl.xpath('following::w:sectPr');sec=following[0]
  sz=sec.find(qn('w:pgSz'));assert (int(sz.get(qn('w:w')))>int(sz.get(qn('w:h'))))==(ti<2)
  b=t._tbl.tblPr.find(qn('w:tblBorders'))
  for edge in ['left','right','insideH','insideV']:assert b.find(qn('w:'+edge)).get(qn('w:val'))=='nil'
  for edge in ['top','bottom']:assert b.find(qn('w:'+edge)).get(qn('w:sz'))=='12'
  assert t.rows[0]._tr.get_or_add_trPr().find(qn('w:tblHeader'))is not None
  for ri,row in enumerate(t.rows):
   assert row._tr.get_or_add_trPr().find(qn('w:cantSplit'))is not None
   for c in row.cells:
    cb=c._tc.get_or_add_tcPr().find(qn('w:tcBorders'))
    assert len(cb)==6
    if ri==0:
     assert cb.find(qn('w:bottom')).get(qn('w:sz'))=='6'
     assert c._tc.get_or_add_tcPr().find(qn('w:shd')).get(qn('w:fill'))=='F2F4F7'
    elif ri==len(t.rows)-1:assert cb.find(qn('w:bottom')).get(qn('w:sz'))=='12'
    else:assert cb.find(qn('w:bottom')).get(qn('w:val'))=='nil'
def test_gate3_3_figures_formats_and_legends():
 p=json.loads((R/'figures/gate3_figure_provenance.json').read_text())
 assert len(p['figures'])==5
 for stem,meta in p['figures'].items():
  assert not meta['text_outside_canvas'],(stem,meta['text_outside_canvas'])
  assert meta['minimum_final_font_pt']>=8
  for ext,dpi in [('tiff',600),('png',300)]:
   f=R/'figures'/(stem+'.'+ext)
   with Image.open(f)as im:
    im.verify();assert tuple(round(v)for v in im.info['dpi'])==(dpi,dpi)
   assert sha(f)==meta['outputs'][ext]
  assert (R/'figures'/(stem+'.pdf')).read_bytes().startswith(b'%PDF')
 legends=json.loads((R/'figures/gate3_figure_legends.json').read_text())
 md=(R/'manuscript/PVJ_Manuscript_Draft.md').read_text();text='\n'.join(p.text for p in Document(R/'manuscript/PVJ_Manuscript_Draft.docx').paragraphs)
 for legend in legends.values():
  fixed=re.sub(r'\. \(([A-Z])\)',r'. Panel \1:',legend)
  assert fixed in md and fixed in text
 assert 'Multi = multilocus Ig family' in md and 'No-IOVS' in md and 'NCL (Nucleolin)'in md
 from src.gate3_3_display import TABLE_TITLES,TABLE_NOTES
 for t in list(TABLE_TITLES.values())+list(TABLE_NOTES.values()):assert t in md and t in text
