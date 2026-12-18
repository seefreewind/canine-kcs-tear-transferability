"""Gate1.2: human subtype votes, reporting-scope sensitivity and parent-study LOSO."""
from pathlib import Path
import json,math
import pandas as pd
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'data/processed/gate1'

def js(x):return json.dumps(x,ensure_ascii=False,sort_keys=True)
def truth(x):return str(x).lower()=='true'
def vote(values):
 x=set(values)
 if 'DISCORDANT' in x or 'PARENT_DISCORDANT' in x or {'UP','DOWN'}<=x:return 'PARENT_DISCORDANT'
 if 'UP' in x:return 'UP'
 if 'DOWN' in x:return 'DOWN'
 return 'NOT_REPORTED'
def summarize(frame,universe,sub,scope):
 rows=[];cohort_votes=[];parent_votes=[]
 for (gene,co,parent),g in frame.groupby(['ortholog_key','cohort_id','parent_study_id'],sort=True):
  cohort_votes.append({'ortholog_key':gene,'cohort_id':co,'parent_study_id':parent,'vote':vote(g.direction),'source_keys_json':js(sorted(set(g.source_key)))})
 ch=pd.DataFrame(cohort_votes,columns=['ortholog_key','cohort_id','parent_study_id','vote','source_keys_json'])
 for (gene,parent),g in ch.groupby(['ortholog_key','parent_study_id'],sort=True):
  parent_votes.append({'ortholog_key':gene,'parent_study_id':parent,'vote':vote(g.vote),'cohort_ids_json':js(sorted(set(g.cohort_id)))})
 pa=pd.DataFrame(parent_votes,columns=['ortholog_key','parent_study_id','vote','cohort_ids_json'])
 for gene,symbol in universe:
  p=pa[pa.ortholog_key.eq(gene)];c=ch[ch.ortholog_key.eq(gene)];nup=int(p.vote.eq('UP').sum());ndown=int(p.vote.eq('DOWN').sum());conflict=int(p.vote.eq('PARENT_DISCORDANT').sum());nr=len(p)
  if not nr:status='NOT_REPORTED';dire='NOT_REPORTED'
  elif conflict or (nup and ndown):status='DISCORDANT';dire='DISCORDANT'
  elif nup+ndown==1:status='SINGLE_STUDY_ONLY';dire='UP' if nup else 'DOWN'
  else:status='CONSISTENT_UP' if nup else 'CONSISTENT_DOWN';dire='UP' if nup else 'DOWN'
  rows.append({'subtype_group':sub,'scope_analysis':scope,'ortholog_key':gene,'human_gene_symbol':symbol,'consensus_direction':dire,'consensus_status':status,'directional_core':status in ['CONSISTENT_UP','CONSISTENT_DOWN'],'n_up':nup,'n_down':ndown,'n_parent_conflict':conflict,'n_reported':nr,'n_parent':nr,'DCI':(nup-ndown)/(nup+ndown) if nup+ndown else None,'conflict_penalized_DCI':(nup-ndown)/nr if nr else None,'n_child_cohorts_up':int(c.vote.eq('UP').sum()),'n_child_cohorts_down':int(c.vote.eq('DOWN').sum()),'n_child_cohorts_conflict':int(c.vote.eq('PARENT_DISCORDANT').sum()),'n_child_cohorts_reported':len(c),'parent_up_ids_json':js(sorted(p.loc[p.vote.eq('UP'),'parent_study_id'])),'parent_down_ids_json':js(sorted(p.loc[p.vote.eq('DOWN'),'parent_study_id'])),'parent_conflict_ids_json':js(sorted(p.loc[p.vote.eq('PARENT_DISCORDANT'),'parent_study_id'])),'child_cohort_ids_json':js(sorted(set(c.cohort_id))),'eligible_parent_study_count':frame.parent_study_id.nunique(),'independence_unit':'DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote','DCI_definition':'(n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged'})
 return pd.DataFrame(rows),pa,ch

def jac(a,b):return len(a&b)/len(a|b) if a|b else None

