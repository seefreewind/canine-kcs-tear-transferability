"""Gate 0.6: native canonical identity and cross-species gene orthology are independent."""
from pathlib import Path
import concurrent.futures as cf,datetime,gzip,hashlib,io,json,re,threading,time
import pandas as pd
import requests
ROOT=Path(__file__).resolve().parents[1]; OLD=ROOT/'data/processed'; RAW=ROOT/'data/raw/gate0_6'; RAW.mkdir(parents=True,exist_ok=True)
KEYS=['cohort_id','protein_id_raw','gene_symbol_raw','protein_name_raw','source_species']
T1='TIER1_ENSEMBL_COMPARA';T2='TIER2_NCBI_OR_HCOP_ORTHOLOG';T3='TIER3_PARALOG_OR_FAMILY_ONLY';ABS='TRUE_ABSENCE_OR_UNANNOTATED_IN_DOG';IG='IG_MULTILOCUS';UN='UNRESOLVED_ID_BRIDGE'
RES='RESOLVED_WITHIN_SPECIES'; HCOP='https://storage.googleapis.com/public-download-files/hcop/human_dog_hcop_fifteen_column.txt.gz'
LOCK=threading.RLock(); REQLOCKS={};LAST_NCBI=0
ENTRIES={p['primaryAccession']:p for vv in json.loads((OLD/'uniprot_candidates.json').read_text()).values() for p in vv}

def js(x):return json.dumps(x,ensure_ascii=False,sort_keys=True)
def rel(p):return str(p.relative_to(ROOT))
def tax(p):return int(p.get('organism',{}).get('taxonId',0))
def genes(p):return [g['geneName']['value'] for g in p.get('genes',[]) if g.get('geneName',{}).get('value')]
def names(p):
 d=p.get('proteinDescription',{});out=[]
 for b in [d.get('recommendedName',{})]+d.get('alternativeNames',[])+d.get('submissionNames',[]):
  out += [b['fullName']['value']] if b.get('fullName',{}).get('value') else []
  out += [z['value'] for z in b.get('shortNames',[]) if z.get('value')]
 return out

def norm(x):return re.sub('[^a-z0-9]','',str(x).lower())
def rank(p):
 ref=any(x.get('database')=='Proteomes' and x.get('id')=='UP000002254' for x in p.get('uniProtKBCrossReferences',[]))
 return (p.get('entryType')!='UniProtKB reviewed (Swiss-Prot)',not ref,p.get('proteinDescription',{}).get('flag')=='Fragment',-p.get('sequence',{}).get('length',0),p.get('primaryAccession',''))
def refs(p,db):return sorted({x['id'] for x in p.get('uniProtKBCrossReferences',[]) if x.get('database')==db})
def ensg(p):return sorted({z['value'].split('.')[0] for x in p.get('uniProtKBCrossReferences',[]) if x.get('database')=='Ensembl' for z in x.get('properties',[]) if z.get('key')=='GeneId'})
def native_gene_id(p):return ';'.join('NCBIGene:'+x for x in refs(p,'GeneID')) or ';'.join(ensg(p))

def fetch(url,params=None,binary=False):
 """Every success/error is immutable within this stage. Old frozen responses are read only."""
 global LAST_NCBI
 key=hashlib.sha256((url+js(params)).encode()).hexdigest()[:24]; body=RAW/(key+'.body');receipt=RAW/(key+'.receipt.json')
 with LOCK: lock=REQLOCKS.setdefault(key,threading.RLock())
 with lock:
  if receipt.exists():
   meta=json.loads(receipt.read_text());content=body.read_bytes() if body.exists() else b''
  else:
   content=b'';meta={'url':url,'params':params,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'ok':False,'status':None}
   oldkey=hashlib.sha256((url+json.dumps(params,sort_keys=True)).encode()).hexdigest()[:24]+'.json'; prior=ROOT/'data/raw/api_snapshots'/oldkey
   if not binary and prior.exists():
    try:
     d=json.loads(prior.read_text())
     if d and (not isinstance(d,dict) or not d.get('error')):content=prior.read_bytes();meta.update(ok=True,status=200,reused_from=rel(prior))
    except (ValueError,AttributeError):pass
   if not content:
    try:
     if 'api.ncbi.nlm.nih.gov' in url:
      with LOCK:
       time.sleep(max(0,0.36-(time.monotonic()-LAST_NCBI)));LAST_NCBI=time.monotonic()
     r=requests.get(url,params=params,timeout=(8,22),headers={'User-Agent':'TearProteomics-Gate0.6/1.0'});content=r.content
     meta.update(status=r.status_code,ok=r.ok,final_url=r.url,headers={k:v for k,v in r.headers.items() if k.lower() in ['date','last-modified','etag','content-type']})
     if not r.ok:meta['error']='HTTP '+str(r.status_code)
    except requests.RequestException as e:meta['error']=repr(e)
   body.write_bytes(content);meta.update(bytes=len(content),sha256=hashlib.sha256(content).hexdigest());receipt.write_text(js(meta))
  if not meta.get('ok'):return None,rel(receipt)
  if binary:return content,rel(receipt)
  try:return json.loads(content),rel(receipt)
  except ValueError:return None,rel(receipt)

