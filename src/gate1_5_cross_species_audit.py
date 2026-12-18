"""Gate1.5 four-state canine audit and pre-specified label-resampling tests."""
from pathlib import Path
import json,hashlib
import numpy as np
import pandas as pd
from scipy.stats import hypergeom,binomtest
import gate1_5_reintegrate as ri
from gate1_cross_species_concordance import permute_sets,effect,empirical,bh_family,power_metrics
ROOT=ri.ROOT;OUT=ri.OUT;SEED=20261216;B=10000
OBSERVED_STATUSES={'QUANTIFIED_TESTED_SIGNIFICANT','QUANTIFIED_TESTED_NS','QUANTIFIED_NO_CONTRAST_TEST'}
def observed_for_background(evidence):
 """Physical observation is independent of whether a contrast was tested."""
 status=evidence.get('observation_status',pd.Series('',index=evidence.index))
 generation=evidence.get('input_generation',pd.Series('',index=evidence.index))
 legacy_direction=evidence.get('legacy_direction',pd.Series('',index=evidence.index))
 return status.isin(OBSERVED_STATUSES)|(generation.eq('historical_gate1')&legacy_direction.isin(['UP','DOWN']))
def build_backgrounds(evidence,background_rows,exclude_discrepancy=False):
 selected=evidence
 if exclude_discrepancy:selected=selected.loc[~selected.get('source_count_discrepancy',pd.Series(False,index=selected.index)).map(ri.truth)]
 eligible=selected.strict_pair_eligible.map(ri.truth)&observed_for_background(selected)
 prior=set(background_rows.loc[background_rows.background_id.eq('observed_strict_ortholog_union'),'ortholog_key'])
 baseline=set(background_rows.loc[background_rows.background_id.eq('L1_baseline_observed_strict_ortholog_union'),'ortholog_key'])
 return {'U_union':(prior|set(selected.loc[eligible,'ortholog_key']))-{''},'U_L1_baseline':baseline-{''}}
def load_reintegrated(new_path=None):
 payload=ri.replay(new_path)
 import io
 return {name:pd.read_csv(io.BytesIO(data),sep='\t',dtype=str).fillna('') for name,data in payload.items() if name.endswith('.tsv')}
def kcs_genes(evidence):
 d=evidence[evidence.source_species.str.contains('Canis')&evidence.subtype_group.eq('Canine-KCS')&evidence.strict_pair_eligible.map(ri.truth)&evidence.ortholog_key.ne('')]
 out={}
 for gene,g in d.groupby('ortholog_key',sort=True):
  signs=set(g.direction)&{'UP','DOWN'};out[gene]=next(iter(signs)) if len(signs)==1 else 'CONFLICT'
 return out
