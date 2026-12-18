"""Regression: assay observation does not imply a tested/NS disease contrast."""
import sys
from pathlib import Path
import pandas as pd
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from gate1_5_cross_species_audit import build_backgrounds

def test_quantified_untested_enters_background_without_becoming_ns():
 source=pd.DataFrame([dict(ortholog_key='OBSERVED_GENE',strict_pair_eligible='True',observation_status='QUANTIFIED_NO_CONTRAST_TEST',four_state='NOT_DETECTED_OR_NOT_REPORTED',analysis_state='NOT_REPORTED',input_generation='new_gate1_5',source_count_discrepancy='False',full_table_verified='True')])
 before=source.copy(deep=True)
 prior=pd.DataFrame([dict(background_id='observed_strict_ortholog_union',ortholog_key='BASE'),dict(background_id='L1_baseline_observed_strict_ortholog_union',ortholog_key='BASE')])
 result=build_backgrounds(source,prior)
 assert result['U_union']=={'BASE','OBSERVED_GENE'}
 assert result['U_L1_baseline']=={'BASE'}
 pd.testing.assert_frame_equal(source,before)
 assert source.iloc[0].four_state=='NOT_DETECTED_OR_NOT_REPORTED'
 assert source.iloc[0].analysis_state=='NOT_REPORTED'

def test_whole_source_exclusion_retains_independent_observation_support():
 source=pd.DataFrame([dict(ortholog_key=gene,strict_pair_eligible='True',observation_status='QUANTIFIED_NO_CONTRAST_TEST',input_generation='new_gate1_5',source_count_discrepancy=flag) for gene,flag in [('FLAGGED_ONLY','True'),('SHARED','True'),('SHARED','False')]])
 prior=pd.DataFrame([dict(background_id='observed_strict_ortholog_union',ortholog_key='BASE'),dict(background_id='L1_baseline_observed_strict_ortholog_union',ortholog_key='BASE')])
 assert build_backgrounds(source,prior,False)['U_union']=={'BASE','FLAGGED_ONLY','SHARED'}
 assert build_backgrounds(source,prior,True)['U_union']=={'BASE','SHARED'}