def en(path,params=None):return fetch('https://rest.ensembl.org/'+path,{'content-type':'application/json',**(params or {})})
def search(query):
 d,path=fetch('https://rest.uniprot.org/uniprotkb/search',{'query':query,'format':'json','size':500})
 rr=d.get('results',[]) if isinstance(d,dict) else []
 with LOCK:ENTRIES.update({p['primaryAccession']:p for p in rr if p.get('primaryAccession')})
 return rr,path

def lookup_entries(token):
 token=re.sub(r'-\d+$','',token)
 with LOCK:pp=list(ENTRIES.values())
 matches=[p for p in pp if token in [p.get('primaryAccession'),p.get('uniProtkbId')]+p.get('secondaryAccessions',[])]
 if matches:return sorted(matches,key=rank),['data/processed/uniprot_candidates.json']
 if re.fullmatch(r'[A-Z0-9]{6,10}|[A-Z0-9]+_[A-Z0-9]+',token):
  p,path=fetch('https://rest.uniprot.org/uniprotkb/'+token+'.json')
  if isinstance(p,dict) and p.get('primaryAccession') and p.get('entryType','').startswith('UniProtKB'):
   with LOCK:ENTRIES[p['primaryAccession']]=p
   return [p],[path]
  return [],[path]
 return [],[]

def matching(symbol,name,wanted,query=False):
 with LOCK:pp=[p for p in ENTRIES.values() if tax(p)==wanted]
 if symbol:
  matched=[]
  for p in pp:
   for g in p.get('genes',[]):
    vals=[g.get('geneName',{}).get('value','')]+[x.get('value','') for x in g.get('synonyms',[])]
    if any(v and v.casefold()==symbol.casefold() for v in vals):matched.append(p);break
 else:matched=[p for p in pp if norm(name) and norm(name) in {norm(n) for n in names(p)}]
 paths=['data/processed/uniprot_candidates.json']
 if not matched and query:
  q=f'(organism_id:{wanted}) AND '+(f'(gene_exact:{symbol})' if symbol else '(protein_name:"'+name.replace('"','')+'")')
  rr,path=search(q);paths=[path]
  return matching(symbol,name,wanted,False)[0],paths
 if not matched:return [],paths
 # The caller sees conflicting primary genes within the highest evidence class.
 matched=sorted({p['primaryAccession']:p for p in matched}.values(),key=rank);best=rank(matched[0])[:2]
 return [p for p in matched if rank(p)[:2]==best],paths

def choose(pp,explicit=''):
 if not pp:return None,False
 gg={g.casefold() for p in pp for g in genes(p)}
 if len(pp)>1 and len(gg)>1:return None,True
 return sorted(pp,key=rank)[0],False

def load_hcop():
 b,path=fetch(HCOP,binary=True)
 if b is None:return pd.DataFrame(),path
 try:return pd.read_csv(io.BytesIO(gzip.decompress(b)),sep='\t',dtype=str).fillna(''),path
 except (ValueError,OSError):return pd.DataFrame(),path
VERIFIED_DOG={};VERIFIED_TARGET={};HCOP_DF=None;HCOP_PATH=''; HCOP_HELP='data/raw/gate0_6/hcop_species_assembly_provenance.json'

def hcop_rows(h,ids):
 if HCOP_DF is None or HCOP_DF.empty:return [],False
 mask=HCOP_DF.human_entrez_gene.isin(refs(h,'GeneID'))|HCOP_DF.human_ensembl_gene.isin(ids)
 if not mask.any() and genes(h):mask=HCOP_DF.human_symbol.isin(genes(h))
 return HCOP_DF[mask].to_dict('records'),True