def statistics(consensus,backgrounds,dog,B=B,seed=SEED):
 rows=[];paired=[];excluded=[]
 for scope in ri.SCOPES:
  for estimand in ['directional_core','all_reported_directional']:
   selected=consensus[consensus.scope_analysis.eq(scope)&consensus.consensus_direction.isin(['UP','DOWN'])]
   if estimand=='directional_core':selected=selected.loc[selected.directional_core.map(ri.truth).astype(bool)]
   human={sub:dict(selected[selected.subtype_group.eq(sub)][['ortholog_key','consensus_direction']].itertuples(index=False,name=None)) for sub in ['A','B','C']}
   for bg,universe in backgrounds.items():
    observed={g:s for g,s in dog.items() if g in universe and s in ['UP','DOWN']};targets={s:{g:v for g,v in h.items() if g in universe} for s,h in human.items()}
    for role,label,genes in [('canine','KCS',set(dog))]+[('human',s,set(h)) for s,h in human.items()]:excluded.append(dict(scope_analysis=scope,estimand=estimand,background=bg,role=role,group=label,original_gene_count=len(genes),retained_gene_count=len(genes&universe),excluded_gene_count=len(genes-universe),excluded_gene_keys_json=ri.js(sorted(genes-universe))))
    salt=int(hashlib.sha256(bg.encode()).hexdigest()[:8],16);null=permute_sets(observed,targets,universe,np.random.SeedSequence([seed,salt]),B)
    for sub,target in targets.items():
     n,same,rate=effect(observed,target);N=len(universe)
     rows.append(dict(scope_analysis=scope,estimand=estimand,background=bg,target_group=sub,canine_group='Canine-KCS',universe_gene_count=N,canine_gene_count=len(observed),target_gene_count=len(target),overlap_n=n,concordant_n=same,opposite_n=n-same,sign_concordance=rate,p_overlap_empirical=empirical(n,null[sub]['overlap']) if N else np.nan,p_overlap_hypergeom=float(hypergeom.sf(n-1,N,len(target),len(observed))) if N else np.nan,p_sign_empirical=empirical(rate,null[sub]['sign']) if n else np.nan,p_sign_binomial=float(binomtest(same,n,.5).pvalue) if n else np.nan,permutation_B=B,seed=seed,null_valid_sign_replicates=int(np.isfinite(null[sub]['sign']).sum()),nominal_min_n_all_concordant=6,shared_gene_keys_json=ri.js(sorted(set(observed)&set(target))),status='TESTABLE' if n else 'OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP',**power_metrics(n)))
    a,_,ar=effect(observed,targets['A']);b,_,br=effect(observed,targets['B'])
    paired.append(dict(scope_analysis=scope,estimand=estimand,background=bg,contrast='A_minus_B',A_overlap_n=a,B_overlap_n=b,overlap_count_delta=a-b,sign_rate_delta=ar-br if a and b else np.nan,p_overlap_delta_empirical=empirical(a-b,null['A']['overlap']-null['B']['overlap']) if universe else np.nan,p_sign_delta_empirical=empirical(ar-br,null['A']['sign']-null['B']['sign']) if a and b else np.nan,null_valid_paired_sign_replicates=int(np.isfinite(null['A']['sign']-null['B']['sign']).sum()),permutation_B=B,seed=seed))
 frames={'concordance_permutation_tests.tsv':pd.DataFrame(rows),'ADDE_EDE_paired_null_difference.tsv':pd.DataFrame(paired)};m=bh_family(frames)
 for d in frames.values():d['fdr_family_size']=m
 frames['background_exclusions.tsv']=pd.DataFrame(excluded);return frames

