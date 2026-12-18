"""Four-state reintegration with independent parent-study votes; no historical writes."""
from pathlib import Path
import json, hashlib,re
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/processed/gate1_5'
OLD=ROOT/'data/processed/gate1/gene_direction_evidence.tsv'
STATES={'SIG_UP','SIG_DOWN','MEASURED_NS','NOT_REPORTED'}
SCOPES=['bidirectional_only','all_scopes']
def read(p): return pd.read_csv(p,sep='\t',dtype=str).fillna('')
def truth(v): return str(v).lower() in {'true','1','yes'}
IG_GENE=re.compile(r'^(?:IGH[VDJ][0-9]|IGH[GA][0-9](?:P[0-9]*)?$|IGH[ME](?:P[0-9]*)?$|IGHD(?:P[0-9]*)?$|IGKC$|IGK[VJ][0-9]|IGLC[0-9]|IGL[VJ][0-9]|JCHAIN$)')
def ig_mask(frame):
 symbols=frame.get('human_gene_symbol',frame.get('ortholog_key',pd.Series('',index=frame.index)))
 result=symbols.map(lambda x:bool(IG_GENE.match(str(x))))
 if 'is_ig' in frame:result=result|frame.is_ig.map(truth)
 if 'evidence_tier' in frame:result=result|frame.evidence_tier.eq('IG_MULTILOCUS')
 if 'human_gene_symbol_candidates_json' in frame:
  def all_ig(value):
   try:
    candidates=json.loads(value)
    return bool(candidates) and all(isinstance(x,str) and IG_GENE.match(x) for x in candidates)
   except (ValueError,TypeError):return False
  result=result|frame.human_gene_symbol_candidates_json.map(all_ig)
 return result.astype(bool)
def js(v): return json.dumps(v,ensure_ascii=False,sort_keys=True)
def encode(d): return d.to_csv(sep='\t',index=False,na_rep='NA',float_format='%.12g',lineterminator='\n').encode()
def vote(states):
 s=set(states)
 if 'SIG_CONFLICT' in s or {'SIG_UP','SIG_DOWN'}<=s:return 'SIG_CONFLICT'
 if 'SIG_UP' in s:return 'SIG_UP'
 if 'SIG_DOWN' in s:return 'SIG_DOWN'
 if 'MEASURED_NS' in s:return 'MEASURED_NS'
 return 'NOT_REPORTED'