def canonical_human_ids(h,legacy):
 old=sorted({v for r in legacy for v in r.get('human_ensembl','').split(';') if v})
 if old and any(r.get('mapping_status')=='COMPARA_VERIFIED_ORTHOLOG' for r in legacy):return old,[]
 ids=ensg(h);paths=[]
 if len(ids)==1:return ids,paths
 selected=[]
 for g in genes(h):
  obj,path=en('xrefs/symbol/homo_sapiens/'+g,{'object_type':'gene'});paths.append(path)
  for rec in obj if isinstance(obj,list) else []:
   gid=rec.get('id','')
   if ids and gid not in ids:continue
   if not gid.startswith('ENSG'):continue
   loc,path=en('lookup/id/'+gid);paths.append(path)
   if loc and loc.get('display_name')==g and str(loc.get('seq_region_name','')) in [str(i) for i in range(1,23)]+['X','Y','MT']:selected.append(gid)
 return sorted(set(selected)) or old or ids[:4],paths

def bridge_dog(gid,symbol='',ncbi_id=''):
 with LOCK:pp=[p for p in ENTRIES.values() if tax(p)==9615 and (gid in ensg(p) or (ncbi_id and ncbi_id in refs(p,'GeneID')))]
 paths=[]
 for acc in VERIFIED_TARGET.get(gid,[]):
  if acc in ENTRIES and tax(ENTRIES[acc])==9615:pp.append(ENTRIES[acc])
 if not pp and ncbi_id:pp,path=search(f'(organism_id:9615) AND (xref:geneid-{ncbi_id})');paths.append(path);pp=[p for p in pp if ncbi_id in refs(p,'GeneID')]
 if not pp and symbol:
  candidates,path=matching(symbol,'',9615,True);paths+=path
  # A canonical official dog symbol is an identifier bridge, not orthology evidence.
  pp=[p for p in candidates if any(x.casefold()==symbol.casefold() for x in genes(p))]
 p=sorted(pp,key=rank)[0] if pp else None
 return p,paths

