from pathlib import Path
import json,hashlib,csv
from PIL import Image
from docx import Document
import openpyxl
R=Path(__file__).resolve().parents[1]
def test_gate3_historical_manifest_bytes():
 for n,h in json.loads((R/'manuscript/gate3_historical_fingerprints.json').read_text()).items():assert hashlib.sha256((R/n).read_bytes()).hexdigest()==h,n

def test_gate3_figures():
 pngs=list((R/'figures').glob('Figure*.png'));assert len(pngs)==5
 for png in pngs:
  for ext in ['png','tiff']:
   with Image.open(png.with_suffix('.'+ext)) as im:
    im.load();assert min(im.size)>500
    if ext=='tiff':assert tuple(round(v)for v in im.info['dpi'])==(600,600)
  assert png.with_suffix('.pdf').read_bytes().startswith(b'%PDF')

def test_gate3_tables_and_workbook():
 for p in (R/'tables').glob('Table*.tsv'):
  with p.open() as f:a=list(csv.reader(f,delimiter='\t'))
  with p.with_suffix('.csv').open() as f:b=list(csv.reader(f))
  assert a==b and len(a)>1
 assert len(list((R/'tables').glob('Table*.tsv')))==3
 w=openpyxl.load_workbook(R/'supplementary/Supplementary_Tables_S1_to_S8.xlsx',read_only=True)
 try:
  assert len(w.sheetnames)==9
  receipt=json.loads((R/'supplementary/gate3_table_source_coverage.json').read_text())
  for r in receipt['source_files']:assert hashlib.sha256((R/r['path']).read_bytes()).hexdigest()==r['sha256']
  for meta in receipt['sheets']:
   sh=w[meta['sheet']];assert sh.max_row==meta['rows']+5 and sh.max_column==meta['columns']+1
  for s in w:
   assert s.max_row>1 and s.max_column>1
 finally:w.close()

def test_gate3_references_verified():
 with (R/'manuscript/reference_doi_audit.tsv').open() as f:rows=list(csv.DictReader(f,delimiter='\t'))
 assert rows and all(r['verified'].lower()=='true'for r in rows)
 import re
 doc=Document(R/'manuscript/PVJ_Manuscript_Draft.docx')
 text=' '.join(p.text for p in doc.paragraphs)+' '.join(c.text for t in doc.tables for row in t.rows for c in row.cells)
 for row in rows:
  label=re.sub(r'\s*\((\d{4}[a-z]?)\)$',r', \1',row['author_year'])
  assert row['author_year'] in text or any(label in group for group in re.findall(r'\(([^()]*\d{4}[^()]*)\)',text)),row['doi']
  assert row['doi'] in text,row['doi']
 m=json.loads((R/'manuscript/manuscript_metrics.json').read_text());assert m['cited_dois']==m['reference_dois'];assert len(m['reference_dois'])==len(rows)

def test_gate3_manuscript_and_claims():
 from src.gate3_verify_manuscript_numbers import verify
 assert len(verify())>40
 for n in ['PVJ_Manuscript_Draft.docx','Cover_Letter_PVJ.docx']:
  d=Document(R/'manuscript'/n);assert '[AUTHOR_METADATA_PLACEHOLDER]'in' '.join(p.text for p in d.paragraphs)

def test_gate3_manifest():
 m=json.loads((R/'manifests/gate3_sha256.json').read_text());assert m
 for n,h in m.items():assert hashlib.sha256((R/n).read_bytes()).hexdigest()==h,n
