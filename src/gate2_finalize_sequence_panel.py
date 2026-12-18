"""Complete verified gene-only protein bridges and select preset primary sequence per gene pair."""
from gate2_fetch_sequences_and_domains import *
import xml.etree.ElementTree as ET

def obj(url,params=None):
 m,b=fetch(url,params)
 try:z=json.loads(b.read_text()) if m['ok'] else None
 except ValueError:z=None
 return z,rel(b)
def gp_rows(uid,base,geneid):
 m,b=fetch('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi',{'db':'protein','id':str(uid),'rettype':'gp','retmode':'text'});rr=[]
 if not m['ok']:return rr
 try:records=list(SeqIO.parse(io.StringIO(b.read_text()),'genbank'))
 except Exception:return rr
 for p in records:
  taxa={v for f in p.features if f.type=='source' for v in f.qualifiers.get('db_xref',[])}
  if 'taxon:9615' not in taxa or not re.fullmatch('[NXY]P_[0-9]+\\.[0-9]+',p.id):continue
  seq=str(p.seq);ff=[]
  for f in p.features:
   if f.type not in ['sig_peptide','mat_peptide']:continue
   try:a=int(f.location.start)+1;e=int(f.location.end)
   except (TypeError,ValueError):continue
   ff.append({'feature_type':f.type,'start':a,'end':e,'start_modifier':'EXACT' if type(f.location.start).__name__=='ExactPosition' else 'UNCERTAIN','end_modifier':'EXACT' if type(f.location.end).__name__=='ExactPosition' else 'UNCERTAIN','source_path':rel(b),'description':js(f.qualifiers)})
  sig=[x for x in ff if x['feature_type']=='sig_peptide'];ch=[x for x in ff if x['feature_type']=='mat_peptide'];sel=bool(re.search('MANE Select|RefSeq Select',js(p.annotations),re.I));r={**base,'canonical_uniprot':'','protein_accession':p.id,'accession_version':p.id.rsplit('.',1)[1],'taxon':9615,'species':'Canis lupus familiaris','sequence_role':'REFSEQ_GENE_ORTHOLOG_LINKED_MODEL','sequence':seq,'length':len(seq),'sequence_sha256':sha(seq.encode()),'sequence_evidence_path':rel(b),'sequence_status':'OFFICIAL_SEQUENCE_RETRIEVED','gene_link_ncbi_id':geneid,'protein_completeness':'REFSEQ_PARTIAL' if 'partial' in p.description.lower() else 'REFSEQ_NOT_MARKED_PARTIAL','refseq_select_or_mane':sel,'feature_evidence_path':rel(b),'signal_intervals_json':js(sig),'chain_intervals_json':js(ch),'signal_start':sig[0]['start'] if len(sig)==1 else '', 'signal_end':sig[0]['end'] if len(sig)==1 else '', 'signal_status':'SIGNAL_ANNOTATED_EXACT' if len(sig)==1 and sig[0]['start_modifier']=='EXACT' and sig[0]['end_modifier']=='EXACT' else 'NO_SIGNAL_ANNOTATION_UNVERIFIED','chain_start':ch[0]['start'] if len(ch)==1 else '', 'chain_end':ch[0]['end'] if len(ch)==1 else '', 'mature_status':'SINGLE_CHAIN_ANNOTATED_EXACT' if len(ch)==1 and ch[0]['start_modifier']=='EXACT' and ch[0]['end_modifier']=='EXACT' else 'NO_CHAIN_ANNOTATION_FULL_LENGTH_PROXY_ONLY','interpro_ids_json':'[]','interpro_status':'REFSEQ_WITHOUT_INTERPRO_MAPPING_UNVERIFIED','domain_evidence_path':''};rr.append(r)
 return rr

