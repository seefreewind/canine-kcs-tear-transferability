"""Current Gate 3.4 contracts; old version-specific contracts remain executable."""
from pathlib import Path
import csv,json,re,hashlib,itertools
from collections import Counter
from docx import Document
from docx.oxml.ns import qn
from PIL import Image
R=Path(__file__).resolve().parents[1];S=R/'manuscript/gate3_4/gate3_3_snapshot'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb')as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def js(p):return json.loads((R/p).read_text())
def table(n):
 with (R/f'tables/Table{n}.tsv').open()as f:return list(csv.DictReader(f,delimiter='\t'))
def texts():
 d=Document(R/'manuscript/PVJ_Manuscript_Draft.docx')
 return (R/'manuscript/PVJ_Manuscript_Draft.md').read_text(),'\n'.join(p.text for p in d.paragraphs)+'\n'+'\n'.join(c.text for t in d.tables for row in t.rows for c in row.cells)
def test_gate3_4_history_exact_bytes():
 old=js('manifests/gate3_3_sha256.json')
 assert len(old)==1470
 for n,h in old.items():assert sha(S/n)==h,n
 for n,h in js('manuscript/gate3_4/historical_manifest_hashes.json').items():assert sha(R/n)==h,n
 # Upstream registered-file contents are checked by their unchanged historical suites.
 assert sha(R/'supplementary/Supplementary_Tables_S1_to_S8.xlsx')==sha(S/'supplementary/Supplementary_Tables_S1_to_S8.xlsx')
def test_gate3_4_no_visible_internal_terms():
 material=list(texts())+[(R/p).read_text()for p in ['tables/Table1_Included_Cohorts.tsv','tables/Table2_Priority_Target_Triage.tsv','tables/Table3_Veterinary_Assay_Guidance.tsv']]
 material+=list(js('figures/gate3_figure_legends.json').values())
 material+=[' '.join(v)for v in js('figures/gate3_4_visible_text.json').values()]
 from src.gate3_3_display import TABLE_NOTES
 material+=list(TABLE_NOTES.values())
 for t in material:
  for bad in ['Mutluvelu','Colours','6 of seven','Gate 0.6','Gate 1.5','Gate1.5','Gate 2','Gate2','Primary_All_Bidirectional','Sensitivity_No_IOVS','SIG_UP','SIG_DOWN','QUANTIFIED_NS','PAYWALLED_NO_OPEN_TABLE']:assert bad not in t,bad
 for t in texts():
  assert 'public abstract' in t and 'not proof of evolutionary loss'in t and 'O18873'in t
  assert 'No new IACUC or IRB approval'in t
  assert 'proprietary'in t and 'No-IOVS'in t
  assert not re.search(r'\.\s+\([A-Z]',t)
def test_gate3_4_methods_explicit_and_headings():
 md,doc=texts();methods=md.split('## 2. Materials and Methods')[1].split('## 3. Results')[0]
 headings=re.findall(r'^### (2\.\d+[^\n]+)',methods,re.M)
 assert len(headings)==6 and all('('not in h for h in headings)
 for required in ['PRIDE','ProteomeXchange','Europe PMC','PubMed','NCBI GEO','initial curated stage','bidirectional rescue stage','(r + 1)/(B + 1)','F* = 1/(R_conc × R_STT)','plasma/vascular exudate','lacrimal secretory defense','ocular-surface epithelial/inflammatory','80%','75%','60%','55%','0.50']:
  assert required in methods,required
 for n in range(1,6):assert f'(CAT{n})'in methods
 assert 'Jung et al., 2023'in methods
 d=Document(R/'manuscript/PVJ_Manuscript_Draft.docx')
 assert len([p for p in d.paragraphs if p.style.name=='Heading 2'and re.match(r'2\.\d+',p.text)])==6
 assert all(r.italic for p in d.paragraphs for r in p.runs if r.text in ['q','P'])
 assert sum(r.text=='q'for p in d.paragraphs for r in p.runs)>5

