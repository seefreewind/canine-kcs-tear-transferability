"""Bounded existing-case repair: explicit NCBI success-empty semantics and native prior bridges."""
import json,shutil
from pathlib import Path
import gate0_6_mapping as m
import pandas as pd
p=m.OLD;old=pd.read_csv(p/'unified_ortholog_map.tsv',sep='\t',dtype=str).fillna('')
# Source records from original frozen tables only; no new cohorts or candidate families.
selected=[]
for path in (m.RAW/'units').glob('*.json'):
 if path.name.startswith('._'):continue
 row=json.loads(path.read_text())
 refresh=(row.get('ncbi_status')=='API_OR_CANONICAL_QUERY_INCOMPLETE' and row.get('compara_status')=='SUCCESS_EMPTY') or (row.get('source_canonical_uniprot')=='P81709' and row.get('evidence_tier')==m.UN) or row.get('evidence_tier')==m.IG
 if row.get('protein_id_raw')=='P60529':refresh=True
 if refresh:
  backup=m.RAW/'unit_receipts_before_parser_repair';backup.mkdir(exist_ok=True)
  shutil.copyfile(path,backup/path.name);path.unlink();selected.append(row['source_key'])
print('Bounded existing-case receipts refreshed',len(selected),flush=True)
m.main()