def rescue(base):
 link=json.loads(base.get('ortholog_evidence_json') or '{}');dg=link.get('dog_ensembl') or (link.get('dog_ensembl_ids') or [''])[0];nid=str(link.get('dog_ncbi_gene_id') or '');symbol=link.get('dog_symbol') or base['target_label'];paths=[]
 if dg:
  z,path=obj('https://rest.ensembl.org/lookup/id/'+dg,{'content-type':'application/json'});paths.append(path)
  if isinstance(z,dict):symbol=z.get('display_name') or symbol
  z,path=obj('https://rest.ensembl.org/xrefs/id/'+dg,{'content-type':'application/json','external_db':'EntrezGene'});paths.append(path)
  for x in z if isinstance(z,list) else []:
   if x.get('dbname')=='EntrezGene':nid=x.get('primary_id') or nid
 z,path=obj('https://rest.uniprot.org/uniprotkb/search',{'query':'(organism_id:9615) AND (gene_exact:'+symbol+')','format':'json','size':500});paths.append(path);pp=[]
 for p in z.get('results',[]) if isinstance(z,dict) else []:
  if p.get('organism',{}).get('taxonId')==9615 and ((dg and dg in ensg(p)) or (nid and nid in geneids(p))):pp.append(p)
 rows=[];newfeatures=[];newdomains=[]
 for p in pp:
  acc=p['primaryAccession'];pacc,full,path,m=uniprot(acc);paths.append(path)
  if not full or full.get('organism',{}).get('taxonId')!=9615 or not full.get('sequence',{}).get('value'):continue
  seq=full['sequence']['value'];ff=features(full,path);newfeatures+=ff;_,dd,stat,dompath=domains(acc);newdomains+=dd;sig=[x for x in ff if x['feature_type']=='Signal'];ch=[x for x in ff if x['feature_type']=='Chain'];ipr=sorted({x['interpro_id'] for x in dd}|{x['id'] for x in full.get('uniProtKBCrossReferences',[]) if x.get('database')=='InterPro'});rows.append({**base,'canonical_uniprot':acc,'protein_accession':acc,'accession_version':full.get('entryAudit',{}).get('sequenceVersion',''),'entry_version':full.get('entryAudit',{}).get('entryVersion',''),'sequence_role':'GENE_LINKED_UNIPROT_MODEL','sequence':seq,'length':len(seq),'sequence_sha256':sha(seq.encode()),'sequence_evidence_path':path,'sequence_status':'OFFICIAL_SEQUENCE_RETRIEVED','protein_completeness':'FRAGMENT' if full.get('proteinDescription',{}).get('flag')=='Fragment' else 'NOT_MARKED_FRAGMENT','feature_evidence_path':path,'signal_start':sig[0]['start'] if len(sig)==1 else '', 'signal_end':sig[0]['end'] if len(sig)==1 else '', 'signal_intervals_json':js(sig),'signal_status':'SIGNAL_ANNOTATED_EXACT' if len(sig)==1 and sig[0]['start_modifier']=='EXACT' and sig[0]['end_modifier']=='EXACT' else 'NO_SIGNAL_ANNOTATION_UNVERIFIED','chain_start':ch[0]['start'] if len(ch)==1 else '', 'chain_end':ch[0]['end'] if len(ch)==1 else '', 'chain_intervals_json':js(ch),'mature_status':'SINGLE_CHAIN_ANNOTATED_EXACT' if len(ch)==1 and ch[0]['start_modifier']=='EXACT' and ch[0]['end_modifier']=='EXACT' else 'NO_CHAIN_ANNOTATION_FULL_LENGTH_PROXY_ONLY','interpro_ids_json':js(ipr),'interpro_status':stat if dd else 'INTERPRO_IDS_ONLY_COORDINATES_UNAVAILABLE','domain_evidence_path':dompath})
 # Gene-linked RefSeq models are retained even when UniProt is available.
 if nid:
  z,path=obj('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi',{'dbfrom':'gene','db':'protein','id':nid,'linkname':'gene_protein_refseq','retmode':'json'});paths.append(path);uids=[]
  for ss in z.get('linksets',[]) if isinstance(z,dict) else []:
   for db in ss.get('linksetdbs',[]):
    if db.get('linkname')=='gene_protein_refseq':uids+=db.get('links',[])
  for uid in sorted(set(map(str,uids))):rows+=gp_rows(uid,base,nid)
 return rows,newfeatures,newdomains,{'target_label':base['target_label'],'dog_ensembl':dg,'dog_ncbi_gene_id':nid,'official_sequence_rows':len(rows),'query_evidence_paths':paths,'rule':'Only actual dog gene cross-reference match or official gene-protein RefSeq link and GenPept source taxon9615; no symbol-only orthology inference'}