def igg_family_summary(excluded,evidence,scope,sub,exclude_discrepancy=False):
 """Family-only evidence; member SIG takes precedence over NS, never over opposite SIG."""
 mask=excluded.human_gene_symbol.str.match(r'^IGHG',na=False)|excluded.protein_name_raw.str.contains(r'immunoglobulin (?:heavy constant )?(?:gamma|G(?:\s|-))|Ig gamma',case=False,regex=True)
 selected=excluded.loc[mask&excluded.subtype_group.eq(sub)].copy()
 roster=evidence[evidence.subtype_group.eq(sub)].copy()
 if scope=='bidirectional_only':
  audit=ri.read(OUT/'legacy_evidence_scope_audit.tsv');legacy_ok=set(audit.loc[audit.discovery_bidirectional_verified.map(ri.truth),'cohort_id'])
  eligible=(selected.input_generation.eq('historical_gate1')&selected.cohort_id.isin(legacy_ok))|(selected.input_generation.eq('new_gate1_5')&selected.reporting_scope.isin(['discovery_bidirectional','full_quantified']))
  selected=selected.loc[eligible];roster=roster.loc[roster.bidirectional_eligible.map(ri.truth)]
 if exclude_discrepancy:
  flagged=set(evidence.loc[evidence.source_count_discrepancy.map(ri.truth),'parent_study_id'])
  selected=selected.loc[~selected.parent_study_id.isin(flagged)];roster=roster.loc[~roster.parent_study_id.isin(flagged)]
 parents=set(roster.parent_study_id)|set(selected.parent_study_id);parent_details=[]
 for parent in sorted(parents):
  g=selected[selected.parent_study_id.eq(parent)];states=g.four_state.replace({'QUANTIFIED_NS':'MEASURED_NS','NOT_DETECTED_OR_NOT_REPORTED':'NOT_REPORTED'}).tolist();v=ri.vote(states)
  parent_details.append(dict(parent_study_id=parent,vote=v,member_state_counts={s:states.count(s) for s in sorted(set(states))},member_symbols=sorted(set(g.human_gene_symbol)-{''}),cohort_ids=sorted(set(g.cohort_id))))
 votes=[x['vote'] for x in parent_details];u=votes.count('SIG_UP');d=votes.count('SIG_DOWN');ns=votes.count('MEASURED_NS');conf=votes.count('SIG_CONFLICT')
 direction='DISCORDANT' if conf or (u and d) else ('UP' if u else ('DOWN' if d else ('MEASURED_NS' if ns else 'NOT_REPORTED')))
 details=[]
 for r in selected.to_dict('records'):details.append({k:r.get(k,'') for k in ['parent_study_id','cohort_id','human_gene_symbol','protein_id_raw','protein_name_raw','four_state','source_table_path','source_table_ref','source_table_sha256','source_evidence_path','source_table_refs_json','source_curated_path','full_table_verified','full_table_evidence','source_threshold']})
 return dict(scope_analysis=scope,subtype_group=sub,human_gene_symbol='',consensus_direction=direction,consensus_status='FAMILY_LEVEL_DESCRIPTIVE_'+direction,directional_core=False,high_robustness_core=False,n_sig_up=u,n_sig_down=d,n_up=u,n_down=d,n_measured_ns=ns,n_parent_conflict=conf,n_not_reported=len(parents)-u-d-ns-conf,n_reported=u+d+ns+conf,n_parent_eligible=len(parents),n_qualitative_reported_parent=0,DCI=(u-d)/(u+d) if u+d else None,parent_sig_up_json=ri.js([x['parent_study_id'] for x in parent_details if x['vote']=='SIG_UP']),parent_sig_down_json=ri.js([x['parent_study_id'] for x in parent_details if x['vote']=='SIG_DOWN']),parent_measured_ns_json=ri.js([x['parent_study_id'] for x in parent_details if x['vote']=='MEASURED_NS']),parent_conflict_json=ri.js([x['parent_study_id'] for x in parent_details if x['vote']=='SIG_CONFLICT']),family_parent_votes_json=ri.js(parent_details),family_member_four_state_counts_json=ri.js({s:int(selected.four_state.eq(s).sum()) for s in sorted(set(selected.four_state))}),family_parent_with_quantified_ns_member_count=sum(x['member_state_counts'].get('MEASURED_NS',0)>0 for x in parent_details),family_parent_with_mixed_sig_ns_count=sum(x['vote'] in ['SIG_UP','SIG_DOWN','SIG_CONFLICT'] and x['member_state_counts'].get('MEASURED_NS',0)>0 for x in parent_details),family_member_source_evidence_json=ri.js(details),family_level_only=True,family_interpretation='IgG/IGHG family descriptive evidence, not a single canonical gene or cross-species ortholog pair. Within parent any UP+DOWN member gives SIG_CONFLICT; SIG has precedence over NS while all member states remain in provenance.',canonical_human_eligible=False,human_gene_qualification='FAMILY_LEVEL_DESCRIPTIVE_NO_SINGLE_CANONICAL_GENE')