def test_gate3_4_author_initials_and_citation_closure():
 refs=js('manuscript/references_verified.json');before=json.loads((S/'manuscript/references_verified.json').read_text())
 assert {r['doi']for r in refs}=={r['doi']for r in before}and len(refs)==51 and all(r['verified']for r in refs)
 audit=js('manuscript/gate3_4/author_normalization_audit.json');assert len(audit)==sum(len(r['authors'])for r in refs)
 for r in refs:
  raw=json.loads((R/r['crossref_receipt_path']).read_text())['response']['message'];assert raw['DOI'].lower()==r['doi'].lower()
  for a in r['authors']:
   assert '\u00a0'not in a['family']+a['given']
   if not a['is_collective']:assert a['initials'].isalpha()and a['initials'].isupper(),a
 for family,initials in [('Lapšanská','M'),('Cehofski','LJ'),('Pérez-Perdomo','M'),('Havanapan','PO'),('Merayo-Lloves','J'),('Winiarczyk','S')]:
  assert any(a['family']==family and a['initials']==initials for a in audit),(family,initials)
 for t in texts():
  prose=t.split('References',1)[0];full=t
  for r in refs:
   natural=r['author_year'];parenthetic=re.sub(r'\s*\((\d{4})\)$',r', \1',natural)
   # Included-study citations may appear in the source table following References.
   assert natural in full or parenthetic in prose,r['doi']
  labels={re.sub(r'\s*\((\d{4})\)$',r', \1',r['author_year'])for r in refs}
  parsed={c.strip()for group in re.findall(r'\(([^()]*\d{4}[^()]*)\)',t)for c in group.split(';')if re.search(r',\s*(?:19|20)\d{2}\b',c)}
  assert not parsed-labels,parsed-labels
  for bad in ['Lapšanská Mr','Cehofski LJr','Pérez-Perdomo Mn','Havanapan Po','Merayo-LLoves Js','Winiarczyk Sa','et al..','():']:assert bad not in t,bad

def test_gate3_4_display_numbers_and_formats():
 from src.gate3_verify_manuscript_numbers import verify
 assert len(verify())>=76
 m=js('manuscript/manuscript_metrics.json');assert 260<=m['abstract_words']<=290 and 4500<=m['main_text_words']<=5500
 for t in texts():
  abstract=t.split('Abstract',1)[1].split('Keywords:',1)[0]
  assert not re.search(r'\b(?:19|20)\d{2}\b',abstract)
  for value in ['2,342','41','0/7/30/2/2','6 of 7','0.0064','0.846','95.5–100%','22/18/25/78','0/4/25/34','0.6295','0.64','1.5886','1.5625','O18873','79.7%/72.7%','80.4%/74.4%','30 of 39']:assert value in abstract,value
 assert m['cited_dois']==m['reference_dois']
 def nums(x,path=()):
  if isinstance(x,dict):return {p:v for k,a in x.items()for p,v in nums(a,path+(k,)).items()}
  if isinstance(x,list):return {p:v for k,a in enumerate(x)for p,v in nums(a,path+(k,)).items()}
  return {path:x}if isinstance(x,(int,float))else{}
 assert nums(js('figures/gate3_figure_source_data.json'))==nums(json.loads((S/'figures/gate3_figure_source_data.json').read_text()))