def declared_isoforms(rows):
 declarations={}
 for r in rows:
  if not r.get('sequence') or r.get('sequence_role') not in ['CANONICAL_UNIPROT','GENE_LINKED_UNIPROT_MODEL']:continue
  try:p=json.loads((R/r['sequence_evidence_path']).read_text())
  except (ValueError,OSError):continue
  for c in p.get('comments',[]):
   if c.get('commentType')!='ALTERNATIVE PRODUCTS':continue
   for iso in c.get('isoforms',[]):
    for a in iso.get('isoformIds',[]):declarations[a]=(p['primaryAccession'],p['organism']['taxonId'],r['sequence_evidence_path'])
 def get(a):
  m,b=fetch('https://rest.uniprot.org/uniprotkb/'+a+'.fasta');found=[]
  if m['ok']:
   for acc,seq,head in fasta_rows(b.read_text()):
    if acc==a:found.append((seq,head,rel(b)))
  return a,found
 results={};audit=[]
 with cf.ThreadPoolExecutor(max_workers=4) as pool:
  for a,rr in pool.map(get,sorted(declarations)):
   results[a]=rr;audit.append({'isoform_id':a,'canonical_parent':declarations[a][0],'returned_exact_isoform':bool(rr),'declaration_evidence':declarations[a][2]})
 out=[]
 for base in rows:
  for a,(parent,tax,path) in declarations.items():
   if parent!=base.get('canonical_uniprot') or base.get('sequence_role') not in ['CANONICAL_UNIPROT','GENE_LINKED_UNIPROT_MODEL']:continue
   for seq,head,sp in results[a]:
    ox=re.search(r'\bOX=([0-9]+)',head)
    if ox and int(ox.group(1))!=int(tax):continue
    r={**base,'protein_accession':a,'accession_version':'ISOFORM_VERSION_NOT_SUPPLIED','sequence_role':'ALTERNATE_UNIPROT_ISOFORM','sequence':seq,'length':len(seq),'sequence_sha256':sha(seq.encode()),'sequence_evidence_path':sp,'taxon_evidence_path':path,'taxon':tax,'refseq_select_or_mane':False,'signal_status':'NO_SIGNAL_ANNOTATION_UNVERIFIED','signal_start':'','signal_end':'','signal_intervals_json':'[]','chain_start':'','chain_end':'','chain_intervals_json':'[]','mature_status':'NO_CHAIN_ANNOTATION_FULL_LENGTH_PROXY_ONLY','interpro_status':'CANONICAL_DOMAINS_NOT_TRANSFERRED_TO_ALTERNATE','interpro_ids_json':'[]','domain_evidence_path':'','feature_evidence_path':sp};out.append(r)
 write(audit,'isoform_retrieval_audit.tsv');return out

def rankrow(r):
 # Canonical UniProt precedes RefSeq alternatives; similarity never enters selection.
 desc=str(r.get('protein_completeness',''));partial=desc in ['FRAGMENT','REFSEQ_PARTIAL'];select=truth(r.get('refseq_select_or_mane',''));acc=r.get('protein_accession','')
 canonical=r.get('sequence_role') in ['CANONICAL_UNIPROT','GENE_LINKED_UNIPROT_MODEL'];reviewed=False
 if canonical:
  try:reviewed=json.loads((R/r['sequence_evidence_path']).read_text()).get('entryType')=='UniProtKB reviewed (Swiss-Prot)'
  except (ValueError,OSError,KeyError):pass
 return (0 if canonical and reviewed else (1 if canonical else 2),partial if canonical else not select,False if canonical else partial,False if canonical else not acc.startswith('NP_'),-int(float(r.get('length',0) or 0)),acc)