def matrix(consensus,old,dog,excluded=None,evidence=None,exclude_discrepancy=False):
 anchors=ri.read(ROOT/'data/processed/anchor_families_audit_v2.tsv');panels=[]
 for gene,direction in sorted(dog.items()):panels.append(dict(panel_kind='CANINE_KCS_GENE',panel_label=gene,ortholog_key=gene,canine_direction=direction,evidence_tier='STRICT_ELIGIBLE_KCS',alias_labels=''))
 canine_source=old[old.source_species.str.contains('Canis')&old.subtype_group.eq('Canine-KCS')]
 for a in anchors.itertuples():
  dogids=set(a.dog_canonical_uniprot.split(';'))-{''}
  reported=canine_source[canine_source.source_canonical_uniprot.map(lambda v:bool((set(v.split(';'))-{''})&dogids))|canine_source.source_gene_symbols.eq(a.gene_symbol_raw)]
  if a.anchor=='IGHG':reported=canine_source[canine_source.evidence_tier.eq('IG_MULTILOCUS')&canine_source.protein_name_raw.str.contains('immunoglobulin gamma|Ig gamma',case=False,regex=True)]
  signs=set(reported.direction)&{'UP','DOWN'};anchor_canine=next(iter(signs)) if len(signs)==1 else ('CONFLICT' if len(signs)>1 else 'NOT_DETECTED_OR_NOT_REPORTED')
  ids=set(a.human_canonical_uniprot.split(';'))-{''};linked=old[old.human_canonical_uniprot.map(lambda v:bool((set(v.split(';'))-{''})&ids))]
  keys=(set(linked.ortholog_key)|set(linked.loc[linked.human_gene_symbol_resolution_status.eq('UNIQUE_CURRENT_HUMAN_CANONICAL_SYMBOL'),'human_gene_symbol']))-{''}
  keys={k for k in keys if ';' not in k};keys.add(a.gene_symbol_raw)
  # A family panel may point to a human family member, never treated as strict pair.
  candidates=[x for x in sorted(keys) if x in set(consensus.ortholog_key)]
  if not candidates:candidates=[a.gene_symbol_raw]
  labels=['IgG'] if a.anchor=='IGHG' else []
  try:labels+=sorted({r.get('dog_symbol','') for r in json.loads(a.ortholog_targets_json)}-{''})
  except (ValueError,TypeError):pass
  for key in candidates:panels.append(dict(panel_kind='ANCHOR',panel_label=a.anchor,ortholog_key=key,canine_direction=anchor_canine,canine_reported_source_keys_json=ri.js(sorted(set(reported.source_key))),canine_direction_evidence_status='LITERATURE_FAMILY_LABEL_ONLY' if a.anchor=='IGHG' else 'CANONICAL_ID_OR_SOURCE_GENE_MATCH',evidence_tier=a.evidence_tier,alias_labels=ri.js(labels)))
 result=[]
 for p in panels:
  for scope in ri.SCOPES:
   for sub in ['A','B','C']:
    match=consensus[consensus.scope_analysis.eq(scope)&consensus.subtype_group.eq(sub)&consensus.ortholog_key.eq(p['ortholog_key'])]
    row=match.iloc[0].to_dict() if len(match) else dict(scope_analysis=scope,subtype_group=sub,consensus_direction='NOT_REPORTED',consensus_status='NOT_REPORTED',n_sig_up=0,n_sig_down=0,n_measured_ns=0,n_parent_conflict=0,n_reported=0,n_not_reported=int(consensus.loc[consensus.scope_analysis.eq(scope)&consensus.subtype_group.eq(sub),'n_parent_eligible'].astype(int).max()) if len(consensus) else 0,directional_core=False,high_robustness_core=False)
    row['canonical_human_eligible']=bool(len(match));row['human_gene_qualification']='UNIQUE_CANONICAL_HUMAN_SYMBOL' if len(match) else 'UNRESOLVED_OR_MULTILOCUS_OR_UNOBSERVED_PANEL_IDENTITY'
    if p['panel_kind']=='ANCHOR' and p['panel_label']=='IGHG' and excluded is not None:row=igg_family_summary(excluded,evidence,scope,sub,exclude_discrepancy)
    h=row['consensus_direction'];d=p['canine_direction'];same=d==h and d in ['UP','DOWN']
    status=('CONCORDANT_'+d if same else 'OPPOSITE_DIRECTION') if d in ['UP','DOWN'] and h in ['UP','DOWN'] else ('HUMAN_SIG_CONFLICT' if h=='DISCORDANT' else ('HUMAN_QUANTIFIED_NS' if h=='MEASURED_NS' else 'NOT_DETECTED_OR_NOT_REPORTED'))
    if p['panel_kind']=='ANCHOR' and p['evidence_tier'] not in ['TIER1_ENSEMBL_COMPARA','TIER2_NCBI_OR_HCOP_ORTHOLOG']:status='NON_ORTHOLOG_PANEL'
    row.update(p)
    for source,target in [('n_sig_up','n_SIG_UP'),('n_sig_down','n_SIG_DOWN'),('n_measured_ns','n_QUANTIFIED_NS'),('n_not_reported','n_NOT_DETECTED_OR_NOT_REPORTED'),('n_parent_conflict','n_PARENT_SIG_CONFLICT')]:row[target]=int(row.get(source,0))
    row['parent_state_denominator']=sum(row[k] for k in ['n_SIG_UP','n_SIG_DOWN','n_QUANTIFIED_NS','n_NOT_DETECTED_OR_NOT_REPORTED','n_PARENT_SIG_CONFLICT'])
    row['pair_status']=status;row['human_four_state']=h if h=='DISCORDANT' else {'UP':'SIG_UP','DOWN':'SIG_DOWN','MEASURED_NS':'QUANTIFIED_NS'}.get(h,'NOT_DETECTED_OR_NOT_REPORTED');row['actual_human_measured_or_sig_parent_count']=int(row.get('n_sig_up',0))+int(row.get('n_sig_down',0))+int(row.get('n_measured_ns',0))+int(row.get('n_parent_conflict',0));result.append(row)
 return pd.DataFrame(result)