def orthology(h,legacy):
 paths=[];links=[];ids,pp=canonical_human_ids(h,legacy);paths+=pp
 complete=bool(ids) and not (len(ensg(h))>4 and len(ids)==4 and not any(r.get('mapping_status')=='COMPARA_VERIFIED_ORTHOLOG' for r in legacy))
 for hid in ids:
  obj,path=en('homology/id/human/'+hid,{'target_species':'canis_lupus_familiaris','type':'orthologues','sequence':'none'});paths.append(path)
  compara_path=path
  data=[r for r in obj.get('data',[]) if r.get('id')==hid] if isinstance(obj,dict) else []
  if not data:complete=False;continue
  for hh in data[0].get('homologies',[]):
   if int(hh.get('target',{}).get('taxon_id',0))!=9615:continue
   dg=hh['target']['id'];old=next((r for r in legacy if r.get('human_ensembl')==hid and r.get('dog_ensembl')==dg and r.get('dog_uniprot') in ENTRIES),None)
   p=ENTRIES[old['dog_uniprot']] if old else None
   look,path=en('lookup/id/'+dg);paths.append(path);symbol=(look or {}).get('display_name','')
   if p is None:p,pth=bridge_dog(dg,symbol);paths+=pth
   links.append({'human_ensembl':hid,'human_uniprot':h.get('primaryAccession',''),'dog_ensembl':dg,'dog_uniprot':p['primaryAccession'] if p else '', 'dog_symbol':symbol,'dog_taxon':9615,'relation_type':hh.get('type','ortholog_unspecified'),'evidence_tier':T1,'evidence_path':compara_path,'lookup_path':path,'source':'Ensembl Compara','source_perc_id':hh['source'].get('perc_id'),'target_perc_id':hh['target'].get('perc_id')})
 if links:return T1,links,paths,{'compara_status':'ORTHOLOG_PRESENT','ncbi_status':'NOT_QUERIED_TIER1','hcop_status':'NOT_QUERIED_TIER1'}
 states={'compara_status':'SUCCESS_EMPTY' if complete else 'API_OR_CANONICAL_QUERY_INCOMPLETE','ncbi_status':'NOT_QUERIED','hcop_status':'NOT_QUERIED'}
 if not complete:return UN,[],paths,states
 # Only actual successful Compara-empty results authorize Tier2 database fallback.
 human_ncbi=refs(h,'GeneID')
 if not human_ncbi:
  for symbol in genes(h):
   gene_report,path=fetch('https://api.ncbi.nlm.nih.gov/datasets/v2/gene/symbol/'+symbol+'/taxon/9606');paths.append(path)
   for report in gene_report.get('reports',[]) if isinstance(gene_report,dict) else []:
    g=report.get('gene',{})
    if str(g.get('tax_id'))=='9606' and str(g.get('symbol','')).casefold()==symbol.casefold():human_ncbi.append(str(g['gene_id']))
 ncbicomplete=bool(human_ncbi); ncbi_hits=[]
 for human_id in human_ncbi:
  obj,path=fetch('https://api.ncbi.nlm.nih.gov/datasets/v2/gene/id/'+human_id+'/orthologs',{'taxon_filter':'9615'});paths.append(path)
  if not isinstance(obj,dict):ncbicomplete=False;continue
  if obj=={}:
   # Protobuf JSON omits empty repeated reports and zero total_count. Verify the query gene itself first.
   proof,proofpath=fetch('https://api.ncbi.nlm.nih.gov/datasets/v2/gene/id/'+human_id);paths.append(proofpath)
   valid_source=[r.get('gene',{}) for r in proof.get('reports',[]) if str(r.get('gene',{}).get('gene_id'))==human_id and str(r.get('gene',{}).get('tax_id'))=='9606'] if isinstance(proof,dict) else []
   if not valid_source:ncbicomplete=False
   else:states.setdefault('ncbi_empty_contract_evidence',[]).append({'query_source_gene_id':human_id,'query_source_taxon':9606,'source_gene_lookup':proofpath,'ortholog_query':path,'contract':'taxon_filter9615 response HTTP200 empty protobuf reports; source gene independently exists; not an HTTP failure'})
   continue
  if 'reports' not in obj and 'total_count' not in obj:ncbicomplete=False;continue
  for r in obj.get('reports',[]):
   g=r.get('gene',{})
   if str(g.get('tax_id'))=='9615' and any(z.get('method')=='NCBI Ortholog' for z in g.get('gene_groups',[])):
    ncbi_hits.append((g,path,human_id))
 states['ncbi_status']='ORTHOLOG_PRESENT' if ncbi_hits else ('SUCCESS_EMPTY' if ncbicomplete else 'API_OR_CANONICAL_QUERY_INCOMPLETE')
 hr,hcok=hcop_rows(h,ids);states['hcop_status']='ORTHOLOG_ASSERTIONS_PRESENT' if hr else ('SUCCESS_EMPTY' if hcok else 'UNAVAILABLE');paths += [HCOP_PATH,HCOP_HELP]
 for g,path,hid in ncbi_hits:
  dg=(g.get('ensembl_gene_ids') or [''])[0];nid=g['gene_id'];p,pth=bridge_dog(dg,g.get('symbol',''),nid);paths+=pth
  links.append({'human_ncbi_gene_id':hid,'human_uniprot':h.get('primaryAccession',''),'human_ensembl_ids':ids,'dog_ncbi_gene_id':nid,'dog_ensembl_ids':g.get('ensembl_gene_ids',[]),'dog_uniprot':p['primaryAccession'] if p else '', 'dog_symbol':g.get('symbol',''),'dog_taxon':9615,'relation_type':'NCBI_Ortholog_cardinality_unspecified','evidence_tier':T2,'evidence_path':path,'source':'NCBI Ortholog','assembly_annotations':g.get('annotations',[])})
 if not links:
  for rec in hr:
   nid=rec.get('dog_entrez_gene','')
   if not nid.isdigit():
    tokens=re.findall(r'UniProtKB=([A-Z0-9]+)',rec.get('dog_assert_ids',''))
    if re.fullmatch(r'[A-Z0-9]{6,10}',rec.get('dog_ensembl_gene','')):tokens.append(rec['dog_ensembl_gene'])
    for token in sorted(set(tokens)):
     entries,entrypaths=lookup_entries(token);paths+=entrypaths
     for p in entries:
      if tax(p)!=9615:continue
      links.append({'human_ncbi_gene_id':rec.get('human_entrez_gene',''),'human_ensembl':rec.get('human_ensembl_gene',''),'human_uniprot':h.get('primaryAccession',''),'dog_ncbi_gene_id':next(iter(refs(p,'GeneID')),''),'dog_ensembl_ids':ensg(p),'dog_uniprot':p['primaryAccession'],'dog_symbol':next(iter(genes(p)),''),'dog_taxon':9615,'relation_type':'HCOP_ortholog_prediction_cardinality_unspecified','evidence_tier':T2,'evidence_path':HCOP_PATH,'taxonomy_evidence_paths':entrypaths,'source':'HCOP '+rec.get('support',''),'assembly_annotations':[],'hcop_assembly_caveat':'HCOP assembly mixture; exact current primary UniProt taxon9615 validated, no assembly inferred'})
    continue
   obj,path=fetch('https://api.ncbi.nlm.nih.gov/datasets/v2/gene/id/'+nid);paths.append(path)
   paths.append(path)
   gg=[r.get('gene',{}) for r in obj.get('reports',[])] if isinstance(obj,dict) else []
   valid=[g for g in gg if str(g.get('tax_id'))=='9615' and str(g.get('gene_id'))==nid]
   if not valid:
    p,pth=bridge_dog(rec.get('dog_ensembl_gene',''),'',nid);paths+=pth
    if p and tax(p)==9615 and nid in refs(p,'GeneID'):
     valid=[{'gene_id':nid,'tax_id':'9615','symbol':next(iter(genes(p)),''),'annotations':[],'taxonomy_basis':'Current UniProt primary taxon9615 with exact NCBI GeneID cross-reference','taxonomy_primary_uniprot':p['primaryAccession']}]
   if not valid:continue
   g=valid[0];p,pth=bridge_dog(rec.get('dog_ensembl_gene',''),g.get('symbol',''),nid);paths+=pth
   links.append({'human_ncbi_gene_id':rec.get('human_entrez_gene',''),'human_ensembl':rec.get('human_ensembl_gene',''),'human_uniprot':h.get('primaryAccession',''),'dog_ncbi_gene_id':nid,'dog_ensembl':rec.get('dog_ensembl_gene',''),'dog_uniprot':p['primaryAccession'] if p else '', 'dog_symbol':g.get('symbol',''),'dog_taxon':9615,'relation_type':'HCOP_ortholog_prediction_cardinality_unspecified','evidence_tier':T2,'evidence_path':HCOP_PATH,'taxonomy_evidence_path':path,'source':'HCOP '+rec.get('support',''),'assembly_annotations':g.get('annotations',[]),'hcop_assembly_caveat':'HCOP dog predictions mix ROS_Cfam_1.0 and legacy CanFam3.1; assertion IDs retained separately from NCBI assemblies'})
 if links:return T2,links,paths,states
 if ncbicomplete and hcok and not hr:return ABS,[],paths,states
 return UN,[],paths,states


