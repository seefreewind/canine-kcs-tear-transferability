"""Gate 3.5 current-reference contracts, independent of historical label style."""
from pathlib import Path
from collections import defaultdict
import hashlib,json,re,unicodedata,csv
from docx import Document
R=Path(__file__).resolve().parents[1];S=R/'manuscript/gate3_5/gate3_4_snapshot'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb')as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def readjson(n):return json.loads((R/n).read_text())
def rawrefs():return readjson('manuscript/references_verified.json')
def label(z):
 return 'The UniProt Consortium (2025)'if z['doi']=='10.1093/nar/gkae1010'else z['author_year']
def md():return (R/'manuscript/PVJ_Manuscript_Draft.md').read_text()
def doc():return Document(R/'manuscript/PVJ_Manuscript_Draft.docx')
def bib_entries():
 s=(R/'manuscript/references_verified.bib').read_text();entries=re.split(r'(?m)^@article\{',s)[1:];out=[]
 for entry in entries:
  doi=re.search(r'(?m)^  doi = \{([^}]+)\}',entry)[1]
  title=re.search(r'(?m)^  title = \{\{(.*)\}\}',entry)[1]
  out.append((doi,title,entry))
 return out
def reference_lists():
 m=md().split('## References\n\n',1)[1].split('## Table',1)[0]
 ml=[p for p in m.split('\n\n')if 'https://doi.org/'in p]
 d=doc();active=False;dl=[]
 for p in d.paragraphs:
  if p.text=='References':active=True;continue
  if active and p.style.name=='Heading 1':break
  if active and 'https://doi.org/'in p.text:dl.append(p.text)
 return ml,dl
def section(t,start,end):return t.split(start,1)[1].split(end,1)[0]
def plain(text):return text.replace('*q*','q').replace('*P*','P')

def test_gate3_5_all_historical_manifests_and_displays_unchanged():
 for n,h in readjson('manuscript/gate3_5/historical_manifest_hashes.json').items():assert sha(R/n)==h,n
 for n,h in readjson('manuscript/gate3_5/unchanged_assets_sha256.json').items():assert sha(R/n)==h,n
 for n in ['references_verified.json','refs_verified.json','reference_doi_audit.tsv','number_provenance.json','numeric_verification.json','manuscript_metrics.json','Cover_Letter_PVJ.docx']:
  assert sha(R/'manuscript'/n)==sha(S/'manuscript'/n),n
 # Every superseded byte remains available in the verified complete snapshot.
 for n,h in readjson('manifests/gate3_4_sha256.json').items():assert sha(S/n)==h,n

def test_gate3_5_reference_order_all_formats():
 refs={z['doi']:z for z in rawrefs()}
 def normalized(s):return ''.join(c for c in unicodedata.normalize('NFD',s)if not unicodedata.combining(c)).casefold()
 def first_author_key(doi):
  z=refs[doi];a=z['authors'][0];family=a.get('family')or a.get('name','');family=re.sub(r'^the\s+','',family,flags=re.I)
  return normalized(family),normalized(a.get('initials','')),int(z['year'])
 expected=sorted(refs,key=lambda k:(first_author_key(k),normalized(refs[k]['title']),k))
 ml,dl=reference_lists();orders=[]
 for paragraphs in (ml,dl):
  order=[re.search(r'https://doi.org/(\S+)',p)[1]for p in paragraphs];assert order==expected;orders.append(order)
 b=[doi for doi,_,_ in bib_entries()];assert b==expected
 assert len(expected)==len(set(expected))==51
 assert expected.index('10.1016/j.ajo.2025.09.035')<expected.index('10.1016/j.jtos.2025.05.004')<expected.index('10.1038/srep29629')
 assert expected.index('10.1186/s13075-017-1228-x')<expected.index('10.1186/s13075-019-1961-4')
 assert expected.index('10.3390/ani10122416')<expected.index('10.3390/ani15070904')
 assert expected.index('10.1093/nar/gkae1010')<expected.index('10.1038/s41592-019-0686-2')