def load_evidence(new_path=None):
 old=read(OLD);old=old[old.source_species.eq('Homo sapiens')&old.human_gene_symbol_resolution_status.eq('UNIQUE_CURRENT_HUMAN_CANONICAL_SYMBOL')&old.human_gene_symbol.ne('')&~old.human_gene_symbol.str.contains(';',regex=False)&old.direction.isin(['UP','DOWN'])].copy()
 old['ortholog_key']=old.human_gene_symbol
 old=old.loc[~ig_mask(old)].copy()
 old['legacy_direction']=old.direction
 old['legacy_scope_bidirectional']=old.reporting_scope.eq('discovery_bidirectional')
 old['four_state']='NOT_REPORTED'
 old['bidirectional_eligible']=False
 old['direction_evidence_status']='LEGACY_REPORTED_DIRECTION_PAIRWISE_SIGNIFICANCE_UNVERIFIED'
 audit_path=OUT/'legacy_evidence_scope_audit.tsv'
 if audit_path.exists():
  audit=read(audit_path)
  if audit.cohort_id.duplicated().any():raise ValueError('Legacy scope audit must have unique cohort IDs')
  for _,a in audit.iterrows():
   selected=old.cohort_id.eq(a.cohort_id)
   verified=truth(a.get('pairwise_sig_verified',''))
   if verified and not a.get('source_evidence_path',''):raise ValueError('Positive legacy SIG audit requires source evidence path')
   if verified:old.loc[selected,'four_state']=old.loc[selected,'direction'].map({'UP':'SIG_UP','DOWN':'SIG_DOWN'})
   old.loc[selected,'direction_evidence_status']=a.get('direction_evidence_status','PAIRWISE_SIG_VERIFIED' if verified else 'QUALITATIVE_OR_OMNIBUS')
   old.loc[selected,'bidirectional_eligible']=truth(a.get('discovery_bidirectional_verified',''))
   old.loc[selected,'legacy_scope_audit_evidence']=a.get('source_evidence_path','')
 old['input_generation']='historical_gate1';old['source_evidence_path']=str(OLD.relative_to(ROOT))
 old['full_table_evidence']='';old['full_table_verified']=False
 path=Path(new_path) if new_path else OUT/'cohort4state_long.tsv'
 if not path.exists():return old.reset_index(drop=True),None
 new=read(path)
 if 'source_evidence_path' not in new and 'source_table_path' in new:new['source_evidence_path']=new.source_table_path
 if 'four_state' in new:
  new['four_state_raw']=new.four_state
  new['four_state']=new.four_state.replace({'QUANTIFIED_NS':'MEASURED_NS','NOT_DETECTED_OR_NOT_REPORTED':'NOT_REPORTED'})
 required={'cohort_id','parent_study_id','subtype_group','ortholog_key','four_state','reporting_scope','source_evidence_path'}
 if not required<=set(new):raise ValueError('New four-state evidence missing '+str(sorted(required-set(new))))
 if not set(new.four_state)<=STATES:raise ValueError('Unexpected four-state labels')
 # Human integration includes unique canonical human genes regardless of dog orthology.
 if 'canonical_resolution_status' in new:new=new[new.canonical_resolution_status.isin(['RESOLVED_UNIQUE_HUMAN_GENE','RESOLVED_WITHIN_SPECIES'])].copy()
 elif 'human_gene_symbol_resolution_status' in new:new=new[new.human_gene_symbol_resolution_status.eq('UNIQUE_CURRENT_HUMAN_CANONICAL_SYMBOL')].copy()
 new=new[new.ortholog_key.ne('')&new.subtype_group.isin(['A','B','C'])].copy()
 if 'human_gene_symbol' not in new:new['human_gene_symbol']=new.ortholog_key
 else:new.loc[new.human_gene_symbol.eq(''),'human_gene_symbol']=new.loc[new.human_gene_symbol.eq(''),'ortholog_key']
 if (new.human_gene_symbol.ne(new.ortholog_key)).any():raise ValueError('ortholog_key must be unique human gene symbol')
 new=new.loc[~ig_mask(new)].copy()
 if 'bidirectional_eligible' not in new:new['bidirectional_eligible']=new.reporting_scope.isin(['discovery_bidirectional','full_quantified'])
 else:new['bidirectional_eligible']=new.bidirectional_eligible.map(truth)
 ns=new.four_state.eq('MEASURED_NS')
 if ns.any():
  if not {'full_table_verified','full_table_evidence'}<=set(new):raise ValueError('MEASURED_NS requires verified full table evidence')
  if not (new.loc[ns,'full_table_verified'].map(truth)&new.loc[ns,'full_table_evidence'].ne('')).all():raise ValueError('NS cannot be inferred from absence in a selected list')
  if 'source_threshold' not in new or new.loc[ns,'source_threshold'].eq('').any():raise ValueError('NS requires original differential criterion')
  if 'source_table_path' not in new or new.loc[ns,'source_table_path'].eq('').any():raise ValueError('NS requires actual full quantitative source table')
  for source,g in new.loc[ns].groupby('source_table_path',sort=True):
   local=Path(source.split('#',1)[0]);local=local if local.is_absolute() else ROOT/local
   if not local.is_file():raise ValueError('NS source table not found: '+source)
   if 'source_table_sha256' in g:
    digests=set(g.source_table_sha256)-{''}
    if digests and digests!={hashlib.sha256(local.read_bytes()).hexdigest()}:raise ValueError('NS source table hash mismatch: '+source)
 new['input_generation']='new_gate1_5'
 if 'source_species' not in new:new['source_species']='Homo sapiens'
 else:new.loc[new.source_species.eq(''),'source_species']='Homo sapiens'
 # An explicitly superseded historical cohort is replaced in full, never quietly merged twice.
 if 'supersedes_cohort_id' in new:
  replaced=set(new.supersedes_cohort_id)-{''};old=old[~old.cohort_id.isin(replaced)]
 combined=pd.concat([old,new],ignore_index=True,sort=False).fillna('')
 registry=OUT/'new_cohort_registry.tsv'
 if registry.exists():
  reg=read(registry)
  if {'source_count_discrepancy','parent_study_id'}<=set(reg):
   flagged=set(reg.loc[reg.source_count_discrepancy.map(truth),'parent_study_id'])
   combined['source_count_discrepancy']=combined.parent_study_id.isin(flagged)
 return combined,path

