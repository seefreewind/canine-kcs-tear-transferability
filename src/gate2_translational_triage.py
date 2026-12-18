"""Evidence-first Gate2 triage. Sequence risk describes compatibility, not assay validation."""
from pathlib import Path
import csv, json, math, hashlib
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/processed/gate2'
TRACKS={'Primary_All_Bidirectional':'human_subtype_consensus.tsv','Sensitivity_No_IOVS':'human_source_discrepancy_exclusion_sensitivity.tsv'}
CATEGORIES=('CAT1','CAT2','CAT3','CAT4','CAT5')

def read(path):
    with Path(path).open() as f:return list(csv.DictReader(f,delimiter='\t'))
def truth(x):return str(x).lower() in ('true','1','yes')
def number(x):
    try:
        n=float(x);return n if math.isfinite(n) else None
    except (TypeError,ValueError):return None

def classify_sequence_risk(mature_identity, surface_identity, win15_fraction, category='', offset_pp=0, mature_boundary_evaluable=True):
    """Unverified mature boundaries are NA; category policy is separate. LOW needs all three metrics."""
    m,s,w=map(number,(mature_identity,surface_identity,win15_fraction))
    if category in ('CAT4','CAT5'):return 'HIGH'
    if not mature_boundary_evaluable:return 'NA'
    if (m is not None and m<60+offset_pp) or (s is not None and s<55+offset_pp):return 'HIGH'
    if not mature_boundary_evaluable or any(v is None for v in (m,s,w)):return 'NA'
    if m>=80+offset_pp and s>=75+offset_pp and w>=.5+offset_pp/100:return 'LOW'
    return 'MODERATE'

def aggregate_target_risk(risks, category=''):
    if category in ('CAT4','CAT5'):return 'HIGH'
    risks=list(risks)
    if 'HIGH' in risks:return 'HIGH'
    if not risks or 'NA' in risks:return 'NA'
    return 'LOW' if all(x=='LOW' for x in risks) else 'MODERATE'

def classify_category(*,confirmed_annotation_gap=False,family_only=False,human_direction='NOT_REPORTED',dog_directions=(),human_significant=False,ortholog_verified=False,context_conflict=False):
    """Priority: verified gap > family limitation > conflicts > concordance > unreported dog."""
    dog=set(dog_directions)-{''}; matched=[]
    if confirmed_annotation_gap:matched.append('CAT5')
    if family_only:matched.append('CAT4')
    conflict=(bool(dog) and human_direction=='DISCORDANT') or len(dog)>1 or (human_direction in ('UP','DOWN') and dog and any(d!=human_direction for d in dog)) or (bool(dog) and context_conflict)
    if conflict and (human_significant or dog):matched.append('CAT2')
    if human_significant and human_direction in ('UP','DOWN') and dog=={human_direction} and not conflict:matched.append('CAT1')
    if human_significant and ortholog_verified and not dog:matched.append('CAT3')
    chosen=next((x for x in ('CAT5','CAT4','CAT2','CAT1','CAT3') if x in matched),'UNCLASSIFIED_EVIDENCE_GAP')
    return chosen,matched