def build_outputs():
 d=pd.read_csv(OUT/'gene_direction_evidence.tsv',sep='\t',dtype=str).fillna('');d=d[d.strict_pair_eligible.map(truth)&d.source_species.eq('Homo sapiens')&d.direction.isin(['UP','DOWN','DISCORDANT'])].copy()
 universe=sorted((k,';'.join(sorted(set(g.human_gene_symbol)))) for k,g in d.groupby('ortholog_key'))
 allrows=[];losorows=[];vote_rows=[];child_rows=[]
 for scope in ['all_scopes','bidirectional_only']:
  sd=d if scope=='all_scopes' else d[d.reporting_scope.eq('discovery_bidirectional')]
  for sub in ['A','B','C','ALL']:
   frame=sd if sub=='ALL' else sd[sd.subtype_group.eq(sub)]
   full,parents,children=summarize(frame,universe,sub,scope);allrows+=full.to_dict('records')
   for x in parents.to_dict('records'):vote_rows.append({'scope_analysis':scope,'subtype_group':sub,**x})
   for x in children.to_dict('records'):child_rows.append({'scope_analysis':scope,'subtype_group':sub,**x})
   full=full.set_index('ortholog_key');fullcore={k for k,r in full.iterrows() if r.directional_core};fullup={k for k in fullcore if full.loc[k,'consensus_direction']=='UP'};fulldown=fullcore-fullup
   for parent in sorted(set(frame.parent_study_id)):
    left=frame[~frame.parent_study_id.eq(parent)];res,_,_=summarize(left,universe,sub,scope);res=res.set_index('ortholog_key');core={k for k,r in res.iterrows() if r.directional_core};up={k for k in core if res.loc[k,'consensus_direction']=='UP'};down=core-up
    evaluable=[k for k,_ in universe if full.loc[k,'consensus_direction'] in ['UP','DOWN'] and res.loc[k,'consensus_direction'] in ['UP','DOWN']]
    flips=[k for k in evaluable if full.loc[k,'consensus_direction']!=res.loc[k,'consensus_direction']]
    not_reported=[k for k,_ in universe if full.loc[k,'n_reported'] and not res.loc[k,'n_reported']]
    changes=[{'ortholog_key':k,'human_gene_symbol':full.loc[k,'human_gene_symbol'],'before_status':full.loc[k,'consensus_status'],'after_status':res.loc[k,'consensus_status'],'before_direction':full.loc[k,'consensus_direction'],'after_direction':res.loc[k,'consensus_direction']} for k,_ in universe if full.loc[k,'consensus_status']!=res.loc[k,'consensus_status'] or full.loc[k,'consensus_direction']!=res.loc[k,'consensus_direction']]
    losorows.append({'scope_analysis':scope,'subtype_group':sub,'left_out_parent_study_id':parent,'full_parent_study_count':frame.parent_study_id.nunique(),'remaining_parent_study_count':left.parent_study_id.nunique(),'full_core_count':len(fullcore),'remaining_core_count':len(core),'retained_core_count':len(fullcore&core),'lost_core_count':len(fullcore-core),'gained_core_count':len(core-fullcore),'core_jaccard':jac(fullcore,core),'core_up_jaccard':jac(fullup,up),'core_down_jaccard':jac(fulldown,down),'core_retention_fraction':len(fullcore&core)/len(fullcore) if fullcore else None,'n_direction_evaluable':len(evaluable),'direction_flip_count':len(flips) if evaluable else None,'direction_flip_fraction':len(flips)/len(evaluable) if evaluable else None,'n_not_reported_after_loso':len(not_reported),'direction_flip_genes_json':js(flips),'not_reported_after_loso_genes_json':js(not_reported),'status_changes_json':js(changes),'stability_caveat':'Fewer than two remaining independent parent studies; directional core cannot be established' if left.parent_study_id.nunique()<2 else 'LOSO of reported direction evidence only; missing/uncurated protein is not unchanged','empty_set_rule':'Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately'})
 tables={'human_subtype_consensus.tsv':pd.DataFrame(allrows),'human_parent_study_votes.tsv':pd.DataFrame(vote_rows),'human_child_cohort_votes.tsv':pd.DataFrame(child_rows),'human_loso_stability.tsv':pd.DataFrame(losorows)}
 receipt={'strict_human_reported_genes':len(universe),'strict_human_source_units':d.source_key.nunique(),'parent_studies':sorted(set(d.parent_study_id)),'core_counts':{scope:{sub:int(sum(r['directional_core'] for r in allrows if r['scope_analysis']==scope and r['subtype_group']==sub)) for sub in ['A','B','C','ALL']} for scope in ['all_scopes','bidirectional_only']},'scope_sensitivity':'all_scopes includes targeted and directional-only reporting; bidirectional_only restricts actual recovered two-direction discovery evidence','core_definition':'>=2 independent parent studies same direction and no parent-internal or parent-between conflict','DCI_definition':'(n_up-n_down)/(n_up+n_down); discordant parent votes excluded from signed numerator and denominator, separately counted; denominator zero -> NA','scope_caution':'An observed table containing only UP or only DOWN cannot establish bidirectional reporting; missing report never encoded as biological zero'}
 result={name:df.to_csv(sep='\t',index=False,na_rep='NA',float_format='%.10g').encode() for name,df in tables.items()};result['human_integration_receipt.json']=(js(receipt)+'\n').encode();return result

def main():
 result=build_outputs()
 for name,content in result.items():(OUT/name).write_bytes(content)
 print((OUT/'human_integration_receipt.json').read_text())
if __name__=='__main__':main()