def run_unit(key,legacy,anchor=False):
 out=dict(zip(KEYS,key));wanted=9615 if re.search('canis|dog|canine',key[4],re.I) else 9606
 source_key=hashlib.sha256(js(key).encode()).hexdigest()[:24];cache=RAW/'units'/f'{source_key}.json';cache.parent.mkdir(exist_ok=True)
 if cache.exists():return json.loads(cache.read_text())
 paths=['data/processed/unified_ortholog_map.tsv','data/processed/uniprot_candidates.json'];hit_tax=sorted({t for r in legacy for t in r.get('accession_actual_taxid','').split(';') if t})
 oldig=any(str(r.get('is_immunoglobulin','')).lower()=='true' for r in legacy)
 out.update(source_key=source_key,source_hit_taxon=';'.join(hit_tax),source_canonical_taxon='',source_canonical_uniprot='',source_canonical_gene_id='',source_gene_symbols='',canonical_resolution_status='UNRESOLVED_CANONICAL_ID',evidence_tier=UN,canonical_resolution_evidence='',orthology_evidence='',ortholog_targets_json='[]',contamination_evidence='',legacy_non_ig=not oldig,legacy_ortholog_mapped=any(r.get('mapping_status')=='COMPARA_VERIFIED_ORTHOLOG' for r in legacy),protein_accession_bridge_status='NO_ORTHOLOG_TARGET',human_canonical_uniprot='',dog_canonical_uniprot='',human_ensembl_ids='',dog_ensembl_ids='',relation_type='',compara_status='NOT_QUERIED',ncbi_status='NOT_QUERIED',hcop_status='NOT_QUERIED')
 tokens=[t for t in re.split(r'[;|\s]+',key[1]) if len(t)>3 and t not in ['HUMAN','CANLF']];pp=[]
 for tok in tokens:
  rr,pa=lookup_entries(tok);pp+=rr;paths+=pa
 pp=list({p['primaryAccession']:p for p in pp}.values());alltax=sorted({str(tax(p)) for p in pp if tax(p)})
 if not hit_tax:out['source_hit_taxon']=';'.join(alltax)
 # Explicit Ig source labels/current primary genes, including missed "Ig heavy chain" labels.
 ig=oldig or bool(re.search(r'^(?:Ig\s+(?:heavy|light)|immunoglobulin\s+(?:heavy|light))',key[3],re.I)) or any(re.fullmatch(r'(?:IGH[VDJC][A-Z0-9-]*|IGH[AGMDE][0-9]*(?:P[0-9]+)?|IG[KL][VJC][A-Z0-9-]*|IGLL[0-9]+)',g,re.I) for p in pp for g in genes(p)) or key[2]=='IGHG'
 if ig:
  out.update(canonical_resolution_status='EXCLUDED_IG_MULTILOCUS',evidence_tier=IG,contamination_evidence=js({'exclusion_type':'actual_immunoglobulin_multilocus_not_keratin_contaminant','source_protein_name':key[3],'current_primary_entries':[{'accession':p['primaryAccession'],'taxon':tax(p),'genes':genes(p),'names':names(p)} for p in pp],'legacy_ig_flag':oldig}),canonical_resolution_evidence='Immunoglobulin multi-locus identity audited separately from non-Ig canonical parsing',orthology_evidence='No single-locus transferable gene asserted')
  return finish(out,paths,cache)
 native=[p for p in pp if tax(p)==wanted];canon,ambiguous=choose(native,key[2]);method='Current primary/secondary accession or entry-name, native taxon verified'
 search_symbol=key[2]
 foreign_gene_symbols={g for p in pp if tax(p)!=wanted for g in genes(p)}
 if len(foreign_gene_symbols)==1:search_symbol=next(iter(foreign_gene_symbols))
 if not native:
  native,pa=matching(search_symbol,key[3],wanted,False);paths+=pa;canon,ambiguous=choose(native,search_symbol);method='Exact native geneName/official alias or normalized recommended/alternative/short protein name; ranked reviewed then reference proteome'
 native_ncbi=None
 # Reuse only an already-cached official native gene description matching the complete source name.
 first=re.split(r'[,;\s]+',key[3])[0]
 if canon is None and not ambiguous and wanted==9615 and re.fullmatch(r'[A-Z][A-Z0-9-]+',first):
  url='https://api.ncbi.nlm.nih.gov/datasets/v2/gene/symbol/'+first+'/taxon/9615'
  qkey=hashlib.sha256((url+js(None)).encode()).hexdigest()[:24];body=RAW/(qkey+'.body');receipt=RAW/(qkey+'.receipt.json')
  if receipt.exists() and body.exists() and json.loads(receipt.read_text()).get('ok'):
   try: native_reports=json.loads(body.read_text()).get('reports',[])
   except (ValueError,AttributeError):native_reports=[]
   hits=[r['gene'] for r in native_reports if str(r.get('gene',{}).get('tax_id'))=='9615' and norm(r.get('gene',{}).get('description',''))==norm(key[3])]
   if len(hits)==1:
    native_ncbi=hits[0];paths.append(rel(receipt));out.update(canonical_resolution_status=RES,source_canonical_gene_id='NCBIGene:'+str(native_ncbi['gene_id']),source_canonical_taxon='9615',source_gene_symbols=native_ncbi['symbol'],canonical_resolution_evidence='Complete source protein name equals current official NCBI taxon9615 gene description; canonical locus only, orthology assessed separately')
 # Human reference identity: a raw cross-species hit is retained, never relabelled as native.
 hp=[p for p in pp if tax(p)==9606]
 if not hp and canon and wanted==9615:
  hp=[ENTRIES[x] for x in VERIFIED_DOG.get(canon['primaryAccession'],[]) if x in ENTRIES and tax(ENTRIES[x])==9606]
 if not hp:
  hp=[ENTRIES[r['human_uniprot']] for r in legacy if r.get('human_uniprot') in ENTRIES and tax(ENTRIES[r['human_uniprot']])==9606]
 if not hp:
  symbol=next((g for p in pp for g in genes(p)),native_ncbi.get('symbol','') if native_ncbi else key[2]);hp,pa=matching(symbol,key[3],9606,False);paths+=pa
 h,hamb=choose(hp)
 if h is None and not hamb:
  # Bounded fresh query only for unresolved reference identities.
  symbol=next((g for p in pp for g in genes(p)),native_ncbi.get('symbol','') if native_ncbi else key[2]);hp,pa=matching(symbol,key[3],9606,True);paths+=pa;h,hamb=choose(hp)
 if wanted==9606 and canon is None and h is not None and not ambiguous:canon=h;method='Current human primary entry resolved from exact accession/official gene synonym or canonical protein name'
 # Preserve actual reviewed Can f 1 family evidence; no substitution by the OBP2B orthologue.
 canf=any(p.get('primaryAccession')=='O18873' for p in pp) or key[2]=='Can f 1'
 if canf:
  p=ENTRIES.get('O18873');lh=ENTRIES.get('P31025',{});shared=set(refs(p or {},'InterPro'))&set(refs(lh,'InterPro'))
  if p and tax(p)==wanted and shared:
   canon=p;out.update(evidence_tier=T3,orthology_evidence='Shared InterPro family domains '+','.join(sorted(shared))+'; no functional substitution or one-to-one orthology asserted',ortholog_targets_json=js([{'human_uniprot':'P31025','dog_uniprot':'O18873','dog_taxon':9615,'evidence_tier':T3,'source':'UniProt InterPro','shared_domains':sorted(shared)}]),human_canonical_uniprot='P31025',dog_canonical_uniprot='O18873',relation_type='family_homology_only')
 if out['evidence_tier']!=T3 and h:
  tier,links,pa,states=orthology(h,legacy);paths+=pa;out.update(states);out['evidence_tier']=tier;out['human_canonical_uniprot']=h['primaryAccession'];out['human_ensembl_ids']=';'.join(ensg(h));out['ortholog_targets_json']=js(links)
  out['dog_canonical_uniprot']=';'.join(sorted({v['dog_uniprot'] for v in links if v.get('dog_uniprot')}));out['dog_ensembl_ids']=';'.join(sorted({z for v in links for z in ([v['dog_ensembl']] if v.get('dog_ensembl') else v.get('dog_ensembl_ids',[]))}));out['relation_type']=';'.join(sorted({v['relation_type'] for v in links}));out['orthology_evidence']='Official gene-level orthology assertion with taxon9615 verification; targets are aligned JSON records' if links else ('Successful Compara and NCBI/HCOP negatives; annotation omission remains possible, not evolutionary loss' if tier==ABS else 'Orthology evidence incomplete: HTTP/query/ID failures are not biological negatives')
  if wanted==9615 and not canon and not ambiguous and links:
   accessions=[v.get('dog_uniprot') for v in links if v.get('dog_uniprot') in ENTRIES]
   canon=ENTRIES[accessions[0]] if len(set(accessions))==1 else None
   gids=sorted({('NCBIGene:'+str(v['dog_ncbi_gene_id'])) if v.get('dog_ncbi_gene_id') else v.get('dog_ensembl','') for v in links if v.get('dog_ncbi_gene_id') or v.get('dog_ensembl')})
   if gids:
    out.update(canonical_resolution_status=RES,source_canonical_gene_id=';'.join(gids),source_canonical_taxon='9615',source_gene_symbols=';'.join(sorted({v.get('dog_symbol','') for v in links if v.get('dog_symbol')})),canonical_resolution_evidence='Formal taxon9615 gene orthology supplies native canonical locus; original cross-species source_hit_taxon retained; protein accession may remain unavailable')
  if wanted==9606 and canon is None and h and not ambiguous:canon=h
 if canon and not ambiguous:
  out.update(canonical_resolution_status=RES,source_canonical_uniprot=canon['primaryAccession'],source_canonical_taxon=str(tax(canon)),source_canonical_gene_id=native_gene_id(canon) or out['source_canonical_gene_id'],source_gene_symbols=';'.join(genes(canon)) or out['source_gene_symbols'],canonical_resolution_evidence=method)
 elif ambiguous:
  out.update(canonical_resolution_status='AMBIGUOUS_SOURCE_GROUP',canonical_resolution_evidence='Multiple native canonical entries with distinct primary genes remain; no first accession or fragment selected silently')
 if not out['canonical_resolution_evidence']:out['canonical_resolution_evidence']='No unique current native-species primary protein/gene established; cross-species source accession is not a native canonical identifier'
 if out['evidence_tier'] in [T1,T2]:out['protein_accession_bridge_status']='ALL_TARGET_PROTEINS_BRIDGED' if all(v.get('dog_uniprot') for v in json.loads(out['ortholog_targets_json'])) else 'GENE_ORTHOLOGY_VERIFIED_PROTEIN_ACCESSION_PARTIAL_OR_UNAVAILABLE'
 if out['canonical_resolution_status']!=RES and out['evidence_tier'] not in [IG,T3]:out['evidence_tier']=UN;out['orthology_evidence']+='; source canonical identity itself remains unresolved'
 return finish(out,paths,cache)