def summarize(frame,universe,sub,scope,cached_votes=None):
 parents=sorted(set(frame.parent_study_id));votes=[];rows=[]
 for (gene,parent),g in (frame.groupby(['ortholog_key','parent_study_id'],sort=True) if cached_votes is None else []):
  state=vote(g.four_state)
  votes.append(dict(scope_analysis=scope,subtype_group=sub,ortholog_key=gene,parent_study_id=parent,four_state_vote=state,n_sig_up_rows=int(g.four_state.eq('SIG_UP').sum()),n_sig_down_rows=int(g.four_state.eq('SIG_DOWN').sum()),n_measured_ns_rows=int(g.four_state.eq('MEASURED_NS').sum()),n_qualitative_reported_rows=int((g.get('legacy_direction',pd.Series('',index=g.index)).isin(['UP','DOWN'])&g.four_state.eq('NOT_REPORTED')).sum()),cohort_ids_json=js(sorted(set(g.cohort_id))),source_evidence_paths_json=js(sorted(set(g.source_evidence_path))),conflict_explanation='Both significant directions observed within the same parent study; no hard selection' if state=='SIG_CONFLICT' else '',measured_ns_with_sig=state in ['SIG_UP','SIG_DOWN','SIG_CONFLICT'] and g.four_state.eq('MEASURED_NS').any()))
 pv=pd.DataFrame(votes,columns=['scope_analysis','subtype_group','ortholog_key','parent_study_id','four_state_vote','n_sig_up_rows','n_sig_down_rows','n_measured_ns_rows','n_qualitative_reported_rows','cohort_ids_json','source_evidence_paths_json','conflict_explanation','measured_ns_with_sig'])
 if cached_votes is not None:pv=cached_votes.copy()
 by_gene={}
 for item in pv.to_dict('records'):by_gene.setdefault(item['ortholog_key'],[]).append(item)
 for gene in sorted(universe):
  v=by_gene.get(gene,[]);states=[x['four_state_vote'] for x in v];u=states.count('SIG_UP');d=states.count('SIG_DOWN');c=states.count('SIG_CONFLICT');ns=states.count('MEASURED_NS');reported=u+d+c+ns
  direction='DISCORDANT' if c or (u and d) else ('UP' if u else ('DOWN' if d else ('MEASURED_NS' if ns else 'NOT_REPORTED')))
  core=not c and not(u and d) and max(u,d)>=2;robust=core and max(u,d)>=3
  status='DISCORDANT' if direction=='DISCORDANT' else ('HIGH_ROBUSTNESS_CORE' if robust else ('DIRECTIONAL_CORE' if core else ('SINGLE_STUDY_ONLY' if u+d==1 else direction)))
  rows.append(dict(scope_analysis=scope,subtype_group=sub,ortholog_key=gene,human_gene_symbol=gene,consensus_direction=direction,consensus_status=status,directional_core=core,high_robustness_core=robust,n_sig_up=u,n_sig_down=d,n_up=u,n_down=d,n_parent_conflict=c,n_measured_ns=ns,n_not_reported=len(parents)-reported,n_reported=reported,n_qualitative_reported_parent=sum(int(x['n_qualitative_reported_rows'])>0 for x in v),n_parent_eligible=len(parents),DCI=(u-d)/(u+d) if u+d else None,parent_sig_up_json=js(sorted(x['parent_study_id'] for x in v if x['four_state_vote']=='SIG_UP')),parent_sig_down_json=js(sorted(x['parent_study_id'] for x in v if x['four_state_vote']=='SIG_DOWN')),parent_measured_ns_json=js(sorted(x['parent_study_id'] for x in v if x['four_state_vote']=='MEASURED_NS')),parent_conflict_json=js(sorted(x['parent_study_id'] for x in v if x['four_state_vote']=='SIG_CONFLICT'))))
 return pd.DataFrame(rows),pv