def test_gate3_5_sentence_case_preserves_all_title_words():
 refs={z['doi']:z for z in rawrefs()};entries=bib_entries();ml,dl=reference_lists()
 exact={
 '10.1111/vop.70223':'Canine tear proteomics: a new frontier in veterinary ophthalmology',
 '10.1111/j.2517-6161.1995.tb02031.x':'Controlling the false discovery rate: a practical and powerful approach to multiple testing',
 '10.1167/iovs.67.10.8':'Association of IL-8 and IL-18 expression with histone-associated NETosis in aqueous-deficient and evaporative dry eye disease',
 '10.3390/ijms242015115':'Meibomian gland dysfunction is associated with low levels of immunoglobulin chains and cystatin-SN',
 '10.1016/j.ajo.2025.05.033':'TFOS DEWS III: diagnostic methodology',
 '10.1093/nar/gkae1010':'UniProt: the Universal Protein Knowledgebase in 2025',
 '10.2202/1544-6115.1585':'Permutation P-values should never be zero: calculating exact P-values when permutations are randomly drawn'}
 allowed={'Universal','Protein','Knowledgebase','Sjögren’s','Sjogren’s','Schirmer','Python','P-values','MALDI-TOF','RefSeq','SciPy','UniProt','InterPro','HCOP','HGNC','PGNC','NETosis','NCBI','API','TFOS','DEWS','II','III','UK','PRISMA','IL-8','IL-18','LC-MS/MS','A','MMP-9'}
 for doi,title,_ in entries:
  # BibTeX escapes are presentation; title vocabulary and punctuation are retained.
  assert title.casefold()==refs[doi]['title'].casefold(),doi
  assert title[0].isupper()
  if doi in exact:assert title==exact[doi]
  for token in re.findall(r"[^\W\d_][\w’'/-]*",title)[1:]:
   if token[0].isupper():assert token in allowed,(doi,token)
  display=title.replace('‐','-').replace('‑','-').rstrip('.')
  assert any(display in p for p in ml),doi
  assert any(display in p for p in dl),doi
 # Acronym/property spellings must survive wherever the raw source contains them.
 for term in ['MALDI-TOF','MMP-9','TFOS DEWS II','TFOS DEWS III','PRISMA','UniProt','HGNC','PGNC','RefSeq','SciPy','NETosis','Sjögren’s','UK','IL-8','IL-18']:
  for doi,title,_ in entries:
   if term in refs[doi]['title']:assert term in title,(doi,term)


def test_gate3_5_corrected_citation_positions_both_formats():
 from src.gate3_1_citation_format import cleanup
 assert cleanup('Prasad et al. (2026) (DOI 10.1167/iovs.67.10.8)')=='Prasad et al. (2026) (DOI 10.1167/iovs.67.10.8)'
 assert cleanup('Assay. (A, 2026) (B, 2020)')=='Assay (B, 2020; A, 2026).'
 for t in [plain(md()),'\n\n'.join(p.text for p in doc().paragraphs)]:
  two_four=section(t,'2.4 Physical constraints','2.5 Sequence analysis')
  assert 'Sampling comparisons and treatment contrasts were audited separately from KCS disease effects (Sussadee et al., 2021; Ritchoo et al., 2022).'in two_four
  formula=two_four.split('The maintenance threshold',1)[1]
  assert 'Ritchoo'not in formula and '(Yogo et al., 2026).'in formula
  two_two=section(t,'2.2 Identity and human integration','2.3 Cross-species statistics')
  assert 'Primary bidirectional and No-IOVS sensitivity'in two_two
  assert not re.search(r'(?:^|[.!?]\s+)primary bidirectional',two_two)
  assert 'for Prasad et al. (2026) (DOI 10.1167/iovs.67.10.8)'in two_two
  three_one=section(t,'3.1 Unequal evidence coverage','3.2 Replication depended')
  assert three_one.count('Perumal et al. (2016)')==2
  assert 'existing Perumal parent'not in three_one and 'Perumal subtype discovery tables'not in three_one
  three_three=section(t,'3.3 Overlap','3.4 Concentration')
  assert 'The canine diabetes contrast (Winiarczyk et al., 2020) supplied'in three_three
  two_five=section(t,'2.5 Sequence analysis','2.6 Decision rules')
  assert '(Ahmad et al., 2025; The UniProt Consortium, 2025)'in two_five
  assert 'The UniProt Consortium et al.'not in t
 ml,dl=reference_lists()
 for paragraphs in (ml,dl):
  entry=next(p for p in paragraphs if 'https://doi.org/10.1093/nar/gkae1010'in p)
  assert entry.startswith('The UniProt Consortium. 2025. UniProt:')
 b=next(e for doi,_,e in bib_entries()if doi=='10.1093/nar/gkae1010')
 assert 'author = {{The UniProt Consortium}}'in b and 'Bateman'not in b


