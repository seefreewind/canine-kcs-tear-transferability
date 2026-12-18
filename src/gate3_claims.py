from pathlib import Path
import json,hashlib
import pandas as pd
R=Path(__file__).resolve().parents[1]
def frame(n):return pd.read_csv(R/n,sep='\t',dtype=str,keep_default_na=False)
def claims():
 out={}
 def put(k,v,p,selector):out[k]={'display':str(v),'source':p,'selector':selector,'source_sha256':hashlib.sha256((R/p).read_bytes()).hexdigest()}
 p='data/processed/prisma_audit_ledger.csv';d=pd.read_csv(R/p,dtype=str,keep_default_na=False);put('records',f'{len(d):,}',p,'row_count')
 p='data/processed/cohort_registry.tsv';d=frame(p);put('ready',sum(d.inclusion_status.eq('INCLUDE_READY')),p,'INCLUDE_READY row count')
 p='data/processed/gate2/clinical_translation_summary.json';j=json.loads((R/p).read_text());c=j['core_changes'];put('cores_primary','/'.join(str(c[x]['primary_core_count'])for x in ['A','B','C','ALL']),p,'core_changes.A/B/C/ALL.primary_core_count');put('cores_sensitivity','/'.join(str(c[x]['no_iovs_core_count'])for x in ['A','B','C','ALL']),p,'core_changes.A/B/C/ALL.no_iovs_core_count')
 put('targets',j['track_counts']['Primary_All_Bidirectional']['targets'],p,'track_counts.Primary.targets');put('catcounts','/'.join(str(j['track_counts']['Primary_All_Bidirectional']['categories']['CAT'+str(i)])for i in range(1,6)),p,'track_counts.Primary.categories.CAT1..5')
 p='data/processed/gate1/flux_and_leakage_decoupling.json';j=json.loads((R/p).read_text())['flux_and_treatment_evidence']['Yogo2026']
 for k,path in [('flux',('total_protein_proxy','product_of_mean_ratios')),('paper_flux',('total_protein_proxy','paper_descriptive_ratio')),('threshold',('conditional_fraction_thresholds','STT_times_concentration_scale_recalculated')),('paper_threshold',('conditional_fraction_thresholds','STT_times_concentration_scale_paper_0_64'))]:put(k,format(j[path[0]][path[1]],'.4f') if k!='paper_flux' else str(j[path[0]][path[1]]),p,'.'.join(path))
 p='data/processed/gate1_5/concordance_permutation_tests.tsv';d=frame(p);a=d[(d.source_sensitivity=='primary_include_flagged_source')&(d.scope_analysis=='bidirectional_only')&(d.estimand=='all_reported_directional')&(d.canine_group=='Canine-KCS')];u=a[(a.background=='U_union')&(a.target_group=='A')].iloc[0]
 for k,col in [('overlap_n','overlap_n'),('universe','universe_gene_count'),('B','permutation_B'),('seed','seed')]:put(k,u[col],p,'bidirectional/all_reported_directional/U_union/A/'+col)
 put('overlap_q',f'{float(u.fdr_overlap_empirical):.4f}',p,'bidirectional/all_reported_directional/U_union/A/fdr_overlap_empirical');put('baseline',a[a.background=='U_L1_baseline'].iloc[0].universe_gene_count,p,'U_L1_baseline/universe_gene_count');put('sign_q',f'{pd.to_numeric(a.fdr_sign_empirical.replace("NA",None)).min():.3f}',p,'minimum bidirectional all_reported_directional canineKCS sign q')
 p='data/processed/gate1_5/core_canine_gap_summary.tsv';d=frame(p);d=d[(d.source_sensitivity=='primary_include_flagged_source')&(d.scope_analysis=='bidirectional_only')];vals=[100*int(r.n_empirical_gap)/int(r.core_gene_denominator)for r in d.itertuples()if int(r.core_gene_denominator)>0];put('gaprange',f'{min(vals):.1f}–{max(vals):.0f}%',p,'nonempty primary bidirectional core sets empirical-gap/core range')
 p='data/processed/gate2/sequence_epitope_conservation_summary.tsv';d=frame(p);d=d[d.primary_sequence_comparison.str.lower().eq('true')]
 for prefix,symbol in [('lcn','LCN1'),('alb','ALB'),('mmp','MMP9')]:
  row=d[d.target_label.eq(symbol)].iloc[0]
  for suffix,col in [('mature','mature_chain_identity_pct'),('surface','surface_region_identity_pct'),('delta','surface_vs_global_delta')]:
   put(prefix+'_'+suffix,f'{float(row[col]):.2f}',p,symbol+'/primary/'+col)
   if prefix in ['alb','mmp']and suffix!='delta':put(prefix+'_'+suffix+'_rounded',f'{float(row[col]):.1f}',p,symbol+'/primary/'+col+' rounded to one decimal')
 p='data/processed/gate1_5/flux_and_leakage_decoupling.json';j=json.loads((R/p).read_text())
 for track,variant in [('primary','primary_bidirectional_only'),('sensitivity','exclude_source_count_discrepancy_bidirectional_only')]:
  for group,comp in [('A','Plasma'),('A','Lacrimal'),('B','Lacrimal')]:
   row=next(r for r in j['group_results']if r['group_type']=='human_subtype_consensus'and r['analysis_variant']==variant and r['group_id']==group)
   test=next(t for t in row['tests']if t['target_compartment']==comp and t['estimand']=='reported_significant_UP_vs_DOWN')
   put('comp_'+track+'_'+group+'_'+comp,f"{test['q_value']:.4f}",p,variant+'/'+group+'/'+comp+'/reported_significant_UP_vs_DOWN/q_value')
 p='data/processed/gate2/sequence_epitope_conservation_summary.tsv';f=frame(p);formal=f[f.primary_sequence_comparison.str.lower().eq('true')&f.formal_ortholog_pair.str.lower().eq('true')];put('formal_pairs',len(formal),p,'primary formal pairs');put('mature_missing',sum(~formal.mature_boundary_evaluable.str.lower().eq('true')),p,'primary formal pairs without exact mature boundary')
 return out
if __name__=='__main__':(R/'manuscript/number_provenance.json').write_text(json.dumps(claims(),indent=2,ensure_ascii=False)+'\n')