def jac(a,b):return len(a&b)/len(a|b) if a|b else None
def excluded_descriptive(new_path=None):
 """Retain Ig and nonunique groups without promoting them to replicated genes."""
 old=read(OLD);old=old[old.source_species.eq('Homo sapiens')&old.direction.isin(['UP','DOWN'])].copy()
 old['legacy_direction']=old.direction;old['four_state']='NOT_DETECTED_OR_NOT_REPORTED';old['input_generation']='historical_gate1'
 audit=OUT/'legacy_evidence_scope_audit.tsv'
 if audit.exists():
  a=read(audit);verified=set(a.loc[a.pairwise_sig_verified.map(truth),'cohort_id'])
  choose=old.cohort_id.isin(verified);old.loc[choose,'four_state']=old.loc[choose,'direction'].map({'UP':'SIG_UP','DOWN':'SIG_DOWN'})
 eligible=old.human_gene_symbol_resolution_status.eq('UNIQUE_CURRENT_HUMAN_CANONICAL_SYMBOL')&old.human_gene_symbol.ne('')&~old.human_gene_symbol.str.contains(';',regex=False)
 old['analysis_exclusion_reason']=ig_mask(old).map({True:'IMMUNOGLOBULIN_DESCRIPTIVE_ONLY',False:'NONUNIQUE_OR_UNRESOLVED_HUMAN_CANONICAL'})
 chunks=[old.loc[ig_mask(old)|~eligible].copy()]
 path=Path(new_path) if new_path else OUT/'cohort4state_long.tsv'
 if path.exists():
  new=read(path);new['input_generation']='new_gate1_5'
  if 'human_gene_symbol' not in new:new['human_gene_symbol']=new.ortholog_key
  eligible=new.ortholog_key.ne('')
  if 'canonical_resolution_status' in new:eligible=eligible&new.canonical_resolution_status.isin(['RESOLVED_UNIQUE_HUMAN_GENE','RESOLVED_WITHIN_SPECIES'])
  new['analysis_exclusion_reason']=ig_mask(new).map({True:'IMMUNOGLOBULIN_DESCRIPTIVE_ONLY',False:'NONUNIQUE_OR_UNRESOLVED_HUMAN_CANONICAL'})
  chunks.append(new.loc[ig_mask(new)|~eligible].copy())
 panel=pd.concat(chunks,ignore_index=True,sort=False).fillna('');rows=[]
 for keys,g in panel.groupby(['parent_study_id','cohort_id','subtype_group','four_state','analysis_exclusion_reason'],sort=True):
  rows.append(dict(zip(['parent_study_id','cohort_id','subtype_group','four_state','analysis_exclusion_reason'],keys))|dict(n_source_rows=len(g),protein_names_json=js(sorted(set(g.protein_name_raw)-{''})),human_symbols_json=js(sorted(set(g.get('human_gene_symbol',[]))-{''})),interpretation='Descriptive source-state counts only; Ig and unresolved/shared groups never enter main cores, gap denominators or strict canine-gene statistics'))
 return panel,pd.DataFrame(rows)
