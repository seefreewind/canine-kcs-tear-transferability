"""Gate2 official sequence/feature/domain retrieval; frozen inputs are read only."""
from pathlib import Path
import hashlib,json,re,requests,concurrent.futures as cf,threading,datetime,time,io
from Bio import SeqIO
import pandas as pd
R=Path(__file__).resolve().parents[1];P=R/'data/processed';O=P/'gate2';C=R/'data/raw/gate2';O.mkdir(exist_ok=True);C.mkdir(exist_ok=True)
LOCK=threading.RLock();REQLOCK={};LAST_NCBI=0;T1='TIER1_ENSEMBL_COMPARA';T2='TIER2_NCBI_OR_HCOP_ORTHOLOG'
def js(x):return json.dumps(x,ensure_ascii=False,sort_keys=True)
def rel(p):return str(p.relative_to(R))
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):return pd.read_csv(p,sep='\t',dtype=str).fillna('')
def truth(x):return str(x).lower() in ['true','1','yes']
def atom(p,b):
 q=p.with_name(p.name+'.tmp');q.write_bytes(b);q.replace(p)
def fetch(url,params=None):
 key=sha((url+js(params)).encode())[:24]
 with LOCK:lock=REQLOCK.setdefault(key,threading.RLock())
 with lock:return _fetch_raw(url,params)
