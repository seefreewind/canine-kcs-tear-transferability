"""Validate shipped hashes and losslessly restore gzip-compressed frozen tables."""
from pathlib import Path
import gzip,hashlib,json
R=Path(__file__).resolve().parents[1]
for x in json.loads((R/'release_data_inventory.json').read_text()):
 p=R/x['path'];assert hashlib.sha256(p.read_bytes()).hexdigest()==x['distributed_sha256'],p
 if x['compressed']:
  out=R/x['original_path'];content=gzip.decompress(p.read_bytes());assert hashlib.sha256(content).hexdigest()==x['original_sha256'];out.write_bytes(content)
print('All distributed inputs verified; compressed tables restored.')