def test_gate3_5_citation_closure_51_no_orphans():
 refs=rawrefs();labels={re.sub(r'\s*\((\d{4})\)$',r', \1',label(r))for r in refs}
 d=doc();t='\n'.join(p.text for p in d.paragraphs)
 t+='\n'+'\n'.join(c.text for table in d.tables for row in table.rows for c in row.cells)
 for text in [md(),t]:
  # Exclude bibliography paragraphs from the evidence of in-text citation.
  before=text.split('References',1)[0]
  after=text.split('References',1)[1]
  table_text=after[after.find('Table 1.'):]if 'Table 1.'in after else''
  prose=before+'\n'+table_text
  for r in refs:
   natural=label(r);parenthetic=re.sub(r'\s*\((\d{4})\)$',r', \1',natural)
   assert natural in prose or parenthetic in prose,r['doi']
  parsed={c.strip()for group in re.findall(r'\(([^()]*\d{4}[^()]*)\)',prose)for c in group.split(';')if re.search(r',\s*(?:19|20)\d{2}\b',c)}
  assert not parsed-labels,parsed-labels
  assert '[AUTHOR_METADATA_PLACEHOLDER]'in text
 assert all(r['verified']for r in refs)


def test_gate3_5_only_requested_prose_changed_and_embedded_assets_identical():
 old=Document(S/'manuscript/PVJ_Manuscript_Draft.docx');new=doc()
 def before_references(d):
  out=[]
  for p in d.paragraphs:
   if p.text=='References':break
   out.append(p.text)
  return out
 a=before_references(old);b=before_references(new);assert len(a)==len(b)
 allowed=('Source identifiers were normalized','The concentration–wetting proxy multiplied','Canonical human and domestic-dog sequences','3.1 Unequal evidence coverage','The rescue changed the meaning','Zero-overlap sign comparisons')
 changed=[]
 for p,q in zip(a,b):
  if p!=q:assert p.startswith(allowed),p;changed.append(p)
 assert len(changed)==6
 assert [t._tbl.xml for t in old.tables]==[t._tbl.xml for t in new.tables]
 assert sorted(sha_bytes(r.target_part.blob)for r in old.part.rels.values()if 'image'in r.reltype)==sorted(sha_bytes(r.target_part.blob)for r in new.part.rels.values()if 'image'in r.reltype)
 assert len(old.sections)==len(new.sections)
 assert md().split('## Abstract')[1].split('## 1. Introduction')[0]==(S/'manuscript/PVJ_Manuscript_Draft.md').read_text().split('## Abstract')[1].split('## 1. Introduction')[0]
 from src.gate3_verify_manuscript_numbers import verify
 assert len(verify())==76

def sha_bytes(b):return hashlib.sha256(b).hexdigest()


def test_gate3_5_render_projection_deterministic():
 from src.gate3_5_reference_style import render_references,write_bib
 from copy import deepcopy
 refs=rawrefs();before=deepcopy(refs)
 a=json.dumps(render_references(refs),ensure_ascii=False,sort_keys=True)
 b=json.dumps(render_references(refs),ensure_ascii=False,sort_keys=True)
 assert a==b and refs==before


def test_gate3_5_manifest_complete():
 manifest=readjson('manifests/gate3_5_sha256.json')
 for n in ['manuscript/PVJ_Manuscript_Draft.docx','manuscript/PVJ_Manuscript_Draft.md','manuscript/references_verified.bib','src/gate3_5_reference_style.py','tests/test_gate3_5.py']:assert n in manifest
 for n,h in manifest.items():assert sha(R/n)==h,n