def gaps(consensus,old,new,dog):
 rows=[];allmaps=pd.concat([old,new],ignore_index=True,sort=False).fillna('')
 for r in consensus.itertuples():
  for level in ['directional_core','high_robustness_core']:
   if not ri.truth(getattr(r,level)):continue
   g=allmaps[allmaps.ortholog_key.eq(r.ortholog_key)];tiers=set(g.get('evidence_tier',[]));relations=set(g.get('relation_type',[]));hasstrict='strict_pair_eligible' in g and g.strict_pair_eligible.map(ri.truth).any()
   structural_status='VERIFIED_ONE2ONE' if 'ortholog_one2one' in relations else ('ANNOTATION_ABSENCE' if 'TRUE_ABSENCE_OR_UNANNOTATED_IN_DOG' in tiers else ('VERIFIED_NON_ONE2ONE_OR_FAMILY' if 'TIER3_PARALOG_OR_FAMILY_ONLY' in tiers or relations&{'ortholog_one2many','ortholog_many2many','ortholog_many2one'} else 'UNKNOWN'))
   empirical_gap=r.ortholog_key not in dog;structural_gap=structural_status in ['VERIFIED_NON_ONE2ONE_OR_FAMILY','ANNOTATION_ABSENCE']
   if r.ortholog_key in dog:kind='CANINE_KCS_REPORTED_DIRECTION';reason='An actual literature-reported canine KCS direction exists'
   elif 'ortholog_one2one' in relations:kind='EMPIRICAL_KCS_REPORTING_GAP';reason='A verified one-to-one ortholog exists; not present in the seven reported KCS genes, assay non-detection not established'
   elif tiers&{'TIER3_PARALOG_OR_FAMILY_ONLY','TRUE_ABSENCE_OR_UNANNOTATED_IN_DOG'}:kind='STRUCTURAL_FAMILY_OR_REFERENCE_GAP';reason='Official family-only or absence/unannotated evidence recorded; not proof of biological absence'
   elif any(x in {'ortholog_one2many','ortholog_many2many','ortholog_many2one'} for x in relations):kind='STRUCTURAL_NON_ONE_TO_ONE';reason='Explicit official non-one-to-one relationship'
   elif hasstrict:kind='EMPIRICAL_KCS_REPORTING_GAP';reason='Strict gene-level orthology exists; no KCS reported measurement; lack of one-to-one provenance separately retained'
   else:kind='UNKNOWN_ORTHOLOGY_NOT_CLOSED';reason='Unqueried/unresolved or insufficient official relationship evidence; cannot classify as structural absence'
   rows.append(dict(scope_analysis=r.scope_analysis,subtype_group=r.subtype_group,core_level=level,ortholog_key=r.ortholog_key,human_direction=r.consensus_direction,n_sig_up=r.n_sig_up,n_sig_down=r.n_sig_down,canonical_human_eligible=True,empirical_reporting_gap=empirical_gap,structural_gap=structural_gap,structural_status=structural_status,gap_quadrant=('EMPIRICAL_AND_STRUCTURAL' if empirical_gap and structural_gap else ('EMPIRICAL_ONLY_OR_STRUCTURAL_UNKNOWN' if empirical_gap else ('STRUCTURAL_ONLY' if structural_gap else 'NEITHER_OBSERVED_GAP'))),verified_one_to_one=('ortholog_one2one' in relations),gap_class=kind,gap_reason=reason,evidence_tiers_json=ri.js(sorted(tiers-{''})),relation_types_json=ri.js(sorted(relations-{''})),canine_direction=dog.get(r.ortholog_key,'NOT_DETECTED_OR_NOT_REPORTED')))
 result=pd.DataFrame(rows,columns=['scope_analysis','subtype_group','core_level','ortholog_key','human_direction','n_sig_up','n_sig_down','canonical_human_eligible','empirical_reporting_gap','structural_gap','structural_status','gap_quadrant','verified_one_to_one','gap_class','gap_reason','evidence_tiers_json','relation_types_json','canine_direction'])
 for name in ['core_gene_denominator','canine_kcs_reported_count','empirical_reporting_gap_count','structural_reference_gap_count','unknown_structural_count']:result[name]=pd.Series(dtype='int64')
 for _,idx in result.groupby(['scope_analysis','subtype_group','core_level'],sort=True).groups.items():
  group=result.loc[idx];counts={'core_gene_denominator':len(group),'canine_kcs_reported_count':int(group.gap_class.eq('CANINE_KCS_REPORTED_DIRECTION').sum()),'empirical_reporting_gap_count':int(group.empirical_reporting_gap.map(ri.truth).sum()),'structural_reference_gap_count':int(group.structural_gap.map(ri.truth).sum()),'unknown_structural_count':int(group.structural_status.eq('UNKNOWN').sum())}
  for name,value in counts.items():result.loc[idx,name]=value
 return result

