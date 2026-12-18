from pathlib import Path
import requests,json,hashlib,time,datetime,threading
ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/'data/raw'; OUT=ROOT/'data/processed'
LOCK=threading.Lock()
def fetch(url,params=None,kind='json',folder='api_snapshots',name=None):
 key=name or hashlib.sha256((url+json.dumps(params,sort_keys=True)).encode()).hexdigest()[:24]+('.json' if kind=='json' else '.xml')
 p=RAW/folder/key;p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists():
  return json.loads(p.read_text()) if kind=='json' else p.read_bytes()
 error=''
 for attempt in range(2):
  try:
   r=requests.get(url,params=params,timeout=(12,25),headers={'User-Agent':'TearProteomics-Gate0/1.0','Accept':'application/json' if kind=='json' else '*/*'},stream=True)
   r.raise_for_status()
   if int(r.headers.get('Content-Length',0))>=100_000_000:raise ValueError('SIZE_LIMIT')
   chunks=[];total=0
   for chunk in r.iter_content(1024*1024):
    total+=len(chunk)
    if total>=100_000_000:raise ValueError('SIZE_LIMIT')
    chunks.append(chunk)
   payload=b''.join(chunks)
   obj=json.loads(payload) if kind=='json' else payload
   p.write_bytes((json.dumps(obj,ensure_ascii=False,indent=2).encode() if kind=='json' else obj))
   with LOCK:
    with (ROOT/'manifests/requests.jsonl').open('a') as f:f.write(json.dumps({'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'url':r.url,'status':r.status_code,'path':str(p.relative_to(ROOT))})+'\n')
   return obj
  except Exception as e:error=str(e);time.sleep(attempt+1)
 with LOCK:
  with (ROOT/'manifests/errors.jsonl').open('a') as f:f.write(json.dumps({'url':url,'params':params,'error':error})+'\n')
 return {} if kind=='json' else b''