def main():
 d=read(O/'target_panel_sequences.tsv').to_dict('records');extra=[];ff=[];dd=[];receipt=[]
 for r in d:
  if r['sequence_side']=='right' and not r['sequence'] and r.get('evidence_tier') in [T1,T2]:
   x,f,g,rr=rescue(r);extra+=x;ff+=f;dd+=g;receipt.append(rr)
 extra+=declared_isoforms(d+extra);d+=extra
 # Collapse protein-model alternatives within the same actual dog gene target.
 for r in d:
  l=json.loads(r.get('ortholog_evidence_json') or '{}');dg=l.get('dog_ensembl') or ';'.join(l.get('dog_ensembl_ids',[])) or str(l.get('dog_ncbi_gene_id',''))
  if r.get('pair_purpose')=='HUMAN_DOG_COMPARISON':r['pair_id']=r['target_label']+'__GENE_'+(dg or 'UNRESOLVED')
 frame=pd.DataFrame(d).fillna('');frame=frame.drop_duplicates(['pair_id','sequence_side','protein_accession','accession_version','sequence_sha256']);out=[]
 for (pid,side),g in frame.groupby(['pair_id','sequence_side'],sort=True):
  rows=g.to_dict('records');valid=[r for r in rows if r['sequence']];rows=valid if valid else rows;primary=sorted(valid,key=rankrow)[0] if valid else None
  for r in rows:
   r['is_primary_for_analysis']=bool(primary is not None and r is primary);r['primary_selection_rule']='Reviewed canonical UniProt > complete canonical gene-linked UniProt > longest canonical UniProt > stable accession; only without canonical UniProt: MANE_or_RefSeqSelect > complete > NP_curated > longest > stable_accession; never identity-based';r['alternative_count']=max(0,len(valid)-1);r['primary_selected_accession']=primary['protein_accession'] if primary else '';r['analysis_sequence_role']='PRIMARY' if r['is_primary_for_analysis'] else ('ALT_SENSITIVITY_ONLY' if r['sequence'] else 'MISSING_SEQUENCE');out.append(r)
 # Coordinates may follow an exactly identical sequence of the same formal gene pair.
 # This is a declared annotation proxy, never an independent RefSeq feature claim.
 keys=['signal_status','signal_start','signal_end','signal_intervals_json','chain_start','chain_end','chain_intervals_json','mature_status','feature_evidence_path','interpro_ids_json','interpro_status','interpro_api_status','domain_evidence_path']
 for r in out:
  if not r['sequence'] or r.get('sequence_role')=='CANONICAL_UNIPROT':continue
  candidates=[x for x in out if x['pair_id']==r['pair_id'] and x['sequence_side']==r['sequence_side'] and x.get('sequence_role') in ['CANONICAL_UNIPROT','GENE_LINKED_UNIPROT_MODEL'] and x['sequence_sha256']==r['sequence_sha256']]
  if not candidates:continue
  source=sorted(candidates,key=lambda x:x['protein_accession'])[0]
  for k in keys:
   if k in source:r[k]=source[k]
  r['annotation_source_relation']='EXACT_SEQUENCE_IDENTITY_SAME_GENE_UNIPROT_ANNOTATION_PROXY';r['annotation_proxy_source_accession']=source['protein_accession'];r['annotation_proxy_source_sequence_sha256']=source['sequence_sha256'];r['annotation_proxy_source_evidence_path']=source['sequence_evidence_path']
 # RefSeq Select/MANE cues from each actual GenPept record, not accession prefix guesses.
 # Selection above may be rerun after annotations are harvested below.
 for r in out:
  if not r['sequence'] or 'REFSEQ' not in str(r.get('sequence_role')):continue
  try:p=SeqIO.read(io.StringIO((R/r['sequence_evidence_path']).read_text()),'genbank');r['refseq_select_or_mane']=bool(re.search('MANE Select|RefSeq Select',js(p.annotations),re.I))
  except Exception:r['refseq_select_or_mane']=False
 for pid,side in sorted({(r['pair_id'],r['sequence_side']) for r in out}):
  rows=[r for r in out if r['pair_id']==pid and r['sequence_side']==side];valid=[r for r in rows if r['sequence']];primary=sorted(valid,key=rankrow)[0] if valid else None
  for r in rows:r.update(is_primary_for_analysis=r is primary if primary else False,primary_selected_accession=primary['protein_accession'] if primary else '',analysis_sequence_role='PRIMARY' if r is primary else ('ALT_SENSITIVITY_ONLY' if r['sequence'] else 'MISSING_SEQUENCE'))
 write(out,'target_panel_sequences.tsv')
 old=read(O/'gene_only_sequence_bridge_audit.tsv').to_dict('records') if (O/'gene_only_sequence_bridge_audit.tsv').exists() else [];merged={x['target_label']:x for x in old+receipt};write(list(merged.values()),'gene_only_sequence_bridge_audit.tsv')
 audit=read(O/'candidate_sequence_audit.tsv').to_dict('records')
 for a in audit:
  rr=[r for r in out if r['target_label']==a['target_label'] and str(r.get('taxon'))=='9615' and r['sequence']];a['retrieved_canine_sequence_count']=len({r['protein_accession'] for r in rr});a['retrieved_verified_ortholog_canine_sequence_count']=len({r['protein_accession'] for r in rr if r.get('evidence_tier') in [T1,T2]});a['dog_primary_accessions_json']=js(sorted({r['protein_accession'] for r in rr if r['sequence_side']=='right' and r['is_primary_for_analysis']}));a['retrieval_status']='OFFICIAL_CANINE_SEQUENCE_AVAILABLE' if rr else ('IG_MULTILOCUS_NOT_FORCED' if a['target_label']=='IgG' else 'REFERENCE_OR_ID_BRIDGE_UNRESOLVED_NOT_BIOLOGICAL_ABSENCE')
 write(audit,'candidate_sequence_audit.tsv')
 pairrows=[]
 for pid in sorted({r['pair_id'] for r in out}):
  rr=[r for r in out if r['pair_id']==pid];b=rr[0];x={k:b.get(k,'') for k in ['pair_id','target_label','panel_label','candidate_group','relation_type','evidence_tier','pair_purpose','ortholog_evidence_json']}
  for side in ['left','right']:
   pp=[r for r in rr if r['sequence_side']==side and r['is_primary_for_analysis']];x[side+'_primary_accession']=pp[0]['protein_accession'] if pp else '';x[side+'_primary_taxon']=pp[0]['taxon'] if pp else ''
  pairrows.append(x)
 write(pairrows,'target_pair_registry.tsv')
 manifest=read(O/'sequence_manifest.tsv').to_dict('records')
 for r in extra:
  if r['sequence']:
   f=O/'fasta'/(r['protein_accession']+'.fasta');atom(f,('>'+r['protein_accession']+' taxon='+str(r['taxon'])+'\n'+r['sequence']+'\n').encode());manifest.append({**r,'fasta_path':rel(f)})
 write(pd.DataFrame(manifest).fillna('').drop_duplicates(['protein_accession','accession_version','sequence_sha256']).to_dict('records'),'sequence_manifest.tsv')
 if ff:write(read(O/'protein_features.tsv').to_dict('records')+ff,'protein_features.tsv')
 if dd:write(read(O/'domain_annotations.tsv').to_dict('records')+dd,'domain_annotations.tsv')
 receiptpath=O/'sequence_retrieval_receipt.json';summary=json.loads(receiptpath.read_text());summary.update(pair_count=len({r['pair_id'] for r in out}),target_rows=len(out),primary_sequence_count=sum(r['is_primary_for_analysis'] for r in out),missing_target_rows=sum(not r['sequence'] for r in out),sequence_entries=len(pd.DataFrame(manifest).drop_duplicates(['protein_accession','accession_version','sequence_sha256'])),primary_selection_rule='Reviewed canonical UniProt > complete canonical gene-linked UniProt > longest canonical UniProt > stable accession; only without canonical UniProt: MANE_or_RefSeqSelect > complete > NP_curated > longest > stable_accession; never identity-based');receiptpath.write_text(js(summary))
 print('Final gene pairs',len({r['pair_id'] for r in out}),'panel rows',len(out),'primary',sum(r['is_primary_for_analysis'] for r in out),'missing',sum(not r['sequence'] for r in out),flush=True)
if __name__=='__main__':main()