def _fetch_raw(url,params=None):
 global LAST_NCBI
 key=sha((url+js(params)).encode())[:24];receipt=C/(key+'.receipt.json');body=C/(key+'.body')
 if receipt.exists():return json.loads(receipt.read_text()),body
 m={'url':url,'params':params,'ok':False,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  if 'eutils.ncbi' in url:
   with LOCK:time.sleep(max(0,.36-(time.monotonic()-LAST_NCBI)));LAST_NCBI=time.monotonic()
  r=requests.get(url,params=params,timeout=(8,30),headers={'User-Agent':'TearProteomics-Gate2/1.0'});b=r.content;m.update(ok=r.ok,status=r.status_code,final_url=r.url,headers={k:r.headers[k] for k in ['Content-Type','ETag','Last-Modified'] if k in r.headers},bytes=len(b),sha256=sha(b));atom(body,b)
 except requests.RequestException as e:m['error']=str(e);atom(body,b'')
 atom(receipt,js(m).encode());m['receipt_path']=rel(receipt);return m,body

def ensg(p):return {y['value'].split('.')[0] for x in p.get('uniProtKBCrossReferences',[]) if x.get('database')=='Ensembl' for y in x.get('properties',[]) if y.get('key')=='GeneId'}
def geneids(p):return {x['id'] for x in p.get('uniProtKBCrossReferences',[]) if x.get('database')=='GeneID'}
def genes(p):return [g['geneName']['value'] for g in p.get('genes',[]) if g.get('geneName',{}).get('value')]
def rank(p):return (p.get('entryType')!='UniProtKB reviewed (Swiss-Prot)',p.get('proteinDescription',{}).get('flag')=='Fragment',-p.get('sequence',{}).get('length',0),p['primaryAccession'])
def entries():
 z=json.loads((P/'uniprot_candidates_v2.json').read_text());out={p['primaryAccession']:p for vv in z.values() for p in vv}
 for f in [P/'gate1/gate1_rehydrated_uniprot_entries.json',P/'gate1/gate1_rescue_uniprot_entries.json',P/'gate1_5/incremental_uniprot_entries.json']:
  if f.exists():out.update(json.loads(f.read_text()))
 return out

def candidates():
 A='LYZ LTF HSPB1 S100A12 ALB KRT1 KRT5'.split();B='LCN1 MMP9 S100A8 S100A9 ANXA1 TF C3 SERPINA1 PIP SCGB2A1 LACRT PRR4 OPRPN'.split();groups={g:{'A'} for g in A}
 for g in B:groups.setdefault(g,set()).add('B')
 provenance={}
 for filename,sensitivity in [('human_subtype_consensus.tsv','primary'),('human_source_discrepancy_exclusion_sensitivity.tsv','no_IOVS')]:
  d=read(P/'gate1_5'/filename)
  for x in d.to_dict('records'):
   if x['subtype_group'] not in ['B','C','ALL'] or not truth(x['directional_core']) or int(x['n_sig_up'])+int(x['n_sig_down'])<3:continue
   g=x['ortholog_key'];groups.setdefault(g,set()).add('C');provenance.setdefault(g,[]).append({'source':filename,'sensitivity':sensitivity,'scope':x['scope_analysis'],'subtype':x['subtype_group'],'n_same_direction_parents':int(x['n_sig_up'])+int(x['n_sig_down'])})
 groups.setdefault('DMBT1',set()).add('USER_REQUIRED_EXAMPLE')
 return [{'target_label':g,'panel_label':g,'candidate_group':';'.join(sorted(v)),'selection_provenance_json':js(provenance.get(g,[])),'alias_labels':'PROL1' if g=='OPRPN' else ('NCL' if g=='NUCLEOLIN' else '')} for g,v in sorted(groups.items())]

def mapping(cands,E):
 frames=[read(P/'gate1_5/ortholog_map_gate1_5_delta.tsv'),read(P/'anchor_families_audit_v2.tsv'),read(P/'gate1/gene_direction_evidence.tsv')];rows=[x for d in frames for x in d.to_dict('records')];priority={T1:0,T2:1,'TRUE_ABSENCE_OR_UNANNOTATED_IN_DOG':2,'TIER3_PARALOG_OR_FAMILY_ONLY':3,'UNRESOLVED_ID_BRIDGE':4};pairs=[];audit=[]
 for c in cands:
  g=c['target_label'];rr=[x for x in rows if x.get('ortholog_key')==g or x.get('anchor')==g or x.get('human_gene_symbol')==g];rr=sorted(rr,key=lambda x:priority.get(x.get('evidence_tier'),9));r=rr[0] if rr else {};hp=r.get('human_canonical_uniprot','');tier=r.get('evidence_tier','UNRESOLVED_ID_BRIDGE')
  if not hp:
   pp=[p for p in E.values() if p.get('organism',{}).get('taxonId')==9606 and g in genes(p)]
   if pp:hp=sorted(pp,key=rank)[0]['primaryAccession']
  links=json.loads(r.get('ortholog_targets_json') or '[]');links=[x for x in links if str(x.get('dog_taxon',9615))=='9615'];dp=[]
  for link in links:
   dg=link.get('dog_ensembl') or (link.get('dog_ensembl_ids') or [''])[0];nid=str(link.get('dog_ncbi_gene_id',''));acc=link.get('dog_uniprot','')
   matches=[p for p in E.values() if p.get('organism',{}).get('taxonId')==9615 and ((dg and dg in ensg(p)) or (nid and nid in geneids(p)))]
   if acc and acc in E:matches.append(E[acc])
   seen=set()
   for p in sorted(matches,key=rank):
    a=p['primaryAccession']
    if a in seen:continue
    seen.add(a);dp.append((a,link))
   if not matches:dp.append((acc or '',link))
  if not dp and r.get('dog_canonical_uniprot'):
   for a in r['dog_canonical_uniprot'].split(';'):
    if a:dp.append((a,{'relation_type':r.get('relation_type',''),'evidence_tier':tier,'source':'Frozen official mapping'}))
  unique={(a,js(l)):(a,l) for a,l in dp};dp=list(unique.values());audit.append({**c,'human_uniprot':hp,'dog_uniprot_candidates_json':js([a for a,l in dp]),'evidence_tier':tier,'mapping_evidence_paths':r.get('evidence_paths','[]'),'gene_orthology_status':'VERIFIED_GENE_ORTHOLOG' if tier in [T1,T2] else 'NO_VERIFIED_DOG_GENE_ORTHOLOG','protein_sequence_bridge_status':'CANDIDATE_ACCESSIONS_RESOLVED' if dp else 'NO_CANONICAL_DOG_PROTEIN_ACCESSION','notes':'Annotation gap is not evolutionary loss; source gap evidence remains frozen' if not dp else ''})
  for i,(a,l) in enumerate(dp or [('',{})]):pairs.append({**c,'pair_id':g+'__'+(a or 'DOG_SEQUENCE_UNRESOLVED')+'__'+sha(js(l).encode())[:8],'human_accession':hp,'dog_accession':a,'relation_type':l.get('relation_type',r.get('relation_type','UNRESOLVED')),'evidence_tier':tier,'pair_purpose':'HUMAN_DOG_COMPARISON','ortholog_evidence_json':js(l)})
 # Exact triad: the family/internal pairs must never be represented as verified orthologs.
 pairs.append({'target_label':'LCN1','panel_label':'LCN1_Canf1','candidate_group':'B','pair_id':'LCN1__Canf1','human_accession':'P31025','dog_accession':'O18873','relation_type':'SHARED_FAMILY_ONLY_NOT_ORTHOLOG_ASSERTION','evidence_tier':'TIER3_PARALOG_OR_FAMILY_ONLY','pair_purpose':'LCN1_OBP2B_CANF1_TRIAD','ortholog_evidence_json':'{}'})
 pairs.append({'target_label':'LCN1','panel_label':'OBP2B_Canf1_internal','candidate_group':'B','pair_id':'OBP2B__Canf1_INTERNAL','human_accession':'A0A8I3NBT3','dog_accession':'O18873','left_taxon':9615,'relation_type':'CANINE_INTERNAL_FAMILY_COMPARISON','evidence_tier':'TIER3_PARALOG_OR_FAMILY_ONLY','pair_purpose':'LCN1_OBP2B_CANF1_TRIAD','ortholog_evidence_json':'{}'})
 audit.append({'target_label':'IgG','panel_label':'IgG','candidate_group':'A_EXPLANATION','gene_orthology_status':'IG_MULTILOCUS_NO_FORCED_PAIR','protein_sequence_bridge_status':'NOT_APPLICABLE_MULTILOCUS','notes':'Ig heavy chains/subclasses and variable regions have multiple loci; no universal canine-human IgG protein is selected. Source IgG is retained descriptively.'})
 return pairs,audit

def uniprot(acc):
 m,b=fetch('https://rest.uniprot.org/uniprotkb/'+acc+'.json')
 if not m['ok']:return acc,None,rel(b),m
 try:p=json.loads(b.read_text())
 except ValueError:return acc,None,rel(b),m
 return acc,p,rel(b),m

def features(p,path):
 rows=[]
 for i,f in enumerate(p.get('features',[])):
  lo=f.get('location',{});s=lo.get('start',{});e=lo.get('end',{});rows.append({'canonical_uniprot':p['primaryAccession'],'feature_index':i,'feature_type':f['type'],'start':s.get('value',''),'end':e.get('value',''),'start_modifier':s.get('modifier','EXACT'),'end_modifier':e.get('modifier','EXACT'),'description':f.get('description',''),'coordinate_system':'1-based inclusive UniProt canonical sequence','evidences_json':js(f.get('evidences',[])),'source_path':path})
 return rows

def domains(acc):
 m,b=fetch('https://www.ebi.ac.uk/interpro/api/entry/interpro/protein/uniprot/'+acc+'/',{'page_size':200});rows=[]
 if m['ok']:
  try:obj=json.loads(b.read_text())
  except ValueError:obj={}
  for item in obj.get('results',[]):
   md=item.get('metadata',{})
   for pp in item.get('proteins',[]):
    for loc in pp.get('entry_protein_locations',[]):
     for f in loc.get('fragments',[]):rows.append({'canonical_uniprot':acc,'interpro_id':md.get('accession',''),'domain_name':md.get('name',''),'domain_type':md.get('type',''),'start':f.get('start',''),'end':f.get('end',''),'dc_status':f.get('dc-status',''),'source_path':rel(b),'source':'InterPro official protein endpoint'})
  status='INTERPRO_COORDINATES_AVAILABLE' if rows else 'NO_RETURNED_INTERPRO_ANNOTATIONS_NOT_PROOF_OF_NO_DOMAINS'
 else:status='INTERPRO_API_UNAVAILABLE_NOT_BIOLOGICAL_ABSENCE'
 return acc,rows,status,rel(b)

def fasta_rows(text):
 rows=[]
 for block in text.split('>')[1:]:
  ls=block.splitlines();header=ls[0];seq=''.join(ls[1:]).replace(' ','');acc=header.split('|')[1] if '|'in header else header.split()[0];rows.append((acc,seq,header))
 return rows

def main():
 E=entries();cs=candidates();pairs,audit=mapping(cs,E);write(cs,'target_candidate_selection.tsv');accessions=sorted({p[k] for p in pairs for k in ['human_accession','dog_accession'] if p.get(k)});print('Candidates',len(cs),'pairs',len(pairs),'UniProt entries',len(accessions),flush=True)
 results={};fr=[];dr=[];ds={};manifest=[];ref_todo=[];refaudit=[]
 with cf.ThreadPoolExecutor(max_workers=4) as pool:
  for acc,p,path,m in pool.map(uniprot,accessions):
   if p and p.get('organism',{}).get('taxonId') in [9606,9615] and p.get('sequence',{}).get('value'):
    results[acc]=(p,path);fr.extend(features(p,path))
   else:results[acc]=(None,path)
 with cf.ThreadPoolExecutor(max_workers=4) as pool:
  for acc,rows,status,path in pool.map(domains,[a for a,(p,q) in results.items() if p]):dr.extend(rows);ds[acc]=(rows,status,path)
 for acc,(p,path) in results.items():
  if not p:continue
  seq=p['sequence']['value'];version=str(p.get('entryAudit',{}).get('sequenceVersion','UNSPECIFIED'));base={'canonical_uniprot':p['primaryAccession'],'protein_accession':p['primaryAccession'],'accession_version':version,'taxon':p['organism']['taxonId'],'gene_names_json':js(genes(p)),'sequence_role':'CANONICAL_UNIPROT','protein_completeness':'FRAGMENT' if p.get('proteinDescription',{}).get('flag')=='Fragment' else 'NOT_MARKED_FRAGMENT','entry_version':p.get('entryAudit',{}).get('entryVersion',''),'sequence':seq,'length':len(seq),'sequence_sha256':sha(seq.encode()),'sequence_evidence_path':path,'sequence_status':'OFFICIAL_SEQUENCE_RETRIEVED'};manifest.append(base)
  isoids={i for c in p.get('comments',[]) if c.get('commentType')=='ALTERNATIVE PRODUCTS' for iso in c.get('isoforms',[]) for i in iso.get('isoformIds',[])}
  if isoids:
   m,b=fetch('https://rest.uniprot.org/uniprotkb/'+acc+'.fasta',{'includeIsoform':'true'})
   if m['ok']:
    for ia,s,h in fasta_rows(b.read_text()):
     if ia==p['primaryAccession']:continue
     manifest.append({**base,'protein_accession':ia,'accession_version':'ISOFORM_VERSION_NOT_SUPPLIED','sequence_role':'ALTERNATE_UNIPROT_ISOFORM','sequence':s,'length':len(s),'sequence_sha256':sha(s.encode()),'sequence_evidence_path':rel(b),'feature_transfer_status':'CANONICAL_FEATURE_COORDINATES_NOT_TRANSFERRED_TO_ISOFORM'})
  refs=sorted({x['id'] for x in p.get('uniProtKBCrossReferences',[]) if x.get('database')=='RefSeq' and re.fullmatch(r'[NXY]P_[0-9]+\.[0-9]+',x.get('id',''))})
  for rp in refs:ref_todo.append((rp,dict(base)))
 def refseq(task):
  rp,base=task;m,b=fetch('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi',{'db':'protein','id':rp,'rettype':'gp','retmode':'text'});rec=None
  if m['ok']:
   try:rec=SeqIO.read(io.StringIO(b.read_text()),'genbank')
   except Exception:pass
  taxa={v.split(':',1)[1] for f in rec.features if f.type=='source' for v in f.qualifiers.get('db_xref',[]) if v.startswith('taxon:')} if rec else set()
  ok=bool(rec and rec.id==rp and str(base['taxon']) in taxa);audit={'protein_accession':rp,'canonical_uniprot':base['canonical_uniprot'],'expected_taxon':base['taxon'],'actual_source_taxa_json':js(sorted(taxa)),'source_path':rel(b),'status':'OFFICIAL_VERSION_AND_TAXON_VERIFIED' if ok else 'REFSEQ_UNAVAILABLE_OR_VERSION_TAXON_NOT_VERIFIED'}
  if not ok:return None,[],audit
  seq=str(rec.seq);mm={**base,'protein_accession':rp,'accession_version':rp.rsplit('.',1)[1],'sequence_role':'REFSEQ_CROSSREFERENCED_ALTERNATE','sequence':seq,'length':len(seq),'sequence_sha256':sha(seq.encode()),'sequence_evidence_path':rel(b),'protein_completeness':'REFSEQ_PARTIAL' if 'partial' in rec.description.lower() else 'REFSEQ_NOT_MARKED_PARTIAL','feature_transfer_status':'ONLY_REFSEQ_OWN_FEATURES_ALLOWED_NO_UNIPROT_COORDINATE_TRANSFER','taxon_verification_status':'REFSEQ_SOURCE_FEATURE_VERIFIED'};ff=[]
  for i,f in enumerate(rec.features):
   if f.type not in ['sig_peptide','mat_peptide','propeptide','Region','Site']:continue
   try:a=int(f.location.start)+1;z=int(f.location.end)
   except (TypeError,ValueError):continue
   ff.append({'canonical_uniprot':base['canonical_uniprot'],'protein_accession':rp,'feature_index':i,'feature_type':f.type,'start':a,'end':z,'start_modifier':'EXACT' if type(f.location.start).__name__=='ExactPosition' else 'UNCERTAIN','end_modifier':'EXACT' if type(f.location.end).__name__=='ExactPosition' else 'UNCERTAIN','description':js(f.qualifiers),'coordinate_system':'1-based inclusive RefSeq accession.version own sequence','source_path':rel(b)})
  return mm,ff,audit
 with cf.ThreadPoolExecutor(max_workers=4) as pool:
  for mm,ff,aa in pool.map(refseq,ref_todo):
   if mm:manifest.append(mm);fr.extend(ff)
   refaudit.append(aa)
 write(refaudit,'refseq_retrieval_audit.tsv')
 targets=[]
 for pair in pairs:
  for side,k,expected in [('left','human_accession',pair.get('left_taxon',9606)),('right','dog_accession',9615)]:
   acc=pair.get(k,'');p,path=results.get(acc,(None,''));base={**pair,'sequence_side':side,'taxon':expected,'species':'Homo sapiens' if expected==9606 else 'Canis lupus familiaris','canonical_uniprot':acc,'sequence_role':'CANONICAL_UNIPROT','sequence_status':'SEQUENCE_MISSING_OR_OFFICIAL_REQUEST_FAILED','sequence':'','signal_status':'UNVERIFIED','mature_status':'UNVERIFIED','interpro_status':'UNVERIFIED'}
   if p and p['organism']['taxonId']==expected:
    mm=next(x for x in manifest if x['canonical_uniprot']==p['primaryAccession'] and x['sequence_role']=='CANONICAL_UNIPROT');ff=[x for x in fr if x['canonical_uniprot']==p['primaryAccession'] and not x.get('protein_accession')];signals=[x for x in ff if x['feature_type']=='Signal'];chains=[x for x in ff if x['feature_type']=='Chain'];dd,stat,dp=ds[acc];ipr=sorted({x['interpro_id'] for x in dd} or {x['id'] for x in p.get('uniProtKBCrossReferences',[]) if x.get('database')=='InterPro'});base.update(mm);base.update(signal_status='SIGNAL_ANNOTATED_EXACT' if len(signals)==1 and signals[0]['start_modifier']=='EXACT' and signals[0]['end_modifier']=='EXACT' else ('SIGNAL_ANNOTATED_UNCERTAIN_OR_MULTIPLE' if signals else 'NO_SIGNAL_ANNOTATION_UNVERIFIED'),signal_start=signals[0]['start'] if len(signals)==1 else '',signal_end=signals[0]['end'] if len(signals)==1 else '',signal_intervals_json=js(signals),chain_start=chains[0]['start'] if len(chains)==1 else '',chain_end=chains[0]['end'] if len(chains)==1 else '',chain_intervals_json=js(chains),mature_status='SINGLE_CHAIN_ANNOTATED_EXACT' if len(chains)==1 and chains[0]['start_modifier']=='EXACT' and chains[0]['end_modifier']=='EXACT' else ('MULTIPLE_CHAINS_NO_SINGLE_MATURE_INTERVAL' if chains else 'NO_CHAIN_ANNOTATION_FULL_LENGTH_PROXY_ONLY'),feature_evidence_path=path,interpro_ids_json=js(ipr),interpro_status=stat if dd else ('INTERPRO_IDS_ONLY_COORDINATES_UNAVAILABLE' if ipr else stat),domain_evidence_path=dp,interpro_api_status=stat)
   targets.append(base)
 # Every actual alternate remains available per pair/side; no best-identity selection.
 expanded=[]
 for base in targets:
  expanded.append(base)
  for mm in manifest:
   if mm['canonical_uniprot']!=base['canonical_uniprot'] or mm['sequence_role']=='CANONICAL_UNIPROT':continue
   row={**base,**mm,'signal_status':'NO_SIGNAL_ANNOTATION_UNVERIFIED','signal_start':'','signal_end':'','signal_intervals_json':'[]','chain_start':'','chain_end':'','chain_intervals_json':'[]','mature_status':'NO_CHAIN_ANNOTATION_FULL_LENGTH_PROXY_ONLY','interpro_ids_json':'[]','interpro_status':'CANONICAL_DOMAINS_NOT_TRANSFERRED_TO_ALTERNATE','interpro_api_status':'NOT_QUERIED_AS_THIS_EXACT_ALTERNATE_SEQUENCE','domain_evidence_path':'','feature_evidence_path':mm['sequence_evidence_path']}
   ff=[x for x in fr if x.get('protein_accession')==mm['protein_accession']];signals=[x for x in ff if x['feature_type']=='sig_peptide'];chains=[x for x in ff if x['feature_type']=='mat_peptide']
   row['signal_intervals_json']=js(signals);row['chain_intervals_json']=js(chains)
   if len(signals)==1:
    q=signals[0];row.update(signal_status='SIGNAL_ANNOTATED_EXACT' if q['start_modifier']=='EXACT' and q['end_modifier']=='EXACT' else 'SIGNAL_ANNOTATED_UNCERTAIN_OR_MULTIPLE',signal_start=q['start'],signal_end=q['end'])
   if len(chains)==1:
    q=chains[0];row.update(chain_start=q['start'],chain_end=q['end'],mature_status='SINGLE_CHAIN_ANNOTATED_EXACT' if q['start_modifier']=='EXACT' and q['end_modifier']=='EXACT' else 'CHAIN_ANNOTATED_UNCERTAIN')
   elif len(chains)>1:row['mature_status']='MULTIPLE_CHAINS_NO_SINGLE_MATURE_INTERVAL'
   expanded.append(row)
 targets=expanded
 # All actual sequences have standalone FASTA files and explicit SHA, no invented gap fill.
 fd=O/'fasta';fd.mkdir(exist_ok=True)
 for x in manifest:
  f=fd/(x['protein_accession']+'.fasta');atom(f,('>'+x['protein_accession']+' taxon='+str(x['taxon'])+' role='+x['sequence_role']+'\n'+x['sequence']+'\n').encode());x['fasta_path']=rel(f)
 for x in audit:
  valid=[t for t in targets if t['target_label']==x['target_label'] and t.get('sequence') and t['taxon']==9615];x['retrieved_canine_sequence_count']=len({t['protein_accession'] for t in valid});x['retrieved_verified_ortholog_canine_sequence_count']=len({t['protein_accession'] for t in valid if t.get('evidence_tier') in [T1,T2]});x['retrieval_status']='OFFICIAL_CANINE_SEQUENCE_AVAILABLE' if valid else 'NO_RETRIEVED_CANONICAL_DOG_SEQUENCE_NOT_ABSENCE_CLAIM'
 write(manifest,'sequence_manifest.tsv');write(targets,'target_panel_sequences.tsv');write(fr,'protein_features.tsv');write(dr,'domain_annotations.tsv');write(audit,'candidate_sequence_audit.tsv');write(pairs,'target_pair_registry.tsv')
 (O/'sequence_retrieval_receipt.json').write_text(js({'candidate_count':len(cs),'pair_count':len(pairs),'sequence_entries':len(manifest),'target_rows':len(targets),'missing_target_rows':sum(not x['sequence'] for x in targets),'rules':['Only official taxon9606/9615 sequence records','RefSeq explicit version preserved; canonical feature positions not transferred to alternates','No signal annotation is UNVERIFIED, never proof of no signal peptide','No returned InterPro annotation is not proof of no domains','IgG multilocus not forced; formal versus family/internal LCN1 triad separated'],'frozen_inputs':{rel(p):sha(p.read_bytes()) for p in [P/'gate1_5/human_subtype_consensus.tsv',P/'gate1_5/human_source_discrepancy_exclusion_sensitivity.tsv',P/'gate1_5/ortholog_map_gate1_5_delta.tsv']}}));print('Final target rows',len(targets),'missing',sum(not x['sequence'] for x in targets),'sequence records',len(manifest),flush=True)
def write(rows,name):pd.DataFrame(rows).to_csv(O/name,sep='\t',index=False)
if __name__=='__main__':main()
