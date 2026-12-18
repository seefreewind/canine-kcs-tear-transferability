"""Freeze Gate2 artifacts only; never rewrite a historical manifest."""
from pathlib import Path
import hashlib,json,sys
R=Path(__file__).resolve().parents[1];O=R/'data/processed/gate2'
def freeze(include_logs=False):
 files=[p for d in [O,R/'data/raw/gate2'] for p in d.rglob('*') if p.is_file() and not p.name.startswith('._')]
 files+=list((R/'src').glob('gate2*.py'))+list((R/'tests').glob('test_gate2*.py'))+[R/'tests/conftest.py']
 files+=[p for p in (R/'reports').glob('gate2_*')if include_logs or p.suffix!='.log']
 m={str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(set(files))if p.is_file()}
 (R/'manifests/gate2_sha256.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
 print(len(m))
if __name__=='__main__':freeze('--include-logs' in sys.argv)