def tsv(rows):
    import io
    s=io.StringIO();cols=list(dict.fromkeys(k for row in rows for k in row));w=csv.DictWriter(s,cols,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows);return s.getvalue().encode()
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def target_metadata(label, panel_rows, seq_rows, sampling_rows):
    """Lossless target-level ranges over designated primary formal comparisons only."""
    import re
    primary=[r for r in panel_rows if r['target_label']==label and truth(r.get('is_primary_for_analysis'))]
    comparisons=[r for r in seq_rows if r['target_label']==label and truth(r.get('primary_sequence_comparison')) and truth(r.get('formal_ortholog_pair'))]
    result={}
    metric_specs=[('full_length_identity_percent','FULL_LENGTH','identity_percent'),('mature_identity_percent','MATURE_SECRETED_PRECURSOR','mature_identity_percent'),('FULL_LENGTH_surface_candidate_identity_percent','FULL_LENGTH','surface_candidate_identity_percent'),('surface_identity_percent','MATURE_SECRETED_PRECURSOR','surface_candidate_identity_percent'),('mature_win15_frac_ge80','MATURE_SECRETED_PRECURSOR','win15_frac_ge80'),('full_length_delta_pI','FULL_LENGTH','pI_difference_dog_minus_human'),('mature_delta_pI','MATURE_SECRETED_PRECURSOR','pI_difference_dog_minus_human')]
    for prefix,track,column in metric_specs:
        rs=[r for r in comparisons if r['comparison_track']==track]
        vals=[number(r.get(column)) if track=='FULL_LENGTH' or truth(r.get('mature_boundary_evaluable')) else None for r in rs]
        good=[v for v in vals if v is not None]
        result.update({prefix+'_min':min(good) if good else 'NA',prefix+'_max':max(good) if good else 'NA',prefix+'_n_available':len(good),prefix+'_n_primary_formal':len(vals),prefix+'_missing_status':'COMPLETE' if vals and len(good)==len(vals) else ('PARTIAL' if good else 'NOT_EVALUABLE')})
    for side,taxon in [('human','9606'),('dog','9615')]:
        records={}
        for r in primary:
            if r.get('taxon')!=taxon:continue
            acc=r.get('protein_accession','');role=r.get('sequence_role','')
            source=('NCBI_REFSEQ_'+taxon) if 'REFSEQ' in role.upper() else ('UNIPROT_'+taxon if 'UNIPROT' in role.upper() else 'UNKNOWN_SOURCE')
            key=(source,acc,r.get('accession_version',''))
            records[key]=dict(source=source,accession=acc,accession_version=r.get('accession_version',''),sequence_sha256=r.get('sequence_sha256',''),sequence_evidence_path=r.get('sequence_evidence_path',''),signal_status=r.get('signal_status',''),mature_status=r.get('mature_status',''),feature_evidence_path=r.get('feature_evidence_path',''),protein_completeness=r.get('protein_completeness',''),taxon=r.get('taxon',''),gene_names_json=r.get('gene_names_json','[]'))
        result[side+'_primary_sequence_sources_json']=json.dumps(list(records.values()),sort_keys=True)
        result[side+'_primary_source_enum_json']=json.dumps(sorted({r['source'] for r in records.values()}))
        result[side+'_primary_accessions_json']=json.dumps(sorted({r['accession'] for r in records.values()}))
        result[side+'_signal_status_json']=json.dumps(sorted({r['signal_status'] for r in records.values()}))
        result[side+'_mature_status_json']=json.dumps(sorted({r['mature_status'] for r in records.values()}))
        result[side+'_primary_protein_status']='AVAILABLE' if records else 'NO_VERIFIED_PRIMARY_PROTEIN_SEQUENCE'
    norm=lambda x:re.sub('[^a-z0-9]','',str(x).lower())
    aliases={norm(label)}
    for r in primary:
        try:aliases.update(norm(x) for x in json.loads(r.get('gene_names_json','[]')))
        except (ValueError,TypeError):pass
        path=ROOT/r.get('sequence_evidence_path','')
        if not path.is_file():continue
        try:
            raw=json.loads(path.read_text());entries=raw.get('results',[raw]) if isinstance(raw,dict) else []
            for entry in entries:
                desc=entry.get('proteinDescription',{})
                names=[desc.get('recommendedName',{})]+desc.get('alternativeNames',[])
                for name in names:
                    text=name.get('fullName',{}).get('value','')
                    if text:
                        aliases.add(norm(text))
                        if text.lower().startswith('serum '):aliases.add(norm(text[6:]))
        except (ValueError,OSError,AttributeError,TypeError):pass
    matched=[r for r in sampling_rows if r.get('panel_kind')=='ORIGINAL_METHOD_COMPARISON' and norm(r.get('protein_name','')) in aliases]
    if not matched:matched=[r for r in sampling_rows if r.get('gene_symbol')==label and r.get('panel_kind') in ('ANCHOR','CANINE_L2')]
    significant=any(truth(r.get('nominal_p_lt005')) for r in matched)
    original=any(r.get('panel_kind')=='ORIGINAL_METHOD_COMPARISON' for r in matched)
    for suffix in ('min','max','n_available','n_primary_formal','missing_status'):
        result['FULL_LENGTH_surface_candidate_identity_'+suffix]=result['FULL_LENGTH_surface_candidate_identity_percent_'+suffix]
    result['sampling_warning_status']='REPORTED_METHOD_DIFFERENCE' if significant else ('REPORTED_COMPARISON_NOT_NOMINALLY_SIGNIFICANT' if original else 'NOT_TESTED_OR_NOT_REPORTED')
    result['sampling_evidence_json']=json.dumps(matched,sort_keys=True)
    result['sampling_audit_path']='data/processed/gate1/sampling_confounding_audit.tsv'
    result['sampling_audit_sha256']=sha(ROOT/result['sampling_audit_path'])
    result['sampling_caveat']='Method-comparison evidence is source-specific; nonsignificance or unreported comparisons do not establish absence of sampling effects.'
    result['physical_warning']='Theoretical dog-minus-human pI ranges have no assay cutoff. Surface regions are sequence-scale predictions, not validated epitopes. Full-length surface identity is an explicit raw full-length proxy, not a mature metric and does not override mature-risk NA. Unknown mature boundaries remain NA.'
    result['sequence_metrics_source_path']='data/processed/gate2/sequence_epitope_conservation.tsv'
    result['sequence_metrics_source_sha256']=sha(OUT/'sequence_epitope_conservation.tsv')
    return result