def test_gate3_4_tables_and_three_rules():
 a=table('1_Included_Cohorts');b=table('2_Priority_Target_Triage');c=table('3_Veterinary_Assay_Guidance')
 assert [len(a),len(b),len(c)]==[28,25,8]
 with (S/'tables/Table2_Priority_Target_Triage.tsv').open()as f:assert b==list(csv.DictReader(f,delimiter='\t'))
 provenance=js('tables/gate3_3_table_display_provenance.json')
 source={}
 for fn in ['data/processed/cohort_registry.tsv','data/processed/gate1_5/new_cohort_registry.tsv']:
  with (R/fn).open()as f:source.update({r['cohort_id']:r for r in csv.DictReader(f,delimiter='\t')})
 for row,cid in zip(a,provenance['table1_cohort_ids_in_display_order']):
  assert row['Cases / Controls (n)']==source[cid]['n_cases']+' / '+source[cid]['n_controls']
  assert row['Citation\nDOI'].split('\n')[-1]==source[cid]['doi_or_accession']
 assert all('\n10.' in r['Citation\nDOI']for r in a)
 assert any('Muttuvelu'in r['Cohort / Contrast']for r in a)
 assert any('Polyester wick at lower tear meniscus; targeted LC-MRM (Agilent 6490)'==r['Sampling & Platform']for r in a)
 assert all('Schirmer strips'not in r['Sampling & Platform']for r in a)
 assert next(r for r in c if r['Triage Category']=='CAT3'and r['Context Risk']=='NA')['Example Targets']=='ANXA1, APEX1, C3, DCTN1, GLOD4 (5 of 23 targets; full list in Figure 5 and Supplementary S5)'
 from src.gate3_3_display import TABLE_NOTES
 assert 'Representative 25 priority targets from the 41-target audit panel'in TABLE_NOTES['Table2_Priority_Target_Triage']
 assert Counter(r['Triage Category']for r in b)=={'CAT2':7,'CAT3':14,'CAT4':2,'CAT5':2}
 d=Document(R/'manuscript/PVJ_Manuscript_Draft.docx')
 for i,t in enumerate(d.tables):
  assert len(t.rows)==[29,26,9][i]
  sec=t._tbl.xpath('following::w:sectPr')[0];size=sec.find(qn('w:pgSz'));assert (int(size.get(qn('w:w')))>int(size.get(qn('w:h'))))==(i<2)
  borders=t._tbl.tblPr.find(qn('w:tblBorders'))
  assert all(borders.find(qn('w:'+edge)).get(qn('w:val'))=='nil'for edge in ['left','right','insideH','insideV'])
  for row in t.rows:assert row._tr.get_or_add_trPr().find(qn('w:cantSplit'))is not None

def test_gate3_4_figures_and_geometry():
 data=js('figures/gate3_4_text_geometry.json');prov=js('figures/gate3_figure_provenance.json')
 for n,r in data.items():
  assert r['overlap_count']==0 and not r['conflicts']
  for boxes in r['boxes'].values():
   for a,b in itertools.combinations(boxes,2):
    x,y,w,h=a['bbox'];xx,yy,ww,hh=b['bbox'];assert x+w<=xx or xx+ww<=x or y+h<=yy or yy+hh<=y,(a,b)
 for stem in [n for n in data if n.startswith(('Figure2','Figure3','Figure5'))]:assert data[stem]['checks']>10
 for stem,p in prov['figures'].items():
  assert not p['text_outside_canvas'],(stem,p['text_outside_canvas'])
  for ext,dpi in [('png',300),('tiff',600)]:
   path=R/'figures'/f'{stem}.{ext}'
   with Image.open(path)as im:im.verify();assert tuple(round(v)for v in im.info['dpi'])==(dpi,dpi)
   assert sha(path)==p['outputs'][ext]
  assert (R/'figures'/f'{stem}.pdf').read_bytes().startswith(b'%PDF')

def test_gate3_4_live_renderer_geometry(monkeypatch):
 """Rebuild the current critical panels and measure fresh artist extents."""
 import importlib
 monkeypatch.syspath_prepend(str(R/'src'))
 g=importlib.import_module('gate3_generate_figures');geometry=importlib.import_module('gate3_4_geometry')
 from matplotlib.text import Text
 import matplotlib.pyplot as plt
 frozen=js('figures/gate3_4_text_geometry.json');seen=[]
 def inspect(fig,name,legend):
  for t in fig.findobj(Text):
   if t.get_text():t.set_fontsize(max(13.3 if name==g.NAMES[4]else 12,t.get_fontsize()))
  fig.canvas.draw();actual=geometry.audit(fig,name)
  assert actual['overlap_count']==0 and actual['boxes']==frozen[name]['boxes']
  assert actual['checks']==frozen[name]['checks'];seen.append(name);plt.close(fig)
 monkeypatch.setattr(g,'export',inspect)
 for function in (g.figure2,g.figure3,g.figure5):function()
 assert len(seen)==3
