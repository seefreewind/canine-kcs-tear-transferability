"""Compile only source-verified Gate1.5 cohorts, preserving unresolved canonical identities."""
from gate1_5_rescue_human_bidirectional import *
from gate1_5_incremental_mapping import bridge,load_entries,token_index,canonical
import argparse

def identity_audit(raw):
 load_entries();idx=token_index();flags=[]
 for r in raw[['protein_id_raw','gene_symbol_raw','protein_name_raw']].drop_duplicates().to_dict('records'):
  p,status,syms,method=canonical(r,idx)
  if not p:continue
  given=set(re.split('[; ,]+',r['gene_symbol_raw']));allowed={s for g in p.get('genes',[]) for s in [g.get('geneName',{}).get('value','')]+[x['value'] for x in g.get('synonyms',[])]}
  embedded=re.search(r'\bGN=([^ ]+)',r['protein_name_raw']);embedded_mismatch=bool(embedded and embedded.group(1) not in allowed)
  if (r['gene_symbol_raw'] and not(given&allowed)) or embedded_mismatch:flags.append({**r,'embedded_gene_name':embedded.group(1) if embedded else '','embedded_gene_mismatch':embedded_mismatch,'canonical':syms,'allowed':sorted(allowed),'accession':p['primaryAccession'],'disposition':'Exact source accession remains independently canonical; raw gene discrepancy flagged, not silently overwritten or treated as proof of molecular misidentification'})
 file=OUT/'source_id_gene_consistency_audit.json';file.write_text(js({'rule':'All unique accepted raw identities screened for raw source-gene and embedded protein-name GN versus official primary/synonym disagreement; no fuzzy protein-name equivalence','conflicts':flags}));return file

def review_inherited_absence(delta):
 hpath=ROOT/'data/raw/gate0_6/3ea46ef792530e63fc3db86e.body';h=pd.read_csv(hpath,compression='gzip',sep='\t',dtype=str).fillna('');out=[]
 for x in delta[delta.evidence_tier.eq('TRUE_ABSENCE_OR_UNANNOTATED_IN_DOG')].drop_duplicates('ortholog_key').to_dict('records'):
  proofs=[];nid=''
  for name in json.loads(x['evidence_paths']):
   if not name.endswith('.receipt.json'):continue
   z=json.loads((ROOT/name).read_text());body=ROOT/name.replace('.receipt.json','.body');u=z.get('url','')
   if 'homology/id' in u or 'api.ncbi' in u:
    b=json.loads(body.read_text());proofs.append({'receipt':name,'ok':z['ok'],'status':z['status'],'body_sha256':sha(body),'response':b})
    if '/orthologs' in u:nid=u.split('/gene/id/')[1].split('/')[0]
  hits=h[h.human_entrez_gene.eq(nid)|h.human_symbol.eq(x['ortholog_key'])]
  assert all(p['ok'] and p['status']==200 for p in proofs) and not len(hits)
  out.append({'human_symbol':x['ortholog_key'],'human_ncbi_gene_id':nid,'successful_official_responses':proofs,'hcop_matching_rows':hits.to_dict('records'),'hcop_path':rel(hpath),'hcop_sha256':sha(hpath),'interpretation':'No annotated dog ortholog in successful official Compara/NCBI/HCOP snapshots; NOT evolutionary loss or experimentally established species absence'})
 (OUT/'inherited_absence_evidence_review.json').write_text(js(out))

