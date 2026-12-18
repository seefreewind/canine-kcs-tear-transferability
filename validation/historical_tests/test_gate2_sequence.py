"""Independent synthetic sequence tests; no network, project outputs, or real targets."""
import sys
from pathlib import Path
import json
import math
import numpy as np
import pandas as pd
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
import gate2_epitope_and_domain_audit as m


def test_global_identity_and_affine_gap_denominator():
    seq = 'ACDEFGHIKLMNPQRSTVWY'
    h,d,score = m.global_alignment(seq,seq)
    got = m.alignment_metrics(h,d)
    assert got['identity_percent'] == got['positives_percent'] == 100
    assert got['gaps_percent'] == 0
    got = m.alignment_metrics('ACD-EFG','ACDKEFG')
    assert got['identity_percent'] == 600/7
    assert got['gaps_percent'] == 100/7


def test_15mer_insertions_and_deletions_penalized():
    h = 'ACDEFGH-IKLMNPQR'
    d = 'ACDEFGHWIKLMNPQR'
    w = m.projected_window(h,d,1)
    assert w['reference_length'] == 15
    assert w['span_alignment_columns'] == 16
    assert w['reference_identity_percent'] == 100
    assert w['span_identity_percent'] == 1500/16
    assert w['dog_insertions'] == 1
    w = m.projected_window('ACDEFGHIKLMNPQR','ACDEFGH-KLMNPQR',1)
    assert w['span_identity_percent'] == 1400/15
    assert w['dog_deletions'] == 1


def test_candidate_gap_and_empty_not_zero():
    x = m.region_projection('ACDEFGH','ACD-FGH',[(0,6)])
    assert x['candidate_identity_percent'] == 600/7
    assert x['candidate_dog_gap_count'] == 1
    assert math.isnan(m.region_projection('ACD','ACD',[])['candidate_identity_percent'])


def test_kt_uses_raw_chain_mean_and_full_windows():
    seq = 'CCCCCCCCCCCCCCNNNNNNN'
    p = m.profiles(seq)
    assert np.isclose(p['kt_threshold'],(14*1.412+7*.776)/21)
    assert np.isnan(p['kt'][:3]).all() and np.isnan(p['kt'][-3:]).all()
    assert not np.isclose(p['kt_threshold'],np.nanmean(p['kt']))
    assert all(e-s+1 >= 7 for s,e in p['kt_segments'])
    assert m.runs([True]*6) == []
    assert m.runs([False]+[True]*7+[False]) == [(1,7)]


def test_published_scale_and_emini7_formula():
    # Values copied from the public IEDB Emini/KT/Parker tables, not implementation-derived.
    p = m.profiles('NNNNNNN')
    assert np.isclose(p['emini'][3], .78**7/.37**7)
    assert p['parker'][3] == 7
    assert np.isclose(p['kt'][3], .776)
    assert p['parker_z'][3] == p['emini_z'][3] == 0
    assert p['surface_segments'] == []


def test_identical_candidate_conservation_when_region_exists():
    seq='CCCCCCCCCCCCCCCCNNNNNNNNNN'
    p=m.profiles(seq)
    assert p['kt_segments']
    x=m.region_projection(seq,seq,p['kt_segments'])
    assert x['candidate_identity_percent'] == 100
    assert m.profiles('A'*30)['kt_segments'] == []
    assert m.profiles('C'*30)['kt_segments'] == []


def test_unknown_domains_and_empty_union_not_zero():
    assert math.isnan(m.domain_jaccard([],[],'UNKNOWN','UNKNOWN')[0])
    assert math.isnan(m.domain_jaccard([],[],'KNOWN_EMPTY','KNOWN_EMPTY')[0])
    assert m.domain_jaccard(['IPR1'],['IPR2'],'KNOWN','KNOWN')[0] == 0
    assert m.domain_jaccard(['IPR1','IPR2'],['IPR1'],'KNOWN','KNOWN')[0] == .5


def test_mature_signal_removal_not_active_chain_bounds():
    row=dict(sequence='MKWVTFISLLFLFSSAYSACDEFG',signal_start='1',signal_end='19',signal_status='VERIFIED',chain_start='21',chain_end='22')
    assert m.chain_sequence(row,'MATURE_SECRETED_PRECURSOR')[0] == row['sequence'][19:]
    assert not m.chain_sequence(dict(sequence='ACDEFG',signal_status='UNKNOWN'),'MATURE_SECRETED_PRECURSOR')[0]
    assert not m.valid_sequence('ACDX')


def test_pure_replay_bytes_and_missing_mature(tmp_path):
    rows=[]
    for taxon,acc in [('9606','HUMAN_SYNTHETIC'),('9615','DOG_SYNTHETIC')]:
        rows.append(dict(pair_id='SYNTHETIC',target_label='SYNTHETIC',taxon=taxon,protein_accession=acc,sequence_role='primary',sequence='CCCCCCCCCCCCCCCCNNNNNNNNNN',signal_status='UNKNOWN',interpro_status='UNKNOWN'))
    path=tmp_path/'input.tsv'
    pd.DataFrame(rows).to_csv(path,sep='\t',index=False)
    a=m.replay(path)
    assert a == m.replay(path)
    import io
    d=pd.read_csv(io.BytesIO(a['sequence_epitope_conservation.tsv']),sep='\t')
    assert d.loc[d.comparison_track.eq('FULL_LENGTH'),'identity_percent'].iloc[0] == 100
    assert d.loc[d.comparison_track.eq('MATURE_SECRETED_PRECURSOR'),'comparison_status'].iloc[0] == 'NOT_EVALUABLE'
    wide=pd.read_csv(io.BytesIO(a['sequence_epitope_conservation_summary.tsv']),sep='\t')
    assert len(wide) == 1
    assert wide.full_length_identity_pct.iloc[0] == 100
    assert math.isnan(wide.mature_chain_identity_pct.iloc[0])
    for field in ['full_length_similarity_pct','length_ratio_dog_to_human','mature_chain_similarity_pct','interpro_domain_jaccard','delta_pI','mw_ratio','win15_frac_ge80','win15_frac_ge90','max_contiguous_identical_aa','win15_min_identity','win15_median_identity','epitope_region_identity_pct','surface_region_identity_pct','surface_vs_global_delta']:
        assert field in wide
    protocol=json.loads(a['sequence_audit_protocol.json'])
    assert protocol['alignment']['open'] == -10


