"""Static sequence benchmark versus evidence-aware triage; no clinical assay claims."""
from pathlib import Path
import json
from gate2_translational_triage import read,tsv,number,OUT,ROOT,TRACKS,sha,truth
DOI='10.1016/j.jtos.2025.05.004'
URL='https://helvia.uco.es/xmlui/bitstream/handle/10396/35699/1-s2.0-S1542012425000655-main.pdf?isAllowed=y&sequence=1'
# Published dog-column values; table-specific footnotes retained literally, not imputed sequences.
REFERENCE={'LTF':(73.3,'Table1:c Predicted'),'ALB':(80.4,'Table1'),'LCN1':(57.5,'Table1'),'LYZ':(51.5,'Table1'),'PIP':(49.7,'Table1'),'TF':(71.7,'Table1'),'ANXA1':(91.9,'Table1'),'MMP9':(79.2,'Table2')}

def replay():
    triage=read(OUT/'translational_triage.tsv');wide_summary=read(OUT/'sequence_epitope_conservation_summary.tsv');seq=read(OUT/'sequence_epitope_conservation.tsv');rows=[];comparison=[]
    for t in triage:
        label=t['target_label'];full=[s for s in seq if s.get('target_label')==label and s.get('comparison_track')=='FULL_LENGTH' and s.get('formal_ortholog_pair','').lower()=='true' and s.get('primary_sequence_comparison','').lower()=='true']
        values=[number(s.get('identity_percent')) for s in full];good=[v for v in values if v is not None]
        # A deliberately simple project baseline, not a threshold proposed by the cited paper.
        baseline='NA' if not values or len(good)!=len(values) else ('LOW' if all(v>=80 for v in good) else 'NON_LOW')
        pi_rows=[r for r in wide_summary if r.get('target_label')==label and truth(r.get('formal_ortholog_pair')) and truth(r.get('primary_sequence_comparison'))]
        full_pi=[number(r.get('full_length_delta_pI')) for r in pi_rows]
        mature_pi=[number(r.get('delta_pI')) if truth(r.get('mature_boundary_evaluable')) else None for r in pi_rows]
        pi_fields={}
        for prefix,vals in [('full_length_delta_pI',full_pi),('mature_delta_pI',mature_pi)]:
            available=[v for v in vals if v is not None]
            pi_fields[prefix+'_min']=min(available) if available else 'NA'
            pi_fields[prefix+'_max']=max(available) if available else 'NA'
            pi_fields[prefix+'_n_available']=len(available)
            pi_fields[prefix+'_n_primary_formal']=len(vals)
            pi_fields[prefix+'_missing_status']='COMPLETE' if vals and len(available)==len(vals) else ('PARTIAL' if available else 'NOT_EVALUABLE')
        pi_fields['pI_difference_definition']='Theoretical dog minus human pI; no decision cutoff; full length and verified mature precursor reported separately'
        pi_fields['pI_source_path']='data/processed/gate2/sequence_epitope_conservation_summary.tsv'
        pi_fields['pI_source_sha256']=sha(OUT/'sequence_epitope_conservation_summary.tsv')
        for track in TRACKS:
            rows.append(dict(pi_fields,target_label=label,analysis_track=track,static_full_length_project_baseline=baseline,static_project_cutoff_percent=80,n_primary_formal_combinations=len(values),minimum_full_length_identity_percent=min(good) if good else 'NA',maximum_full_length_identity_percent=max(good) if good else 'NA',context_category=t[track+'__category'],directional_core=t[track+'__directional_core'],human_direction=t[track+'__human_direction'],n_sig_up=t[track+'__n_sig_up'],n_sig_down=t[track+'__n_sig_down'],n_parent_conflict=t[track+'__n_parent_conflict'],n_measured_ns=t[track+'__n_measured_ns'],n_not_reported=t[track+'__n_not_reported'],n_parent_eligible=t[track+'__n_parent_eligible'],n_sig_up_primary=t['Primary_All_Bidirectional__n_sig_up'],n_sig_down_primary=t['Primary_All_Bidirectional__n_sig_down'],n_sig_up_no_iovs=t['Sensitivity_No_IOVS__n_sig_up'],n_sig_down_no_iovs=t['Sensitivity_No_IOVS__n_sig_down'],directional_core_primary=t['Primary_All_Bidirectional__directional_core'],directional_core_no_iovs=t['Sensitivity_No_IOVS__directional_core'],sequence_risk=t[track+'__sequence_only_target_risk'],context_policy_risk=t[track+'__context_policy_target_risk'],clinical_interpretation='Preclinical prioritization only; no species-crossreactive assay, epitope binding, diagnostic or therapeutic validation'))
        if label in REFERENCE:
            val,note=REFERENCE[label]
            for s in full or [{}]:comparison.append(dict(target_label=label,pair_id=s.get('pair_id','NA'),reference_dog_similarity_percent=val,reference_verification_status='EXTERNAL_INDEX_NOT_VERIFIED_FROM_FULLTEXT',benchmark_ground_truth_eligible=False,included_in_primary_disagreement_counts=False,reference_table_note=note,reference_doi=DOI,reference_url=URL,current_global_identity_percent=s.get('identity_percent','NA'),comparison_caveat='Not exact replication: published BLAST similarity and sequence versions/precursors/surrogates differ from current global all-column identity'))
    core_sets={}
    for track,filename in TRACKS.items():
        cr=read(ROOT/'data/processed/gate1_5'/filename)
        core_sets[track]={st:sorted({r['ortholog_key'] for r in cr if r['scope_analysis']=='bidirectional_only' and r['subtype_group']==st and truth(r['directional_core'])}) for st in ('ALL','A','B','C')}
    core_changes={st:dict(primary_core_count=len(core_sets['Primary_All_Bidirectional'][st]),no_iovs_core_count=len(core_sets['Sensitivity_No_IOVS'][st]),lost_core_genes=sorted(set(core_sets['Primary_All_Bidirectional'][st])-set(core_sets['Sensitivity_No_IOVS'][st])),gained_core_genes=sorted(set(core_sets['Sensitivity_No_IOVS'][st])-set(core_sets['Primary_All_Bidirectional'][st]))) for st in ('ALL','A','B','C')}
    for r in rows:
        r['whole_universe_primary_ALL_core_count']=core_changes['ALL']['primary_core_count']
        r['whole_universe_no_iovs_ALL_core_count']=core_changes['ALL']['no_iovs_core_count']
        r['whole_universe_subtype_core_changes_json']=json.dumps(core_changes,sort_keys=True)
    static_low_audit={}
    for track in TRACKS:
        low=[r for r in rows if r['analysis_track']==track and r['static_full_length_project_baseline']=='LOW']
        static_low_audit[track]=dict(n_static_low=len(low),context_category_counts={c:sum(r['context_category']==c for r in low) for c in ('CAT1','CAT2','CAT3','CAT4','CAT5')},sequence_risk_counts={v:sum(r['sequence_risk']==v for r in low) for v in ('LOW','MODERATE','HIGH','NA')},interpretation='Static identity-only LOW is not validated assay compatibility. NA remains unassessed and is not HIGH.')
    receipt=dict(static_identity_low_audit=static_low_audit,gate2_identity_update_scope='Canf1-OBP2B same-gene alias correction is applied only in Gate2. Earlier Tier3 records and permutation analyses remain frozen, not rerun; their numerical impact has not been evaluated. Human consensus remains frozen Gate1.5.',core_changes=core_changes,reference=dict(doi=DOI,title='Identification of a translatable animal model for dry eye disease using comparative analysis of tear proteins across species',journal='The Ocular Surface',year=2025,pubmed='https://pubmed.ncbi.nlm.nih.gov/40345389/',publisher='https://www.sciencedirect.com/science/article/pii/S1542012425000655',public_table_url=URL,evidence_method='Public web-indexed table excerpt and institutional abstract; direct OA PDF attempts returned anti-bot HTML, no local PDF parsed',scope='Healthy-protein sequence and physicochemical comparison; not DED directional or commercial-assay crossreactivity validation'),external_reference_status='EXTERNAL_INDEX_NOT_VERIFIED_FROM_FULLTEXT',external_reference_in_primary_disagreement_counts=False,baseline_policy='Project-defined static global identity >=80%; not a clinical threshold or the original paper decision rule',translation_limits=['Local sequence-scale candidates are predicted physicochemical regions, not experimentally mapped epitopes','Mature precursor excludes exact verified signal peptide, not all proteolytic processing','IgG is a multi-locus family description, not one human-dog chain ortholog','No annotated dog ortholog does not prove evolutionary absence','Canine pooled 2DE and human subtype evidence do not establish diagnostic performance','Relative spot-volume directions and total protein/STT proxy cannot establish protein-specific secretion flux'],track_counts={track:{'targets':len(triage),'categories':{cat:sum(t[track+'__category']==cat for t in triage) for cat in ['CAT1','CAT2','CAT3','CAT4','CAT5','UNCLASSIFIED_EVIDENCE_GAP']}} for track in TRACKS},input_sha256={name:sha(OUT/name) for name in ['translational_triage.tsv','sequence_epitope_conservation.tsv','sequence_epitope_conservation_summary.tsv']})
    guide=[]
    subtype_rows=read(OUT/'subtype_specific_triage.tsv')
    subtype_lookup={(r['target_label'],r['analysis_track'],r['subtype_group']):r for r in subtype_rows}
    master_lookup={r['target_label']:r for r in triage}
    for r in rows:
        cat=r['context_category'];risk=r['context_policy_risk']
        target=master_lookup[r['target_label']];track=r['analysis_track']
        guide_metadata={k:v for k,v in target.items() if not any(k.startswith(t+'__') for t in TRACKS)}
        guide_metadata['dog_kcs_quality']=target[track+'__canine_evidence_quality']
        guide_metadata['human_consensus_path']=target[track+'__human_consensus_path']
        guide_metadata['human_consensus_sha256']=target[track+'__human_consensus_sha256']
        for subtype in ('A','B','C'):
            local=subtype_lookup[(r['target_label'],track,subtype)]
            guide_metadata['human_'+subtype+'_direction']=local['human_direction']
            for field in ('n_sig_up','n_sig_down','n_measured_ns','n_not_reported','n_parent_conflict','n_parent_eligible','directional_core'):
                guide_metadata['human_'+subtype+'_'+field]=local[field]
        guide.append(dict(guide_metadata,target_label=r['target_label'],analysis_track=r['analysis_track'],category=cat,sequence_risk=r['sequence_risk'],context_policy_risk=risk,assay_scope='Veterinary tear protein measurement; preclinical assay development guidance',recommended_validation='Use dog-validated reagent or directly validate human-reagent binding in dog matrix; dilution parallelism, spike recovery and species-specific calibration required',category_constraint={'CAT1':'Direction concordance only; does not establish cross-reactive antibody binding','CAT2':'Retain subtype, opposite or mixed directions and concentration/collection context before interpreting measured change','CAT3':'Canine KCS disease response unreported; no inferred canine biomarker performance','CAT4':'Antigen naming/entry-assignment risk or Ig multilocus policy; current alias and gene-orthology evidence is retained, historical presumed paralogy is not assumed','CAT5':'No annotated dog ortholog in successful official snapshots; do not substitute an unrelated antigen'}.get(cat,'Insufficient evidence; block translational category assignment'),low_risk_meaning='LOW denotes sequence-rule compatibility only, not an assay validation result',commercial_epitope_status='UNKNOWN_NOT_EVALUATED',clinical_status='NOT_CLINICALLY_VALIDATED'))
    return {'comparison_vs_2025_paradigm.tsv':tsv(rows),'veterinary_clinical_assay_guide.tsv':tsv(guide),'static_vs_context_benchmark.tsv':tsv(rows),'benchmark_reference_comparison.tsv':tsv(comparison),'clinical_translation_summary.json':(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n').encode()}
def main():
    for name,content in replay().items():(OUT/name).write_bytes(content)
if __name__=='__main__':main()
