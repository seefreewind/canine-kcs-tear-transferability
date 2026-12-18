from pathlib import Path
import json,re,hashlib
from docx import Document
R=Path(__file__).resolve().parents[1]
def texts():
 d=Document(R/'manuscript/PVJ_Manuscript_Draft.docx')
 return [(R/'manuscript/PVJ_Manuscript_Draft.md').read_text(),'\n'.join(p.text for p in d.paragraphs)]
def test_patch_introduction_and_boundaries():
 for t in texts():
  intro=t.split('1. Introduction',1)[1].split('2. Materials and Methods',1)[0]
  assert 'We hypothesized' in intro and 'four concrete bottlenecks' in intro
  section=t.split('2.6 Decision rules',1)[1].split('3. Results',1)[0]
  assert '80%' in section and 'public abstract' in section and 'full-text numerical results were not independently verified' in section

def test_patch_citation_format():
 for t in texts():
  assert not re.search(r'\.\s+\([A-Z]',t)
  for bad in ['Sources:','et al..','():']:assert bad not in t
  assert 'Benjamini and Hochberg, 1995' in t
  assert 'Phipson and Smyth, 2010' in t

def test_patch_five_api_verified():
 from src.gate3_verify_references import clean
 assert clean('<p>P < 0.05 and r > 0.5</p>') == 'P < 0.05 and r > 0.5'
 refs=json.loads((R/'manuscript/references_verified.json').read_text());d={x['doi']:x for x in refs}
 for doi in ['10.1111/jsap.13382','10.1186/s12917-018-1390-7','10.1111/vop.12840','10.1016/j.ajo.2025.05.033','10.1016/j.ajo.2025.09.035']:
  assert d[doi]['verified']and d[doi].get('abstract')
 assert '10.1016/j.jtos.2017.05.001'not in d

def test_patch_figures_tables_and_upstream_immutable():
 m=json.loads((R/'manuscript/gate3_1/gate3_baseline_sha256.json').read_text())
 for n,h in m.items():
  if n.startswith(('figures/','tables/','supplementary/')):assert hashlib.sha256(((R/'manuscript/gate3_3/gate3_2_snapshot'/n) if n.startswith(('figures/','tables/')) else R/n).read_bytes()).hexdigest()==h,n
 for n,h in json.loads((R/'manuscript/gate3_historical_fingerprints.json').read_text()).items():assert hashlib.sha256(((R/'manuscript/gate3_3/gate3_2_snapshot'/n) if n.startswith(('figures/','tables/')) else R/n).read_bytes()).hexdigest()==h,n
