import sys,json,csv
from pathlib import Path
import pytest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from gate2_translational_triage import classify_sequence_risk as risk, aggregate_target_risk as agg, classify_category, CATEGORIES

@pytest.mark.parametrize('m,s,w,expected',[(80,75,.5,'LOW'),(79.999,75,.5,'MODERATE'),(80,74.999,.5,'MODERATE'),(80,75,.499,'MODERATE'),(60,55,0,'MODERATE'),(59.999,99,1,'HIGH'),(99,54.999,1,'HIGH'),(None,99,1,'NA'),(99,None,1,'NA'),(99,99,None,'NA'),(None,54,1,'HIGH')])
def test_thresholds(m,s,w,expected):assert risk(m,s,w)==expected

def test_offsets_and_maturity():
    assert risk(80,75,.5,offset_pp=5)=='MODERATE'
    assert risk(75,70,.45,offset_pp=-5)=='LOW'
    assert risk(64,90,1,offset_pp=5)=='HIGH'
    assert risk(99,99,1,mature_boundary_evaluable=False)=='NA'
    assert risk(None,None,None,category='CAT4')=='HIGH'

def test_conservative_aggregation():
    assert agg(['LOW','HIGH'])=='HIGH'
    assert agg(['LOW','NA'])=='NA'
    assert agg([])=='NA'
    assert agg(['LOW','MODERATE'])=='MODERATE'
    assert agg(['LOW','LOW'])=='LOW'

def test_mixed_and_absence():
    assert classify_category(human_direction='DISCORDANT',dog_directions=['UP'],human_significant=True)[0]=='CAT2'
    assert classify_category(human_direction='UP',dog_directions=['UP'],human_significant=True)[0]=='CAT1'
    assert classify_category(human_direction='UP',dog_directions=['UP'],human_significant=True,context_conflict=True)[0]=='CAT2'
    assert classify_category()[0]=='UNCLASSIFIED_EVIDENCE_GAP'
    assert classify_category(confirmed_annotation_gap=True,family_only=True)[0]=='CAT5'

def test_final_target_table():
    p=ROOT/'data/processed/gate2/translational_triage.tsv'
    if not p.exists():pytest.skip('Awaiting final sequence provider')
    with p.open() as handle:
        rows=list(csv.DictReader(handle,delimiter='\t'))
    assert len(rows)==41 and len({r['target_label'] for r in rows})==41
    for r in rows:
        for track in ('Primary_All_Bidirectional','Sensitivity_No_IOVS'):
            assert r[track+'__category'] in CATEGORIES
            assert r[track+'__context_policy_target_risk'] in ('HIGH','LOW','MODERATE','NA')


def test_human_only_heterogeneity_is_not_empirical_cross_species_discordance():
    assert classify_category(human_direction='DISCORDANT',dog_directions=[],human_significant=True,ortholog_verified=True)[0]=='CAT3'


def test_context_needs_dog_and_unverified_maturity_is_na():
    assert classify_category(context_conflict=True,human_significant=True,ortholog_verified=True,dog_directions=[])[0]=='CAT3'
    assert risk(50,50,.1,mature_boundary_evaluable=False)=='NA'


def test_clinical_guide_contract_and_subtype_source_alignment():
    def load(name):
        with (ROOT/'data/processed/gate2'/name).open() as handle:
            return list(csv.DictReader(handle,delimiter='\t'))
    rows=load('veterinary_clinical_assay_guide.tsv')
    subtype={(r['target_label'],r['analysis_track'],r['subtype_group']):r for r in load('subtype_specific_triage.tsv')}
    assert len(rows)==82
    assert len({(r['target_label'],r['analysis_track']) for r in rows})==82
    required={'dog_kcs_directions_json','dog_kcs_quality','dog_kcs_source_evidence_json','post_csa_vs_kcs_directions_json','post_csa_source_evidence_json','mature_identity_percent_min','mature_identity_percent_max','surface_identity_percent_min','surface_identity_percent_max','full_length_identity_percent_min','full_length_identity_percent_max','full_length_delta_pI_min','mature_delta_pI_min','FULL_LENGTH_surface_candidate_identity_min','FULL_LENGTH_surface_candidate_identity_max','dog_signal_status_json','dog_mature_status_json','dog_primary_protein_status','dog_primary_sequence_sources_json','sampling_warning_status','sampling_evidence_json','sampling_audit_sha256','flux_caveat','flux_evidence_source_path','physical_warning','sequence_metrics_source_sha256'}
    for r in rows:
        assert required<=r.keys()
        for st in ('A','B','C'):
            source=subtype[r['target_label'],r['analysis_track'],st]
            assert r['human_'+st+'_direction']==source['human_direction']
            for field in ('n_sig_up','n_sig_down','n_measured_ns','n_not_reported','n_parent_conflict','n_parent_eligible'):
                assert r['human_'+st+'_'+field]==source[field]
        for record in json.loads(r['dog_primary_sequence_sources_json']):
            assert record['source'] in ('NCBI_REFSEQ_9615','UNIPROT_9615')
            assert record['accession'] and record['accession_version']
            assert record['taxon']=='9615'
        for prefix in ('mature_identity_percent','surface_identity_percent','full_length_identity_percent','full_length_delta_pI','mature_delta_pI'):
            if int(r[prefix+'_n_available'])==0:
                assert r[prefix+'_min']=='NA' and r[prefix+'_max']=='NA'
    by={(r['target_label'],r['analysis_track']):r for r in rows}
    assert by['LCN1','Primary_All_Bidirectional']['sampling_warning_status']=='REPORTED_METHOD_DIFFERENCE'
    for label in ('ALB','LTF'):
        evidence=json.loads(by[label,'Primary_All_Bidirectional']['sampling_evidence_json'])
        capillary=[x for x in evidence if x['contrast']=='Microcapillary vs Schirmer']
        sponge=[x for x in evidence if x['contrast']=='Ophthalmic sponge vs Schirmer']
        assert capillary and all(x['nominal_p_lt005']=='False' for x in capillary)
        assert sponge and all(x['nominal_p_lt005']=='True' for x in sponge)