def finish(out,paths,cache):
 if isinstance(out.get('ncbi_empty_contract_evidence'),list):out['ncbi_empty_contract_evidence_json']=js(out.pop('ncbi_empty_contract_evidence'))
 out['ig_classification_evidence']=out.get('contamination_evidence','') if out.get('evidence_tier')==IG else ''
 out['evidence_paths']=js(sorted({x for x in paths if x}));out['mapping_status']=out['evidence_tier'];out['verification_status']=out['evidence_tier']
 temp=cache.with_suffix('.tmp');temp.write_text(js(out));temp.replace(cache);return out

def coverage(d):
 rows=[]
 for co,g in d.groupby('cohort_id'):
  ni=g.legacy_non_ig.astype(str).str.lower().eq('true');dd=g[ni];adjusted=dd[~dd.evidence_tier.eq(IG)]
  r={'cohort_id':co,'protein_count':len(g),'non_ig_total':len(dd),'adjusted_non_ig_total':len(adjusted),'current_non_ig_total':len(adjusted),'source_resolved_count':int(dd.canonical_resolution_status.eq(RES).sum()),'id_bridge_unresolved_count':int(dd.evidence_tier.eq(UN).sum()),'ig_count':int(g.evidence_tier.eq(IG).sum())}
  for name,tier in [('tier1_count',T1),('tier2_count',T2),('tier3_count',T3),('absence_or_unannotated_count',ABS)]:r[name]=int(dd.evidence_tier.eq(tier).sum())
  r['true_ortholog_count']=r['tier1_count']+r['tier2_count'];r['source_resolution_percent']=round(100*r['source_resolved_count']/len(dd),6) if len(dd) else 0;r['adjusted_source_resolution_percent']=round(100*r['source_resolved_count']/len(adjusted),6) if len(adjusted) else 0;r['true_ortholog_percent']=round(100*r['true_ortholog_count']/len(dd),6) if len(dd) else 0;r['id_bridge_unresolved_percent']=round(100*r['id_bridge_unresolved_count']/len(dd),6) if len(dd) else 0;rows.append(r)
 return pd.DataFrame(rows)

