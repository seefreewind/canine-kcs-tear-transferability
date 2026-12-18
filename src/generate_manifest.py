import hashlib,json,argparse
from common import ROOT

def main():
 parser=argparse.ArgumentParser();parser.add_argument('--stage',choices=['gate0','gate0_5','gate0_6'],default='gate0_5');args=parser.parse_args()
 files=sorted(p for directory in ['data/raw','data/processed'] for p in (ROOT/directory).rglob('*') if p.is_file() and not p.name.startswith('._'))
 result={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
 (ROOT/('manifests/'+args.stage+'_sha256.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2))
 print('SHA256 files:',len(result))
if __name__=='__main__':main()