def replay():
    selection=read(OUT/'target_candidate_selection.tsv');audits=read(OUT/'candidate_sequence_audit.tsv')
    audit={r['target_label']:r for r in audits}
    if 'IgG' in audit and not any(r['target_label']=='IgG' for r in selection):selection.append({k:audit['IgG'].get(k,'') for k in selection[0]})
    all_source_rows=read(ROOT/'data/processed/gate1/gene_direction_evidence.tsv')
    dogrows=[r for r in all_source_rows if r['cohort_id'] in ('Sussadee2021_KCS','Yogo2026_KCS_direction')]
    dog={}
    for r in dogrows:
        g=r['human_gene_symbol'] or ('IgG' if truth(r.get('is_ig')) else '')
        if g:dog.setdefault(g,[]).append(r)
    gapdata=json.loads((ROOT/'data/processed/gate1_5/inherited_absence_evidence_review.json').read_text())
    gaps={r['human_symbol']:r for r in gapdata if len(r.get('successful_official_responses',[]))>=2 and not r.get('hcop_matching_rows')}
    riskpath=OUT/'sequence_epitope_conservation.tsv'
    seq=read(riskpath) if riskpath.exists() else []
    pair_registry=read(OUT/'target_pair_registry.tsv')
    panel_rows=read(OUT/'target_panel_sequences.tsv')
    sampling_rows=read(ROOT/'data/processed/gate1/sampling_confounding_audit.tsv')
    alias_targets={r['target_label'] for r in panel_rows if 'ALIAS' in r.get('canine_name_relationship','').upper()}
    mature=[r for r in seq if r.get('comparison_track')=='MATURE_SECRETED_PRECURSOR']
    pairrisks=[]
    for r in mature:
        boundary=truth(r.get('mature_boundary_evaluable',False))
        for offset in (-5,0,5):
            risk=classify_sequence_risk(r.get('mature_identity_percent'),r.get('surface_candidate_identity_percent'),r.get('win15_frac_ge80'),offset_pp=offset,mature_boundary_evaluable=boundary)
            pairrisks.append(dict(r,offset_pp=offset,sequence_only_risk=risk,mature_boundary_evaluable=boundary))
    present_primary={r['pair_id'] for r in mature if truth(r.get('primary_sequence_comparison'))}
    missing_primary=[r for r in pair_registry if r['pair_id'] not in present_primary]
    for r in missing_primary:
        for offset in (-5,0,5):
            pairrisks.append(dict(r,comparison_track='MATURE_SECRETED_PRECURSOR',comparison_status='NO_PRIMARY_SEQUENCE_COMPARISON',formal_ortholog_pair=('ORTHOLOG' in r.get('relation_type','').upper()),primary_sequence_comparison=False,missing_primary_placeholder=True,mature_boundary_evaluable=False,offset_pp=offset,sequence_only_risk='NA'))
    detailed=[];subtypes=[];wide=[];blockers=[]
    consensus_by_track={track:read(ROOT/'data/processed/gate1_5'/filename) for track,filename in TRACKS.items()}
    for target in selection:
        label=target['target_label'];g=label;a=audit.get(label,{})
        dogs=dog.get(g,[]);dd=[r['direction'] for r in dogs]
        # Yogo directions are relative spot fractions; total-protein wetting proxy does not establish per-protein output.
        contextual=any(r['cohort_id']=='Yogo2026_KCS_direction' for r in dogs)
        orth=a.get('gene_orthology_status')=='VERIFIED_GENE_ORTHOLOG'
        gap=g in gaps and not orth
        family=a.get('gene_orthology_status')=='IG_MULTILOCUS_NO_FORCED_PAIR' or label in alias_targets or truth(a.get('antigen_naming_risk')) or any(r.get('target_label')==label and any(token in r.get('relation_type','').upper() for token in ('FAMILY','ALIAS','NAMING')) for r in pair_registry)
        csa=[r for r in all_source_rows if r['cohort_id']=='Sussadee2021_CsA' and r['human_gene_symbol']==g]
        combined=dict(target_metadata(label,panel_rows,seq,sampling_rows),**target,antigen_naming_risk_evidence_path='data/processed/gate2/canonical_selection_and_alias_correction.json' if label in alias_targets else '',canine_name_relationship='SAME_GENE_ALIAS_RECORD_COMPARISON_NOT_ESTABLISHED_PARALOGS' if label in alias_targets else '',formalOrthologExists=orth,family_panel_present=family,retrieval_status=a.get('retrieval_status','UNKNOWN'),dog_primary_accessions_json=a.get('dog_primary_accessions_json','[]'),retrieved_canine_sequence_count=a.get('retrieved_canine_sequence_count','0'),post_csa_vs_kcs_directions_json=json.dumps([r['direction'] for r in csa]),post_csa_evidence_source_keys_json=json.dumps([r['source_key'] for r in csa]),post_csa_caveat='Group-pooled treatment comparison; no individual paired inference; global ANOVA not pairwise' if csa else '',human_uniprot=a.get('human_uniprot',''),dog_uniprot_candidates_json=a.get('dog_uniprot_candidates_json','[]'),gene_orthology_status=a.get('gene_orthology_status','UNKNOWN'),mapping_evidence_paths=a.get('mapping_evidence_paths','[]'))
        combined['dog_kcs_directions_json']=json.dumps(dd)
        combined['dog_kcs_source_evidence_json']=json.dumps([{k:r.get(k,'') for k in ('cohort_id','parent_study_id','source_key','source_curated_path','source_table_refs_json')} for r in dogs],sort_keys=True)
        combined['post_csa_source_evidence_json']=json.dumps([{k:r.get(k,'') for k in ('cohort_id','parent_study_id','source_key','direction','contrast_standardized','source_curated_path','source_table_refs_json')} for r in csa],sort_keys=True)
        combined['flux_caveat']='Relative spot-volume directions do not establish protein-specific output; total concentration × STT group-means proxy is not volumetric or individual protein flux.' if contextual else 'No protein-specific flux inference available.'
        combined['flux_evidence_source_path']='data/processed/gate0_6/yogo_evidence.json' if contextual else ''
        flux_path=ROOT/combined['flux_evidence_source_path']
        combined['flux_evidence_source_sha256']=sha(flux_path) if flux_path.is_file() else ''
        for track,filename in TRACKS.items():
            consensus=consensus_by_track[track]
            lookup={(r['ortholog_key'],r['subtype_group']):r for r in consensus if r['scope_analysis']=='bidirectional_only'}
            for subtype in ('ALL','A','B','C'):
                h=lookup.get((g,subtype),{});hd=h.get('consensus_direction','NOT_REPORTED');sig=sum(int(h.get(k,0)) for k in ('n_sig_up','n_sig_down','n_parent_conflict'))>0
                cat,matches=classify_category(confirmed_annotation_gap=gap,family_only=family,human_direction=hd,dog_directions=dd,human_significant=sig,ortholog_verified=orth,context_conflict=contextual)
                row=dict(target_label=label,human_gene_symbol=g,analysis_track=track,subtype_group=subtype,category=cat,matched_categories_json=json.dumps(matches),human_direction=hd,human_significant=sig,human_heterogeneity=(hd=='DISCORDANT'),observed_direction_concordance=(hd in ('UP','DOWN') and set(dd)=={hd}),observed_direction_opposition=(hd in ('UP','DOWN') and any(d!=hd for d in dd)),directional_core=h.get('directional_core','False'),n_sig_up=h.get('n_sig_up',0),n_sig_down=h.get('n_sig_down',0),n_parent_conflict=h.get('n_parent_conflict',0),n_measured_ns=h.get('n_measured_ns',0),n_not_reported=h.get('n_not_reported',0),n_parent_eligible=h.get('n_parent_eligible',0),dog_directions_json=json.dumps(dd),canine_source_keys_json=json.dumps([r['source_key'] for r in dogs]),canine_evidence_quality='QUALITATIVE_RELATIVE_SPOT_VOLUME_NO_PAIRWISE_P' if contextual else ('POOLED_2DE_AUTHOR_DIRECTION_GLOBAL_ANOVA_NOT_PAIRWISE' if dogs else 'KCS_NOT_REPORTED'),flux_interpretability_conflict=contextual,ortholog_status=a.get('gene_orthology_status','UNKNOWN'),formalOrthologExists=orth,family_panel_present=family,annotation_gap_evidence_path='data/processed/gate1_5/inherited_absence_evidence_review.json' if gap else '',human_consensus_path='data/processed/gate1_5/'+filename,human_consensus_sha256=sha(ROOT/'data/processed/gate1_5'/filename))
                if subtype!='ALL':
                    subtypes.append(row)
                    for field in ('human_direction','n_sig_up','n_sig_down','n_measured_ns','n_not_reported','n_parent_conflict','n_parent_eligible','directional_core'):
                        combined[track+'__human_'+subtype+'_'+field]=row[field]
                    continue
                for offset in (-5,0,5):
                    formal=[r['sequence_only_risk'] for r in pairrisks if r['target_label']==label and int(r['offset_pp'])==offset and truth(r.get('formal_ortholog_pair')) and truth(r.get('primary_sequence_comparison'))]
                    all_formal=[r['sequence_only_risk'] for r in pairrisks if r['target_label']==label and int(r['offset_pp'])==offset and truth(r.get('formal_ortholog_pair'))]
                    rr=dict(row,offset_pp=offset,n_formal_sequence_combinations=len(formal),n_all_alternate_formal_combinations=len(all_formal),sequence_only_target_risk=aggregate_target_risk(formal),context_policy_target_risk=aggregate_target_risk(formal,cat),all_alternate_sequence_sensitivity_risk=aggregate_target_risk(all_formal),all_alternate_context_policy_sensitivity_risk=aggregate_target_risk(all_formal,cat))
                    detailed.append(rr)
                    if offset==0:
                        for key in ('category','matched_categories_json','human_direction','human_significant','human_heterogeneity','directional_core','n_sig_up','n_sig_down','n_parent_conflict','n_measured_ns','n_not_reported','n_parent_eligible','dog_directions_json','canine_source_keys_json','canine_evidence_quality','observed_direction_concordance','observed_direction_opposition','flux_interpretability_conflict','annotation_gap_evidence_path','human_consensus_path','human_consensus_sha256','sequence_only_target_risk','context_policy_target_risk','n_formal_sequence_combinations','all_alternate_sequence_sensitivity_risk'):combined[track+'__'+key]=rr[key]
                if cat not in CATEGORIES:blockers.append(dict(target_label=label,analysis_track=track,reason='No significant human direction in this track and no supported canine/context/family/annotation-gap category'))
        wide.append(combined)
    counts={}
    for track in TRACKS:
        for offset in (-5,0,5):
            rs=[r for r in detailed if r['analysis_track']==track and r['offset_pp']==offset]
            counts[f'{track}/{offset:+d}pp']={x:sum(r['context_policy_target_risk']==x for r in rs) for x in ('LOW','MODERATE','HIGH','NA')};counts[f'{track}/{offset:+d}pp']['denominator']=len(rs)
    pair_counts={}
    for offset in (-5,0,5):
        for scope in ('primary_formal','all_formal_alternate_sensitivity','family_internal_descriptive'):
            rs=[r for r in pairrisks if not truth(r.get('missing_primary_placeholder')) and int(r['offset_pp'])==offset and ((truth(r.get('formal_ortholog_pair')) and (scope=='all_formal_alternate_sensitivity' or (scope=='primary_formal' and truth(r.get('primary_sequence_comparison'))))) or (scope=='family_internal_descriptive' and not truth(r.get('formal_ortholog_pair'))))]
            pair_counts[f'{scope}/{offset:+d}pp']={x:sum(r['sequence_only_risk']==x for r in rs) for x in ('LOW','MODERATE','HIGH','NA')};pair_counts[f'{scope}/{offset:+d}pp']['denominator']=len(rs)
    input_paths=[OUT/'target_candidate_selection.tsv',OUT/'candidate_sequence_audit.tsv',OUT/'target_pair_registry.tsv',ROOT/'data/processed/gate1_5/inherited_absence_evidence_review.json']+[ROOT/'data/processed/gate1_5'/name for name in TRACKS.values()]
    if riskpath.exists():input_paths.append(riskpath)
    input_paths.append(OUT/'target_panel_sequences.tsv')
    if (OUT/'canonical_selection_and_alias_correction.json').exists():input_paths.append(OUT/'canonical_selection_and_alias_correction.json')
    receipt=dict(gate2_identity_update_scope='Current canine alias/entry correction applies only to Gate2 target, sequence and interpretation. Gate0/Gate1.5 Tier3 records and old permutation outputs are not rewritten or rerun; no claim that old backgrounds/permutation values are numerically unaffected. Frozen Gate1.5 human consensus and the seven named non-Ig canine KCS directions are retained as input evidence.',missing_primary_pairs=[dict(pair_id=r['pair_id'],target_label=r['target_label'],relation_type=r.get('relation_type',''),risk='NA') for r in missing_primary],pair_count_denominator_note='Actual sequence combinations only in pair_risk_counts; three missing-primary placeholders retained in pair risk TSV but excluded from counts. Master includes all41 targets.',input_sha256={str(p.relative_to(ROOT)):sha(p) for p in input_paths},yogo_total_protein_wetting_proxy=dict(total_concentration_ratio=30.7/11.5,stt_wetting_ratio=5.4/22.9,product_of_group_means_ratio=(30.7/11.5)*(5.4/22.9),paper_approximation=.64,critical_relative_fraction_fold_for_total_wetting_proxy=1/((30.7/11.5)*(5.4/22.9)),protein_specific_flux_inferred=False,limitation='STT mm/min is a wetting flow proxy, not volumetric flow; product of means is not mean individual protein flux; no protein-specific FC or flux inferred'),pair_risk_counts=pair_counts,category_priority=['CAT5','CAT4','CAT2','CAT1','CAT3'],category_definitions={'CAT1':'Unconflicted human significant consensus and matching reported canine KCS direction; canine significance limitations retained','CAT2':'Canine KCS reported and opposite or human mixed directions, or canine relative fraction/flux interpretation conflict; does not prove per-protein output reversal','CAT3':'Human significant evidence and verified gene ortholog but KCS not reported','CAT4':'Antigen naming/entry-assignment risk or Ig multilocus policy. Official alias/gene orthology is retained separately; historical presumed paralogy is not assumed','CAT5':'Successful official dual-database no annotated ortholog; not evolutionary loss'},risk_thresholds=dict(low_mature_ge=80,low_surface_ge=75,low_window_fraction_ge=.5,high_mature_lt=60,high_surface_lt=55),threshold_offsets_pp=[-5,0,5],window_internal_identity_cutoff_fixed=80,target_aggregation='Provider-designated primary formal combinations only (alternates retained in pair sensitivity): any HIGH; else any NA or absent => NA; else all LOW => LOW; else MODERATE. Family/internal excluded. CAT4/5 override context-policy risk to HIGH only.',counts=counts,blockers=blockers,go_status='BLOCKED_UNCLASSIFIED_TARGETS' if blockers else ('CLASSIFICATION_COMPLETE_WAITING_SEQUENCE' if not riskpath.exists() else 'CLASSIFICATION_COMPLETE'),sequence_input_present=riskpath.exists(),dog_evidence_path='data/processed/gate1/gene_direction_evidence.tsv',dog_evidence_sha256=sha(ROOT/'data/processed/gate1/gene_direction_evidence.tsv'))
    return {'translational_triage_master.tsv':tsv(wide),'translational_triage.tsv':tsv(wide),'subtype_specific_triage.tsv':tsv(subtypes),'target_risk_threshold_sensitivity.tsv':tsv(detailed),'pair_risk_threshold_sensitivity.tsv':tsv(pairrisks),'triage_rule_receipt.json':(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n').encode()}
def main():
    for name,content in replay().items():(OUT/name).write_bytes(content)
if __name__=='__main__':main()
