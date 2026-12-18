"""One bounded official GCC2 rescue attempt; cached entirely inside Gate1 outputs."""
from pathlib import Path
import concurrent.futures as cf,json,hashlib,requests
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'data/processed/gate1';CACHE=OUT/'source_conflict_query_cache';CACHE.mkdir(exist_ok=True)
def js(x):return json.dumps(x,sort_keys=True,ensure_ascii=False)
def get(url,params=None):
 k=hashlib.sha256((url+js(params)).encode()).hexdigest()[:24];p=CACHE/(k+'.json')
 if p.exists():return json.loads(p.read_text())
 meta={'url':url,'params':params,'receipt_path':str(p.relative_to(ROOT))}
 try:
  r=requests.get(url,params=params,timeout=(7,18),headers={'User-Agent':'TearProteomics-Gate1-conflict-audit'});meta.update(status=r.status_code,ok=r.ok,response=r.json() if 'json' in r.headers.get('Content-Type','') else r.text)
 except Exception as exc:meta.update(ok=False,error=str(exc))
 p.write_text(js(meta));return meta
queries=[('https://rest.uniprot.org/uniprotkb/search',{'query':f'(organism_id:{tax}) AND (gene_exact:GCC2)','format':'json','size':50}) for tax in [9606,9615]]
with cf.ThreadPoolExecutor(max_workers=2) as ex:res=list(ex.map(lambda z:get(*z),queries))
human=[p for z in res if z.get('ok') and isinstance(z.get('response'),dict) for p in z['response'].get('results',[]) if p.get('organism',{}).get('taxonId')==9606 and any(g.get('geneName',{}).get('value')=='GCC2' for g in p.get('genes',[]))]
human.sort(key=lambda p:(p.get('entryType')!='UniProtKB reviewed (Swiss-Prot)',-p.get('sequence',{}).get('length',0)))
if human:
 h=human[0];ids=sorted({z['value'].split('.')[0] for x in h.get('uniProtKBCrossReferences',[]) if x.get('database')=='Ensembl' for z in x.get('properties',[]) if z.get('key')=='GeneId'})
 for hid in ids[:2]:res.append(get('https://rest.ensembl.org/homology/id/human/'+hid,{'content-type':'application/json','target_species':'canis_lupus_familiaris','type':'orthologues','sequence':'none'}))
(OUT/'gcc2_rescue_query_receipt.json').write_text(js({'attempt':'single bounded official query batch, no retries','requests':res}));print([(z.get('status'),z.get('url')) for z in res])