def loso_rows(frame,universe,sub,scope,result=None,pv=None):
 if result is None or pv is None:result,pv=summarize(frame,universe,sub,scope)
 loso=[]
 for parent in sorted(set(frame.parent_study_id)):
  after,_=summarize(frame[~frame.parent_study_id.eq(parent)],universe,sub,scope,cached_votes=pv[~pv.parent_study_id.eq(parent)])
  before=result.set_index('ortholog_key');after=after.set_index('ortholog_key')
  for level in ['directional_core','high_robustness_core']:
   a=set(before.index[before[level]]);b=set(after.index[after[level]])
   au={k for k in a if before.loc[k,'consensus_direction']=='UP'};bu={k for k in b if after.loc[k,'consensus_direction']=='UP'}
   evaluable=[k for k in universe if before.loc[k,'consensus_direction'] in ['UP','DOWN'] and after.loc[k,'consensus_direction'] in ['UP','DOWN']]
   flips=[k for k in evaluable if before.loc[k,'consensus_direction']!=after.loc[k,'consensus_direction']]
   loso.append(dict(scope_analysis=scope,subtype_group=sub,left_out_parent_study_id=parent,core_level=level,full_core_count=len(a),remaining_core_count=len(b),retained_core_count=len(a&b),lost_core_count=len(a-b),gained_core_count=len(b-a),core_jaccard=jac(a,b),core_up_jaccard=jac(au,bu),core_down_jaccard=jac(a-au,b-bu),direction_evaluable_gene_count=len(evaluable),direction_flip_count=len(flips) if evaluable else None,direction_flip_fraction=len(flips)/len(evaluable) if evaluable else None,direction_flip_genes_json=js(sorted(flips)),remaining_parent_study_count=frame.loc[~frame.parent_study_id.eq(parent),'parent_study_id'].nunique(),lost_core_genes_json=js(sorted(a-b)),gained_core_genes_json=js(sorted(b-a)),empty_set_rule='Both empty => NA; no claim of stable core'))
 return loso