def test_surface_keeps_single_positive_centers_without_seven_run_filter():
    seq='IARYYQIIQQDFIMTMATKMFK'
    p=m.profiles(seq)
    expected=set(np.flatnonzero((p['parker_z'] > 0) & (p['emini_z'] > 0)))
    selected={i for start,end in p['surface_segments'] for i in range(start,end+1)}
    assert selected == expected
    assert (11,11) in p['surface_segments']
    assert all(3 <= i < len(seq)-3 for i in selected)


def test_sequence_manifest_disagreement_prevents_alignment():
    assert m.chain_sequence(dict(sequence='ACDEFG',sequence_sha256='incorrect'),'FULL_LENGTH')[1] == 'SEQUENCE_SHA256_MISMATCH'
    assert m.chain_sequence(dict(sequence='ACDEFG',length='7'),'FULL_LENGTH')[1] == 'SEQUENCE_LENGTH_MISMATCH'


def test_explicit_primary_selection_not_maximum_identity(tmp_path):
    rows=[dict(pair_id='PAIR',target_label='TARGET',taxon='9606',protein_accession='H_CANON',sequence_role='CANONICAL_UNIPROT',sequence='ACDEFGHIKLMNPQRSTVWY',is_primary_for_analysis='FALSE'),
          dict(pair_id='PAIR',target_label='TARGET',taxon='9606',protein_accession='H_PRESET_PRIMARY',sequence_role='REFSEQ_CROSSREFERENCED_ALTERNATE',sequence='ACDEFGHIKLMNAAAAAVWY',is_primary_for_analysis='TRUE'),
          dict(pair_id='PAIR',target_label='TARGET',taxon='9615',protein_accession='DOG',sequence_role='CANONICAL_UNIPROT',sequence='ACDEFGHIKLMNPQRSTVWY',is_primary_for_analysis='TRUE')]
    path=tmp_path/'primary.tsv';pd.DataFrame(rows).to_csv(path,sep='\t',index=False)
    import io
    out=pd.read_csv(io.BytesIO(m.replay(path)['sequence_epitope_conservation.tsv']),sep='\t')
    full=out[out.comparison_track.eq('FULL_LENGTH')]
    main=full[full.primary_sequence_comparison]
    assert main.human_accession.tolist() == ['H_PRESET_PRIMARY']
    assert main.identity_percent.iloc[0] < full.identity_percent.max()


def test_every_scale_value_matches_independent_cached_official_html():
    from lxml import html
    import hashlib
    root=Path(__file__).resolve().parents[1]
    source=root/'data/raw/gate2/scales/iedb_bcell_sequence.html'
    receipt=json.loads(source.with_suffix('.receipt.json').read_text())
    assert receipt['url'] == m.SOURCE and receipt['status'] == 200
    assert hashlib.sha256(source.read_bytes()).hexdigest() == receipt['sha256']
    doc=html.fromstring(source.read_bytes())
    for label,implemented in [('Kolaskar',m.KT),('Parker',m.PARKER),('Emini',m.EMINI)]:
        table=doc.xpath(f"//p[contains(string(.), 'Scale: Amino acid propensity values for {label}')]/following::table[1]")[0]
        keys=[cell.text_content().strip() for cell in table.xpath('./thead/tr/th')]
        values=[float(cell.text_content().strip().replace('−','-')) for cell in table.xpath('./tbody/tr/td')]
        assert len(keys) == len(values) == 20
        assert implemented == dict(zip(keys,values)),label


def test_affine_gap_score_and_positive_substitution_definition():
    seq='ACDEFGHIKLMNPQRSTVWY'
    h,d,score=m.global_alignment(seq,seq[:9]+'WWWW'+seq[9:])
    self_score=sum(float(m.MATRIX[a,a]) for a in seq)
    assert score == self_score-10-3*.5
    assert h.count('-') == 4 and d.count('-') == 0
    x=m.alignment_metrics('IL','LL')
    assert x['identity_percent'] == 50
    assert x['positives_percent'] == 100


def test_explicit_fragment_status_not_negated_substring():
    assert not m.is_fragment('NOT_MARKED_FRAGMENT')
    assert not m.is_fragment('REFSEQ_NOT_MARKED_PARTIAL')
    assert not m.is_fragment('')
    assert m.is_fragment('FRAGMENT') and m.is_fragment('REFSEQ_MARKED_PARTIAL')


def test_precomputed_projection_columns_does_not_change_result():
    h,d='ACDEFGH-IKLMNPQR','ACDEFGHWIKLMNPQR'
    assert m.projected_window(h,d,1) == m.projected_window(h,d,1,human_columns=m.reference_columns(h))