def replay(new_path=None,B=B,seed=SEED):
 inputs=load_reintegrated(new_path);consensus=inputs['human_subtype_consensus.tsv'];new=inputs['four_state_evidence.tsv'];old=ri.read(ri.OLD);dog=kcs_genes(old)
 bg=ri.read(ROOT/'data/processed/gate1/analysis_backgrounds.tsv');backgrounds=build_backgrounds(new,bg)
 variants={'primary_include_flagged_source':consensus,'exclude_count_discrepancy_parent':inputs['human_source_discrepancy_exclusion_sensitivity.tsv']}
 collected={};background_sizes_by_source_sensitivity={};background_members=[]
 for sensitivity,con in variants.items():
  variant_backgrounds=build_backgrounds(new,bg,sensitivity=='exclude_count_discrepancy_parent')
  background_sizes_by_source_sensitivity[sensitivity]={k:len(v) for k,v in variant_backgrounds.items()}
  for name,genes in variant_backgrounds.items():
   for gene in sorted(genes):background_members.append(dict(source_sensitivity=sensitivity,background_id=name,ortholog_key=gene,eligibility_rule='Observed strict ortholog inventory; explicit QUANTIFIED observation includes untested contrasts; never recode untested as NS' if name=='U_union' else 'Frozen historical observed canine L1 baseline strict ortholog inventory'))
  frames=statistics(con,variant_backgrounds,dog,B,seed);frames['canine_kcs_and_anchors_4state_matrix.tsv']=matrix(con,old,dog,inputs['ig_and_nonunique_canonical_panel.tsv'],new,sensitivity=='exclude_count_discrepancy_parent');frames['core_canine_evidence_gaps.tsv']=gaps(con,old,new,dog)
  for name,frame in frames.items():
   frame['source_sensitivity']=sensitivity;collected.setdefault(name,[]).append(frame)
 frames={name:pd.concat(dfs,ignore_index=True) for name,dfs in collected.items()}
 frames['analysis_backgrounds.tsv']=pd.DataFrame(background_members)
 gap_summary=[]
 gap_table=frames['core_canine_evidence_gaps.tsv']
 for sensitivity in variants:
  for scope in ri.SCOPES:
   for sub in ['A','B','C','ALL']:
    for level in ['directional_core','high_robustness_core']:
     part=gap_table[gap_table.source_sensitivity.eq(sensitivity)&gap_table.scope_analysis.eq(scope)&gap_table.subtype_group.eq(sub)&gap_table.core_level.eq(level)]
     N=len(part);emp_mask=part.empirical_reporting_gap.map(ri.truth).astype(bool);struct_mask=part.structural_gap.map(ri.truth).astype(bool);denom_emp=int(emp_mask.sum());struct_among_emp=int((emp_mask&struct_mask).sum());unknown_among_emp=int((emp_mask&part.structural_status.eq('UNKNOWN')).sum());matched=int(part.gap_class.eq('CANINE_KCS_REPORTED_DIRECTION').sum());emp=int(emp_mask.sum());struct=int(struct_mask.sum());unknown=int(part.structural_status.eq('UNKNOWN').sum())
     gap_summary.append(dict(source_sensitivity=sensitivity,scope_analysis=scope,subtype_group=sub,core_level=level,core_gene_denominator=N,n_empirical_gap=denom_emp,denom_empirical=denom_emp,n_structural_gap_among_empirical=struct_among_emp,n_unknown_structural_among_empirical=unknown_among_emp,structural_fraction_among_empirical=struct_among_emp/denom_emp if denom_emp else np.nan,canine_kcs_reported_count=matched,empirical_reporting_gap_count=emp,structural_reference_gap_count=struct,unknown_structural_count=unknown,verified_one_to_one_count=int(part.verified_one_to_one.map(ri.truth).sum()),reported_fraction=matched/N if N else np.nan,empty_denominator_status='NO_CORE_NA' if not N else 'EVALUABLE'))
 frames['core_canine_gap_summary.tsv']=pd.DataFrame(gap_summary)
 statframes={name:frames[name] for name in ['concordance_permutation_tests.tsv','ADDE_EDE_paired_null_difference.tsv']}
 m=bh_family(statframes)
 for frame in statframes.values():frame['fdr_family_size']=m
 result={n:ri.encode(d) for n,d in frames.items()};result['cross_species_null_protocol.json']=(ri.js(dict(seed=seed,B=B,background_sizes={k:len(v) for k,v in backgrounds.items()},background_sizes_by_source_sensitivity=background_sizes_by_source_sensitivity,canine_kcs_genes=dog,background_definition='U_union: prior observed strict ortholog inventory plus strict genes explicitly observed as QUANTIFIED_TESTED_SIGNIFICANT, QUANTIFIED_TESTED_NS or QUANTIFIED_NO_CONTRAST_TEST. Physical observation and contrast testing are separate axes: an untested quantified protein enters U_union while its contrast state remains NOT_DETECTED_OR_NOT_REPORTED, never imputed NS. U_L1_baseline: unchanged observed canine L1 inventory. These are selected assay inventories, not the entire tear proteome.',gene_unit='Unique canonical human gene symbol, no first-symbol selection from shared protein groups. Official non-one-to-one gene orthology is preserved with uniqueness caveat; genes are not independent biological replicates. Exact binomial p0=.5 is a reference model; permutations preserve dog sign margins.',estimands='directional_core primary; all_reported_directional sensitivity; each with bidirectional_only and all_scopes',null='Asymmetric dog gene-label sampling without replacement, fixed filtered dog size and UP/DOWN margins; fixed human sets; same null draw across A/B/C; paired count delta A-B is testable at zero counts; sign rate without overlap is NA',source_discrepancy='Primary original-threshold results retained with flag; sensitivity removes whole flagged parent and its exclusively supported newly observed strict genes from U_union; shared or historical observation support is retained; L1 unchanged',multiplicity='Single BH over every finite p in comparison and paired-delta tables, including valid zero-overlap p=1',tails='Overlap and empirical sign upper-tail; binomial sign exact two-sided p0=.5; A-B upper-tail',missingness='NOT_DETECTED_OR_NOT_REPORTED is not quantified NS and does not establish assay non-detection; no absent canine disease report implies true absence',gap_rule='Empirical missing canine KCS report and structural status are overlapping axes; 1:many remains a real ortholog with uniqueness risk, not no ortholog. Only explicit official family/non-one-to-one/absence-unannotated evidence gives structural/reference gap; lack of queried evidence remains unknown'))+'\n').encode();return result
def main():
 a=replay();assert a==replay(),'Non-deterministic permutation replay';OUT.mkdir(parents=True,exist_ok=True)
 for n,b in a.items():(OUT/n).write_bytes(b)
 (OUT/'cross_species_reproducibility.json').write_text(ri.js({'identical_replays':True,'B':B,'seed':SEED,'input_sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [ri.OLD,ROOT/'data/processed/gate1/analysis_backgrounds.tsv',OUT/'legacy_evidence_scope_audit.tsv',OUT/'cohort4state_long.tsv',OUT/'new_cohort_registry.tsv'] if p.exists()},'output_sha256':{n:hashlib.sha256(b).hexdigest() for n,b in a.items()}})+'\n')
 print('Gate1.5 audit: two complete deterministic B10000 replays identical')
if __name__=='__main__':main()