def replay(new_path=None):
 evidence,new_path=load_evidence(new_path);universe=set(evidence.ortholog_key)-{''};allrows=[];allvotes=[];loso=[]
 for scope in SCOPES:
  eligible=evidence if scope=='all_scopes' else evidence[evidence.bidirectional_eligible.map(truth)]
  for sub in ['A','B','C','ALL']:
   frame=eligible if sub=='ALL' else eligible[eligible.subtype_group.eq(sub)]
   result,pv=summarize(frame,universe,sub,scope);allrows.extend(result.to_dict('records'));allvotes.extend(pv.to_dict('records'))
   loso.extend(loso_rows(frame,universe,sub,scope,result,pv))
 discrepancy_parents=set(evidence.loc[evidence.get('source_count_discrepancy',pd.Series(False,index=evidence.index)).map(truth),'parent_study_id'])
 sensitivity_rows=[];sensitivity_loso=[]
 for scope in SCOPES:
  clean=evidence[~evidence.parent_study_id.isin(discrepancy_parents)]
  clean=clean if scope=='all_scopes' else clean[clean.bidirectional_eligible.map(truth)]
  for sub in ['A','B','C','ALL']:
   clean_frame=clean if sub=='ALL' else clean[clean.subtype_group.eq(sub)]
   res,pv=summarize(clean_frame,universe,sub,scope)
   sensitivity_loso.extend(loso_rows(clean_frame,universe,sub,scope,res,pv))
   res['excluded_parent_studies_json']=js(sorted(discrepancy_parents));sensitivity_rows.extend(res.to_dict('records'))
 evidence['analysis_state']=evidence.four_state
 evidence['four_state']=evidence.four_state.replace({'MEASURED_NS':'QUANTIFIED_NS','NOT_REPORTED':'NOT_DETECTED_OR_NOT_REPORTED'})
 legacy=evidence[evidence.input_generation.eq('historical_gate1')].copy()
 legacy['four_state']=legacy.legacy_direction.map({'UP':'SIG_UP','DOWN':'SIG_DOWN'})
 sensitive=[]
 for sub in ['A','B','C','ALL']:
  res,_=summarize(legacy if sub=='ALL' else legacy[legacy.subtype_group.eq(sub)],universe,sub,'legacy_qualitative_direction_sensitivity_NOT_PAIRWISE_SIG')
  sensitive.extend(res.to_dict('records'))
 legacy_summary=pd.DataFrame(sensitive).rename(columns={'n_sig_up':'n_legacy_up','n_sig_down':'n_legacy_down','parent_sig_up_json':'parent_legacy_up_json','parent_sig_down_json':'parent_legacy_down_json','directional_core':'legacy_directional_core','high_robustness_core':'legacy_high_robustness_core'})
 legacy_summary['evidence_status']='LEGACY_REPORTED_DIRECTION_NOT_VERIFIED_PAIRWISE_SIG'
 excluded,excluded_counts=excluded_descriptive(new_path)
 tables={'human_source_discrepancy_exclusion_loso.tsv':pd.DataFrame(sensitivity_loso),'ig_and_nonunique_canonical_panel.tsv':excluded,'ig_parent_4state_descriptive.tsv':excluded_counts,'human_source_discrepancy_exclusion_sensitivity.tsv':pd.DataFrame(sensitivity_rows),'legacy_directional_consensus_sensitivity.tsv':legacy_summary,'four_state_evidence.tsv':evidence,'human_subtype_consensus.tsv':pd.DataFrame(allrows),'human_parent_study_votes.tsv':pd.DataFrame(allvotes),'human_loso_stability.tsv':pd.DataFrame(loso)}
 audit_path=OUT/'legacy_evidence_scope_audit.tsv'
 receipt={'legacy_scope_audit_sha256':hashlib.sha256(audit_path.read_bytes()).hexdigest() if audit_path.exists() else None,'historical_input_sha256':hashlib.sha256(OLD.read_bytes()).hexdigest(),'new_input':str(new_path.relative_to(ROOT)) if new_path else None,'new_input_sha256':hashlib.sha256(new_path.read_bytes()).hexdigest() if new_path else None,'source_count_discrepancy_parents':sorted(discrepancy_parents),'source_discrepancy_sensitivity':'Remove entire flagged parent studies, never select favorable genes; primary uses original explicit thresholds with count-discrepancy flag','new_input_parent_study_count':evidence.loc[evidence.input_generation.eq('new_gate1_5'),'parent_study_id'].nunique(),'new_parent_study_count':len(set(evidence.loc[evidence.input_generation.eq('new_gate1_5'),'parent_study_id'])-set(read(OLD).parent_study_id)),'four_state_rule':'NS requires full quantitative table evidence; absence in directional lists is NOT_REPORTED. SIG_UP+SIG_DOWN within parent is conflict; NS alongside SIG retained as evidence but does not erase SIG.','core_definition':'>=2 independent parents same significant direction, no parent-internal or parent-between SIG conflict; >=3 flagged high robustness. NS votes do not count toward directional replication.','scope_rule':'bidirectional_only requires evidence audit verifying discovery design and pairwise significance; all_scopes includes verified targeted pairs. Legacy omnibus or qualitative directions retained separately and never asserted pairwise SIG. Parent study is the vote unit.'}
 outputs={name:encode(d) for name,d in tables.items()};outputs['reintegration_protocol.json']=(js(receipt)+'\n').encode();return outputs
def main():
 a=replay();assert a==replay(),'Non-deterministic reintegration';OUT.mkdir(parents=True,exist_ok=True)
 for n,b in a.items():(OUT/n).write_bytes(b)
 print('Gate1.5 reintegration complete, deterministic outputs:',len(a))
if __name__=='__main__':main()
