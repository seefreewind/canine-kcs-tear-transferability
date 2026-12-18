"""Bounded official annotation completion for existing human canonical identities."""
from pathlib import Path
import requests,json,hashlib,time,concurrent.futures,csv
from gate1_5_compartment_flux_decoupling import index_entries
R=Path(__file__).resolve().parents[1];O=R/'data/processed/gate1_5';C=O/'compartment_api';C.mkdir(exist_ok=True)
FIELDS='accession,organism_id,gene_names,cc_subcellular_location,cc_tissue_specificity,keyword'
def run():
 idx=index_entries();known=json.loads((O/'incremental_uniprot_entries.json').read_text());need=[];selected=set()
 for acc,e in known.items():
  if e.get('organism',{}).get('taxonId')!=9606:continue
  genes={x.get('geneName',{}).get('value')for x in e.get('genes',[]) if x.get('geneName',{}).get('value')}
  if len(genes)==1:selected.add(acc)
 final=O/'four_state_evidence.tsv'
 if final.exists():
  with final.open(newline='')as f:final_rows=list(csv.DictReader(f,delimiter='\t'))
  selected={r.get('human_canonical_uniprot')or r.get('source_canonical_uniprot')or r.get('canonical_uniprot','')for r in final_rows if r.get('ortholog_key')and ';'not in r['ortholog_key']}
  selected.discard('')
 for acc in selected:
  old=idx.get(acc)
  if old and(old[1].name=='compartment_uniprot_entries.json'or(old[1].name!='incremental_uniprot_entries.json'and(old[0].get('comments')or old[0].get('keywords')))):continue
  need.append(acc)
 chunks=[sorted(need)[i:i+100]for i in range(0,len(need),100)]
 def fetch(accs):
  params={'query':'organism_id:9606 AND ('+' OR '.join('accession:'+a for a in accs)+')','format':'json','size':500,'fields':FIELDS};key=hashlib.sha256(json.dumps(params,sort_keys=True).encode()).hexdigest()[:20];p=C/(key+'.json')
  if p.exists():return json.loads(p.read_text())
  url='https://rest.uniprot.org/uniprotkb/search';record={'url':url,'params':params,'requested_accessions':accs,'field_completeness':'EXPLICIT_SUBCELLULAR_TISSUE_KEYWORD_REQUEST'}
  try:
   response=requests.get(url,params=params,timeout=(15,90));record.update(status=response.status_code,response_url=response.url,response=response.json(),ok=response.status_code==200)
  except Exception as e:record.update(ok=False,error=repr(e))
  p.write_text(json.dumps(record,ensure_ascii=False,sort_keys=True,indent=2)+'\n');return record
 print(json.dumps({'annotation_needed':len(need),'batches':len(chunks),'fields':FIELDS}),flush=True)
 if not chunks:return
 results=[]
 with concurrent.futures.ThreadPoolExecutor(max_workers=4)as pool:
  for result in pool.map(fetch,chunks):results.append(result)
 existing_path=O/'compartment_uniprot_entries.json';entries=json.loads(existing_path.read_text())if existing_path.exists()else {}
 for result in results:
  if result.get('ok'):
   for e in result['response'].get('results',[]):
    if e.get('organism',{}).get('taxonId')==9606:entries[e['primaryAccession']]=e
 (O/'compartment_uniprot_entries.json').write_text(json.dumps(entries,ensure_ascii=False,sort_keys=True,indent=2)+'\n');all_requested=set();all_records=[]
 for rp in C.glob('*.json'):
  if rp.name.startswith('.'):continue
  rr=json.loads(rp.read_text());all_records.append(rr);all_requested.update(rr.get('requested_accessions',[]))
 receipt={'actual_current_selected_universe_count':len(selected),'latest_needed_count':len(need),'scope':'Only existing current unique-human-gene canonical accessions, no new candidate studies/proteins','requested_fields':FIELDS,'needed_accessions':sorted(all_requested),'requested_count':len(all_requested),'returned_primary_entries':len(entries),'batch_size_max':100,'batches':len(all_records),'latest_batches':len(results),'failed_batches':sum(not x.get('ok')for x in all_records),'annotation_completion_is_not_new_canonical_or_orthology_mapping':True}
 (O/'compartment_annotation_completion_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt|{'needed_accessions':'omitted'}),flush=True)
if __name__=='__main__':run()