def compile_outputs(remap=False):
 regpaths=[OUT/'curation/registry_candidates.tsv',OUT/'other_candidates/jcm_registry.tsv',OUT/'curation/perumal_registry.tsv'];registry=[r for p in regpaths if p.exists() for r in read(p).to_dict('records')]
 sourcepaths=[OUT/'curation/source_protein_long.tsv',OUT/'other_candidates/jcm4state_source.tsv',OUT/'curation/perumal_source_long.tsv'];raw=pd.concat([read(p) for p in sourcepaths if p.exists()],ignore_index=True).fillna('')
 if remap:delta=bridge(raw)
 else:delta=read(OUT/'ortholog_map_gate1_5_delta.tsv')
 identity_audit(raw);review_inherited_absence(delta)
 triple=['protein_id_raw','gene_symbol_raw','protein_name_raw'];by={tuple(r[k] for k in triple):r for r in delta.to_dict('records')};oldregistry=read(P/'cohort_registry.tsv');oldparents=set(oldregistry.doi_or_accession)
 auditfile=OUT/'source_id_gene_consistency_audit.json';audit=json.loads(auditfile.read_text()).get('conflicts',[]) if auditfile.exists() else [];flags={tuple(x[k] for k in triple):x for x in audit}
 rr=[];long=[];counts=[]
 for r in registry:
  co=r['cohort_id'];src=raw[raw.cohort_id.eq(co)];c=src.four_state.value_counts().to_dict();up=c.get('SIG_UP',0);dn=c.get('SIG_DOWN',0)
  if not(up and dn):raise ValueError('Accepted cohort must have actual two directions: '+co)
  parent=r['parent_study_id'];existing=parent in oldparents;table=r['source_table_path'];meta=r.get('source_metadata_path') or r.get('source_fulltext_path','')
  if not meta and parent in oldparents:meta=oldregistry[oldregistry.doi_or_accession.eq(parent)].iloc[0]['source_path']
  threshold=r.get('source_threshold') or r.get('significance_threshold','');discrepancy=str(r.get('sensitivity_exclude_parent','')).lower()=='true'
  # A defined disease/healthy LCMS source contrast, never a candidate-level placeholder.
  reg={**r,'species':'Homo sapiens','full_table_evidence':r.get('full_table_evidence') or table,'cohort_status':'EXISTING_PARENT_COMPLETION' if existing else 'NEW_ELIGIBLE','analysis_eligible':True,'is_new_independent_parent':not existing,'healthy_control_verified':True,'human_tear_verified':True,'lcms_discovery_verified':True,'bidirectional_verified':True,'source_threshold':threshold,'threshold_evidence':r.get('threshold_evidence') or meta or table,'source_metadata_path':meta,'source_metadata_sha256':sha(ROOT/meta) if meta else '', 'source_count_discrepancy':discrepancy,'sensitivity_exclude_parent':discrepancy,'reporting_scope':'discovery_bidirectional','source_reporting_scope':r.get('reporting_scope',''),'n_sig_up':up,'n_sig_down':dn,'n_quantified_ns':c.get('QUANTIFIED_NS',0),'n_not_reported':c.get('NOT_DETECTED_OR_NOT_REPORTED',0),'extracted_protein_count':len(src),'shared_control_group':parent}
  if parent=='10.3390/jcm14155525':reg.update(sampling_method='Schirmer strips',platform='EASY-nLC1200 coupled ESILTQ Orbitrap XL; discovery LFQ iBAQ',normalization_basis='Log2 iBAQ;70% valid in at least one group; normal imputation width0.2/downshift1.8')
  rr.append(reg)
  for row in src.to_dict('records'):
   key=tuple(row[k] for k in triple)
   if key not in by:raise ValueError('Source identity not in materialized delta: '+str(key))
   m=by[key];state=row['four_state'];ns=state=='QUANTIFIED_NS';paths=json.loads(m['evidence_paths']);paths.append(row['source_table_path'])
   tested=str(row.get('quantified_with_contrast_test','')).lower()=='true';ft=str(row.get('full_table_verified','')).lower()=='true' or tested or ns
   out={**row,**m,'species':'Homo sapiens','disease_subtype':r.get('disease_subtype',''),'n_cases':r.get('n_cases',''),'n_controls':r.get('n_controls',''),'sampling_method':reg.get('sampling_method',''),'platform':reg.get('platform',''),'normalization_basis':reg.get('normalization_basis',''),'cohort_id':co,'parent_study_id':parent,'subtype_group':r['subtype_group'],'source_threshold':threshold,'reporting_scope':'discovery_bidirectional','source_reporting_scope':row.get('reporting_scope',''),'analysis_state':{'QUANTIFIED_NS':'MEASURED_NS','NOT_DETECTED_OR_NOT_REPORTED':'NOT_REPORTED'}.get(state,state),'full_table_verified':ft,'full_table_evidence':row.get('full_table_evidence') or row['source_table_path'] if ft else '', 'state_evidence':row.get('state_evidence') or row.get('expression_significance_evidence') or ('Actual pairwise test with original source threshold applied' if tested else 'Source author significant classification; no inferred expression P'),'observation_status':row.get('observation_status') or ('QUANTIFIED_TESTED_NS' if ns else 'QUANTIFIED_TESTED_SIGNIFICANT' if state.startswith('SIG_') else 'QUANTIFIED_NO_CONTRAST_TEST'),'source_count_discrepancy':discrepancy,'sensitivity_exclude_parent':discrepancy,'evidence_paths':js(sorted(set(paths)))}
   out['source_gene_consistency_flag']='RAW_GENE_DIFFERS_FROM_CURRENT_PRIMARY_OR_SYNONYMS' if key in flags else 'NO_EXACT_GENE_DISAGREEMENT_FLAG'
   out['source_gene_consistency_evidence']=rel(auditfile) if key in flags else ''
   if out['ortholog_key'] in {'CST1','CST4','GBP2','ST13P4','NCCRP1'}:out['strict_pair_eligible']=False;out['strict_pair_exclusion_reason']='Gate1 inherited explicit mapping waiver; human canonical evidence retained'
   long.append(out)
  counts.append({'cohort_id':co,'source_rows':len(src),'canonical_resolved_rows':sum(bool(by[tuple(x[k] for k in triple)]['ortholog_key']) for x in src.to_dict('records')),'source_states':c})
 assert set(raw.cohort_id)=={r['cohort_id'] for r in rr}
 writeframe(rr,OUT/'new_cohort_registry.tsv');writeframe(long,OUT/'cohort4state_long.tsv')
 quotas={}
 for sensitivity in ['all_accepted','exclude_source_count_discrepancy']:
  keep=[r for r in rr if r['is_new_independent_parent'] and (sensitivity=='all_accepted' or not r['source_count_discrepancy'])];quotas[sensitivity]={g:sorted({r['parent_study_id'] for r in keep if r['subtype_group']==g}) for g in ['A','B','C']}
 receipt={'source_rows':len(raw),'canonical_delta_identities':len(delta),'cohort_count':len(rr),'per_cohort':counts,'new_parent_quotas':quotas,'minimum_new_parent_targets':{'A':3,'B':2},'new_parent_target_met':all(len(quotas['all_accepted'][g])>=n for g,n in [('A',3),('B',2)]),'without_disputed_parent_target_met':all(len(quotas['exclude_source_count_discrepancy'][g])>=n for g,n in [('A',3),('B',2)]),'rules':['Existing READY DOI completion is not a new parent','All accepted cohorts contain actual source SIG_UP and SIG_DOWN','Measured source rows without contrast test remain fourth-state with explicit observation_status','Canonical unresolved/multilocus rows retained; no first-gene resolution','Non-strict canonical human genes retained for human integration','IOVS source-count contradiction retained and entire-parent sensitivity required'],'source_hashes':{rel(p):sha(p) for p in regpaths+sourcepaths+[OUT/'ortholog_map_gate1_5_delta.tsv']}}
 (OUT/'extraction_and_mapping_receipt.json').write_text(js(receipt))
 from gate1_5_candidate_closure import close
 close()
 print(js(receipt))
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--remap',action='store_true');a=ap.parse_args();compile_outputs(a.remap)