def main():
 global HCOP_DF,HCOP_PATH
 HCOP_DF,HCOP_PATH=load_hcop()
 # The species-specific HCOP dog columns are independently constrained by NCBI tax_id9615 before Tier2 use.
 (RAW/'hcop_species_assembly_provenance.json').write_text(js({'url':'https://www.genenames.org/help/hcop/','hcop_file':HCOP,'species':'Canis lupus familiaris','required_taxon':9615,'assembly_policy':'Mixed ROS_Cfam_1.0 / CanFam3.1 assertions; each accepted HCOP target gene independently verified as NCBI taxid9615; all NCBI assembly annotations retained','file_receipt':HCOP_PATH}))
 old=pd.read_csv(OLD/'unified_ortholog_map.tsv',sep='\t',dtype=str).fillna('')
 for r in old[old.mapping_status=='COMPARA_VERIFIED_ORTHOLOG'].to_dict('records'):
  VERIFIED_DOG.setdefault(r.get('dog_uniprot',''),set()).add(r.get('human_uniprot',''))
  VERIFIED_TARGET.setdefault(r.get('dog_ensembl',''),set()).add(r.get('dog_uniprot',''))
 groups=[(key,g.to_dict('records')) for key,g in old[old.cohort_id!=''].groupby(KEYS,dropna=False)]
 print('Gate0.6 source units',len(groups),'baseline nonIg593/ortholog449; six workers; old files read-only',flush=True)
 with cf.ThreadPoolExecutor(max_workers=6) as pool:
  output=[]
  for i,row in enumerate(pool.map(lambda x:run_unit(*x),groups),1):
   output.append(row)
   if i%25==0:print('Source units materialized',i,'/',len(groups),flush=True)
 d=pd.DataFrame(output);d.to_csv(OLD/'unified_ortholog_map_v2.tsv',sep='\t',index=False);coverage(d).to_csv(OLD/'coverage_v2.tsv',sep='\t',index=False)
 anchors=pd.read_csv(OLD/'anchor_families_audit.tsv',sep='\t',dtype=str).fillna('');aa=[]
 for r in anchors.to_dict('records'):
  source=ENTRIES.get(r.get('human_uniprot',''),{});dog=ENTRIES.get(r.get('dog_uniprot',''),{});g=r['anchor']
  key=('',('O18873' if g=='Can f 1' else r.get('human_uniprot','')),g,g,'Canis lupus familiaris' if g=='Can f 1' else 'Homo sapiens')
  row=run_unit(key,[r],True);row['anchor']=g;row['global_identity_percent']=r.get('global_identity_percent','');aa.append(row)
 pd.DataFrame(aa).to_csv(OLD/'anchor_families_audit_v2.tsv',sep='\t',index=False)
 (OLD/'uniprot_candidates_v2.json').write_text(js({'all_current_entries':list(ENTRIES.values())}))
 from diagnose_unmapped import diagnose
 diagnose(d,old)
 print('FINAL source units',len(d),'tiers',d.evidence_tier.value_counts().to_dict(),'canonical',d.canonical_resolution_status.value_counts().to_dict(),flush=True)
if __name__=='__main__':main()
