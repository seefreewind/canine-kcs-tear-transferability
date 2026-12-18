"""Offline sequence and scale-based candidate-region audit; predictions are not assay epitopes."""
from pathlib import Path
from itertools import product
from functools import lru_cache
import hashlib
import json
import math
import numpy as np
import pandas as pd
import Bio
from Bio.Align import PairwiseAligner, substitution_matrices
from Bio.SeqUtils.ProtParam import ProteinAnalysis

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/processed/gate2'
AA = 'ACDEFGHIKLMNPQRSTVWY'
KT = dict(zip(AA, [1.064,1.412,.866,.851,1.091,.874,1.105,1.152,.93,1.25,.826,.776,1.064,1.015,.873,1.012,.909,1.383,.893,1.161]))
PARKER = dict(zip(AA, [2.1,1.4,10,7.8,-9.2,5.7,2.1,-8,5.7,-9.2,-4.2,7,2.1,6,4.2,6.5,5.2,-3.7,-10,-1.9]))
EMINI = dict(zip(AA, [.49,.26,.81,.84,.42,.48,.66,.34,.97,.4,.48,.78,.75,.84,.95,.65,.7,.36,.51,.76]))
MATRIX = substitution_matrices.load('BLOSUM62')
SOURCE = 'https://nextgen-tools.iedb.org/docs/tools/bcell_sequence/index.html'


def truth(x):
    return str(x).lower() in {'true','1','yes'}


def is_fragment(status):
    # Positive ontology only: absence of a fragment mark is not a fragment.
    return str(status).upper() in {'FRAGMENT','PARTIAL','MARKED_FRAGMENT','FRAGMENT_ANNOTATED','REFSEQ_MARKED_PARTIAL','REFSEQ_PARTIAL','PARTIAL_PROTEIN','PROTEIN_FRAGMENT','INCOMPLETE_SEQUENCE'}


def valid_sequence(seq):
    return bool(seq) and set(seq) <= set(AA)


def zscores(values):
    values = np.asarray(values, dtype=float)
    result = np.full(len(values), np.nan)
    good = np.isfinite(values)
    if good.any():
        sd = values[good].std(ddof=0)
        result[good] = (values[good]-values[good].mean()) / sd if sd > 1e-12 else 0.0
    return result


def runs(mask, minimum=7):
    """Return 0-based inclusive center-position runs, without extending to window edges."""
    result, start = [], None
    for i, value in enumerate(list(mask) + [False]):
        if value and start is None:
            start = i
        if not value and start is not None:
            if i-start >= minimum:
                result.append((start, i-1))
            start = None
    return result


@lru_cache(maxsize=2048)
def profiles(seq):
    if not valid_sequence(seq):
        raise ValueError('Profiles require a nonempty standard-20-aa sequence')
    n = len(seq)
    kt, parker, emini = (np.full(n, np.nan) for _ in range(3))
    for i in range(3, n-3):
        window = seq[i-3:i+4]
        kt[i] = np.mean([KT[a] for a in window])
        parker[i] = np.mean([PARKER[a] for a in window])
        emini[i] = math.prod(EMINI[a] for a in window) / .37**7
    threshold = np.mean([KT[a] for a in seq])
    pz, ez = zscores(parker), zscores(emini)
    return {'kt':kt, 'parker':parker, 'emini':emini, 'parker_z':pz, 'emini_z':ez,
            'kt_threshold':float(threshold), 'kt_segments':runs(kt > threshold + 1e-12),
            'surface_segments':runs((pz > 0) & (ez > 0), minimum=1)}


@lru_cache(maxsize=4096)
def global_alignment(human, dog):
    if not valid_sequence(human) or not valid_sequence(dog):
        raise ValueError('Alignment requires nonempty standard-20-aa sequences')
    aligner = PairwiseAligner()
    aligner.mode = 'global'
    aligner.substitution_matrix = MATRIX
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -.5
    aln = aligner.align(human, dog)[0]
    return str(aln[0]), str(aln[1]), float(aln.score)


def alignment_metrics(human_aligned, dog_aligned):
    assert len(human_aligned) == len(dog_aligned) and human_aligned
    n = len(human_aligned)
    identity = sum(a == b and a != '-' for a,b in zip(human_aligned,dog_aligned))
    positives = sum(a != '-' and b != '-' and MATRIX[a,b] > 0 for a,b in zip(human_aligned,dog_aligned))
    gaps = sum(a == '-' or b == '-' for a,b in zip(human_aligned,dog_aligned))
    longest = current = 0
    for a,b in zip(human_aligned,dog_aligned):
        current = current+1 if a == b and a != '-' else 0
        longest = max(longest,current)
    return dict(alignment_columns=n, identical_columns=identity, positive_columns=positives,max_contiguous_identical_aa=longest,
                gap_columns=gaps, identity_percent=100*identity/n, positives_percent=100*positives/n,
                gaps_percent=100*gaps/n)


def reference_columns(human_aligned):
    return [i for i,a in enumerate(human_aligned) if a != '-']


def projected_window(human_aligned, dog_aligned, start, length=15, human_columns=None):
    """1-based reference window; dog insertions penalized in primary span denominator."""
    cols = (human_columns if human_columns is not None else reference_columns(human_aligned))[start-1:start-1+length]
    if len(cols) != length:
        raise ValueError('Reference window outside sequence')
    h, d = human_aligned[cols[0]:cols[-1]+1], dog_aligned[cols[0]:cols[-1]+1]
    identical = sum(a == b and a != '-' for a,b in zip(h,d))
    return dict(human_start=start, human_end=start+length-1, reference_length=length,
                span_alignment_columns=len(h), span_identity_percent=100*identical/len(h),
                reference_identity_percent=100*identical/length,
                dog_insertions=sum(a == '-' for a in h), dog_deletions=sum(b == '-' for b in d),
                human_window_aligned=h, dog_window_aligned=d, valid_window=True,
                identity_percent=100*identical/len(h))


def region_projection(human_aligned, dog_aligned, regions):
    cols = reference_columns(human_aligned)
    indices = sorted({j for start,end in regions for j in range(start,end+1)})
    if not indices:
        return dict(candidate_residues=0, candidate_identity_percent=np.nan, candidate_positives_percent=np.nan,
                    candidate_dog_gap_count=0, candidate_status='NO_PREDICTED_REGION')
    pairs = [(human_aligned[cols[j]], dog_aligned[cols[j]]) for j in indices]
    return dict(candidate_residues=len(indices),
                candidate_identity_percent=100*sum(a == b for a,b in pairs)/len(indices),
                candidate_positives_percent=100*sum(b != '-' and MATRIX[a,b] > 0 for a,b in pairs)/len(indices),
                candidate_dog_gap_count=sum(b == '-' for _,b in pairs), candidate_status='EVALUABLE')


def domain_jaccard(human_ids, dog_ids, human_status, dog_status):
    """Unknown and empty-domain union are not zero similarity."""
    known = lambda s: str(s).upper() in {'KNOWN','AVAILABLE','VERIFIED','COMPLETE','SUCCESS','ANNOTATED','PRESENT','RETRIEVED','OK','KNOWN_EMPTY','INTERPRO_COORDINATES_AVAILABLE','INTERPRO_IDS_ONLY_COORDINATES_UNAVAILABLE'}
    h,d = set(human_ids),set(dog_ids)
    if not known(human_status) or not known(dog_status):
        return np.nan, 'UNKNOWN_DOMAIN_ANNOTATION'
    if not h | d:
        return np.nan, 'BOTH_KNOWN_EMPTY_NO_JACCARD_DENOMINATOR'
    return len(h & d)/len(h | d), 'EVALUABLE'


def chain_sequence(row, track):
    seq = str(row.get('sequence','')).strip().upper()
    if not valid_sequence(seq):
        return '', 'MISSING_SEQUENCE' if not seq else 'NONSTANDARD_RESIDUES', 0
    expected_hash = str(row.get('sequence_sha256','')).strip()
    if expected_hash and hashlib.sha256(seq.encode()).hexdigest() != expected_hash:
        return '', 'SEQUENCE_SHA256_MISMATCH', 0
    if str(row.get('length','')).strip():
        try:
            if int(float(row['length'])) != len(seq):
                return '', 'SEQUENCE_LENGTH_MISMATCH', 0
        except (ValueError, TypeError):
            return '', 'INVALID_REPORTED_SEQUENCE_LENGTH', 0
    if track == 'FULL_LENGTH':
        return seq, 'EVALUABLE', 0
    status = str(row.get('signal_status','')).upper()
    # Explicit absence is evidence; a blank signal feature is not proof of no signal.
    if status == 'VERIFIED_NO_SIGNAL_PEPTIDE' and row.get('feature_evidence_path',''):
        return seq, 'EVALUABLE_VERIFIED_NO_SIGNAL', 0
    try:
        start, end = int(float(row.get('signal_start',''))), int(float(row.get('signal_end','')))
    except (ValueError, TypeError):
        return '', 'UNKNOWN_SIGNAL_CLEAVAGE', 0
    if status not in {'SIGNAL_ANNOTATED_EXACT','VERIFIED','EXACT','SIGNAL_ANNOTATED_EXACT_REFSEQ'} or start != 1 or not 0 < end < len(seq):
        return '', 'UNKNOWN_OR_INVALID_SIGNAL_CLEAVAGE', 0
    return seq[end:], 'EVALUABLE_SIGNAL_REMOVED', end


def _json_list(value):
    try:
        result = json.loads(value or '[]')
        return result if isinstance(result,list) else []
    except (ValueError,TypeError):
        return []


def _tsv(rows, columns=None):
    frame = pd.DataFrame(rows, columns=columns)
    return frame.to_csv(sep='\t', index=False, na_rep='NA', float_format='%.10g', lineterminator='\n').encode()


def wide_summary(summaries):
    """One accession-role combination row; mature features stay NA when boundary unknown."""
    groups = {}
    for r in summaries:
        key = tuple(r.get(k,'') for k in ['pair_id','human_accession','dog_accession','sequence_role'])
        groups.setdefault(key,{})[r['comparison_track']] = r
    result = []
    for _, tracks in groups.items():
        full, mature = tracks.get('FULL_LENGTH',{}), tracks.get('MATURE_SECRETED_PRECURSOR',{})
        meta = full or mature
        row = {k:meta.get(k,'') for k in ['pair_id','target_label','panel_label','candidate_group','relation_type','formal_ortholog_pair','primary_sequence_comparison','human_accession','dog_accession','sequence_role','reference_taxon','comparison_taxon','human_sequence_role','dog_sequence_role','human_protein_completeness','dog_protein_completeness','fragment_or_partial_sequence','canine_name_relationship','alias_gene_link_evidence_json']}
        row.update(full_length_status=full.get('comparison_status','NOT_EVALUABLE'),mature_chain_status=mature.get('comparison_status','NOT_EVALUABLE'),
                   mature_boundary_evaluable=mature.get('mature_boundary_evaluable',False),
                   human_mature_sequence_status=mature.get('human_sequence_status','UNKNOWN'),dog_mature_sequence_status=mature.get('dog_sequence_status','UNKNOWN'),
                   full_length_identity_pct=full.get('identity_percent',np.nan),full_length_similarity_pct=full.get('positives_percent',np.nan),
                   full_length_gap_pct=full.get('gaps_percent',np.nan),
                   length_ratio_dog_to_human=full.get('dog_length',np.nan)/full.get('human_length',np.nan),
                   mature_chain_identity_pct=mature.get('identity_percent',np.nan),mature_chain_similarity_pct=mature.get('positives_percent',np.nan),
                   interpro_domain_jaccard=full.get('domain_jaccard',np.nan),interpro_domain_status=full.get('domain_status','UNKNOWN'),
                   delta_pI=mature.get('pI_difference_dog_minus_human',np.nan),
                   mw_ratio=mature.get('dog_molecular_weight_da',np.nan)/mature.get('human_molecular_weight_da',np.nan),
                   full_length_delta_pI=full.get('pI_difference_dog_minus_human',np.nan),
                   full_length_mw_ratio=full.get('dog_molecular_weight_da',np.nan)/full.get('human_molecular_weight_da',np.nan),
                   win15_frac_ge80=mature.get('win15_frac_ge80',np.nan),win15_frac_ge90=mature.get('win15_frac_ge90',np.nan),
                   max_contiguous_identical_aa=mature.get('max_contiguous_identical_aa',np.nan),
                   full_length_max_contiguous_identical_aa=full.get('max_contiguous_identical_aa',np.nan),
                   win15_min_identity=mature.get('win15_min_identity',np.nan),win15_median_identity=mature.get('win15_median_identity',np.nan),
                   epitope_region_identity_pct=mature.get('kt_candidate_identity_percent',np.nan),
                   surface_region_identity_pct=mature.get('surface_candidate_identity_percent',np.nan),
                   surface_vs_global_delta=mature.get('surface_candidate_identity_percent',np.nan)-mature.get('identity_percent',np.nan),
                   metric_track='MATURE_SECRETED_PRECURSOR_EXCEPT_EXPLICIT_FULL_LENGTH_COLUMNS')
        result.append(row)
    return result


def replay(input_path=None):
    """Pure deterministic filename→bytes rendering; no network or writes."""
    input_path = Path(input_path or OUT/'target_panel_sequences.tsv')
    frame = pd.read_csv(input_path,sep='\t',dtype=str,keep_default_na=False)
    summaries, segments, windows, rawprofiles = [],[],[],[]
    rendered_profiles = set()
    for pair_id, group in frame.groupby('pair_id',sort=True):
        h = group[group.sequence_side.eq('left')] if 'sequence_side' in group else group[group.taxon.astype(str).eq('9606')]
        d = group[group.sequence_side.eq('right')] if 'sequence_side' in group else group[group.taxon.astype(str).eq('9615')]
        # Each explicit source accession/role is retained, never silently collapse isoforms.
        h = h.drop_duplicates(['protein_accession','sequence_role','sequence'])
        d = d.drop_duplicates(['protein_accession','sequence_role','sequence'])
        for side, side_frame in [('left',h),('right',d)]:
            selected = side_frame[side_frame.is_primary_for_analysis.map(truth)] if 'is_primary_for_analysis' in side_frame else side_frame[side_frame.sequence_role.eq('CANONICAL_UNIPROT')]
            if len(selected) > 1:
                raise ValueError(f'{pair_id}: multiple canonical primary rows for {side}; explicit provider resolution required')
        combos = list(product(h.to_dict('records'),d.to_dict('records')))
        if not combos:
            representative = group.iloc[0].to_dict()
            for track in ['FULL_LENGTH','MATURE_SECRETED_PRECURSOR']:
                summaries.append(dict(pair_id=pair_id,target_label=representative.get('target_label',''),comparison_track=track,comparison_status='MISSING_SPECIES_SEQUENCE'))
        for hr,dr in combos:
            for track in ['FULL_LENGTH','MATURE_SECRETED_PRECURSOR']:
                hs,hstatus,hoff = chain_sequence(hr,track)
                ds,dstatus,doff = chain_sequence(dr,track)
                meta = dict(pair_id=pair_id,target_label=hr.get('target_label',''),panel_label=hr.get('panel_label',''),
                            candidate_group=hr.get('candidate_group',''),relation_type=hr.get('relation_type',''),
                            human_gene_symbol=hr.get('human_gene_symbol',hr.get('target_label','')),
                            formal_ortholog_pair=hr.get('relation_type','') in {'ortholog_one2one','ortholog_one2many','ortholog_many2many','NCBI_Ortholog_cardinality_unspecified'},
                            pair_purpose=hr.get('pair_purpose',''),evidence_tier=hr.get('evidence_tier',''),
                            canine_name_relationship=hr.get('canine_name_relationship',dr.get('canine_name_relationship','')),
                            alias_gene_link_evidence_json=hr.get('alias_gene_link_evidence_json',dr.get('alias_gene_link_evidence_json','')),
                            reference_taxon=hr.get('taxon',''),comparison_taxon=dr.get('taxon',''),
                            mature_boundary_evaluable=track == 'MATURE_SECRETED_PRECURSOR' and bool(hs and ds),
                            human_mature_status=hr.get('mature_status',''),dog_mature_status=dr.get('mature_status',''),
                            human_signal_status=hr.get('signal_status',''),dog_signal_status=dr.get('signal_status',''),
                            human_interpro_status=hr.get('interpro_status',''),dog_interpro_status=dr.get('interpro_status',''),
                            human_accession=hr.get('protein_accession',''),dog_accession=dr.get('protein_accession',''),
                            human_sequence_role=hr.get('sequence_role',''),dog_sequence_role=dr.get('sequence_role',''),
                            primary_sequence_comparison=(truth(hr.get('is_primary_for_analysis')) and truth(dr.get('is_primary_for_analysis'))) if 'is_primary_for_analysis' in frame.columns else (hr.get('sequence_role','') == 'CANONICAL_UNIPROT' and dr.get('sequence_role','') == 'CANONICAL_UNIPROT'),
                            human_primary_selection_rule=hr.get('primary_selection_rule',hr.get('selection_rule','')),dog_primary_selection_rule=dr.get('primary_selection_rule',dr.get('selection_rule','')),
                            human_annotation_source_relation=hr.get('annotation_source_relation',''),dog_annotation_source_relation=dr.get('annotation_source_relation',''),
                            human_accession_version=hr.get('accession_version',''),dog_accession_version=dr.get('accession_version',''),
                            human_sequence_sha256=hr.get('sequence_sha256',''),dog_sequence_sha256=dr.get('sequence_sha256',''),
                            human_protein_completeness=hr.get('protein_completeness',''),dog_protein_completeness=dr.get('protein_completeness',''),
                            fragment_or_partial_sequence=any(is_fragment(r.get('protein_completeness','')) for r in [hr,dr]),
                            sequence_role=hr.get('sequence_role','')+'__'+dr.get('sequence_role',''),comparison_track=track,
                            human_sequence_status=hstatus,dog_sequence_status=dstatus,human_full_offset=hoff,dog_full_offset=doff,
                            human_sequence_evidence_path=hr.get('sequence_evidence_path',''),dog_sequence_evidence_path=dr.get('sequence_evidence_path',''),
                            human_feature_evidence_path=hr.get('feature_evidence_path',''),dog_feature_evidence_path=dr.get('feature_evidence_path',''),
                            mature_processing_warning='SIGNAL_REMOVED_PRECURSOR_NOT_ALL_PROTEOLYTIC_ACTIVE_CHAINS' if track != 'FULL_LENGTH' else '',
                            critical_residues_status='NOT_ASSESSED_NO_EXPERIMENTAL_EPITOPE_OR_FUNCTIONAL_RESIDUE_MODEL')
                row = dict(meta,comparison_status='EVALUABLE' if hs and ds else 'NOT_EVALUABLE')
                jac,jstatus = domain_jaccard(_json_list(hr.get('interpro_ids_json','[]')),_json_list(dr.get('interpro_ids_json','[]')),hr.get('interpro_status',''),dr.get('interpro_status',''))
                row.update(domain_jaccard=jac,domain_status=jstatus,human_domain_evidence_path=hr.get('domain_evidence_path',''),dog_domain_evidence_path=dr.get('domain_evidence_path',''))
                for species,seq in [('human',hs),('dog',ds)]:
                    if seq:
                        pa = ProteinAnalysis(seq)
                        row[species+'_pI'] = pa.isoelectric_point()
                        row[species+'_molecular_weight_da'] = pa.molecular_weight()
                if hs and ds:
                    ha,da,score = global_alignment(hs,ds)
                    row.update(alignment_metrics(ha,da),alignment_score=score,human_length=len(hs),dog_length=len(ds),human_aligned=ha,dog_aligned=da)
                    row['pI_difference_dog_minus_human'] = row['dog_pI']-row['human_pI']
                    row['molecular_weight_difference_dog_minus_human_da'] = row['dog_molecular_weight_da']-row['human_molecular_weight_da']
                    hp = profiles(hs)
                    dog_positions = np.cumsum([a != '-' for a in da])
                    human_columns = reference_columns(ha)
                    for species,seq in [('human',hs),('dog',ds)]:
                        p = hp if species == 'human' else profiles(seq)
                        source_row = hr if species == 'human' else dr
                        profile_id = hashlib.sha256((source_row.get('protein_accession','')+'|'+track+'|'+seq).encode()).hexdigest()
                        row[species+'_profile_id'] = profile_id
                        if profile_id not in rendered_profiles:
                            rendered_profiles.add(profile_id)
                            for i,a in enumerate(seq):
                                rawprofiles.append(dict(profile_id=profile_id,protein_accession=source_row.get('protein_accession',''),taxon=source_row.get('taxon',''),comparison_track=track,position=i+1,residue=a,kt_raw_residue=KT[a],kt7=p['kt'][i],kt_chain_threshold=p['kt_threshold'],parker7=p['parker'][i],emini7=p['emini'][i],parker7_z=p['parker_z'][i],emini7_z=p['emini_z'][i]))
                    for method,key in [('KT7','kt_segments'),('PARKER_EMINI7_JOINT','surface_segments')]:
                        result = region_projection(ha,da,hp[key])
                        prefix = 'kt_' if method == 'KT7' else 'surface_'
                        row.update({prefix+k:v for k,v in result.items()})
                        for start,end in hp[key]:
                            seg = region_projection(ha,da,[(start,end)])
                            projection = projected_window(ha,da,start+1,end-start+1,human_columns)
                            first_col,last_col = human_columns[start],human_columns[end]
                            dog_coordinates = [int(dog_positions[j]) for j in range(first_col,last_col+1) if da[j] != '-']
                            segments.append(dict(meta,method=method,human_start=start+1,human_end=end+1,human_full_start=start+hoff+1,human_full_end=end+hoff+1,human_candidate_sequence=hs[start:end+1],
                                                 dog_projected_start=min(dog_coordinates) if dog_coordinates else np.nan,
                                                 dog_projected_end=max(dog_coordinates) if dog_coordinates else np.nan,
                                                 dog_full_start=min(dog_coordinates)+doff if dog_coordinates else np.nan,
                                                 dog_full_end=max(dog_coordinates)+doff if dog_coordinates else np.nan,
                                                 human_candidate_aligned=projection['human_window_aligned'],dog_candidate_aligned=projection['dog_window_aligned'],
                                                 span_identity_percent=projection['span_identity_percent'],**seg))
                    ws = [projected_window(ha,da,start,human_columns=human_columns) for start in range(1,len(hs)-15+2)]
                    for w in ws:
                        windows.append(dict(pair_id=pair_id,human_accession=meta['human_accession'],dog_accession=meta['dog_accession'],sequence_role=meta['sequence_role'],comparison_track=track,**w))
                    row['n_valid_15mer_windows'] = len(ws)
                    row['win15_frac_ge90'] = np.mean([w['span_identity_percent'] >= 90 for w in ws]) if ws else np.nan
                    row['win15_min_identity'] = min(w['span_identity_percent'] for w in ws) if ws else np.nan
                    row['win15_median_identity'] = np.median([w['span_identity_percent'] for w in ws]) if ws else np.nan
                    row['win15_frac_ge80'] = np.mean([w['span_identity_percent'] >= 80 for w in ws]) if ws else np.nan
                    row['win15_reference_frac_ge80'] = np.mean([w['reference_identity_percent'] >= 80 for w in ws]) if ws else np.nan
                    row['mature_identity_percent'] = row['identity_percent'] if track == 'MATURE_SECRETED_PRECURSOR' else np.nan
                summaries.append(row)
    protocol = dict(biopython_version=Bio.__version__,input_sha256=hashlib.sha256(input_path.read_bytes()).hexdigest(),
        alignment=dict(mode='global',matrix='BLOSUM62',open=-10,extend=-.5,terminal_penalties='same_as_internal',tie_policy='first_alignment_in_Biopython_deterministic_enumeration',identity_denominator='all_alignment_columns_including_terminal_and_internal_gaps',positives='BLOSUM62 > 0, all alignment columns denominator'),
        primary_selection_rules=sorted(set(frame.get('primary_selection_rule',pd.Series(dtype=str)).astype(str))),
        sequence_selection='Retain every explicit pair left/right accession-role Cartesian combination; primary_sequence_comparison follows explicit provider is_primary_for_analysis when present (provider selection rules are recorded separately; never sequence similarity); fallback canonical UniProt only for legacy input; alternates remain separate, no maximum-identity selection.',
        mature_definition='Remove verified N-terminal Signal peptide only; secreted precursor, not subsequent multi-chain cleavage products. Unknown cleavage means mature NA.',
        scales=dict(source=SOURCE,source_snapshot_path='data/raw/gate2/scales/iedb_bcell_sequence.html',source_snapshot_sha256=hashlib.sha256((ROOT/'data/raw/gate2/scales/iedb_bcell_sequence.html').read_bytes()).hexdigest(),KT=KT,Parker=PARKER,Emini=EMINI,source_accessed='2026-12-16',window=7,center='4th residue, full windows only',kt_threshold='arithmetic mean of original per-residue KT values over entire analyzed chain',kt_regions='KT7 strictly above chain threshold at >=7 consecutive valid center positions',surface_regions='All Parker7 z>0 AND Emini7 z>0 valid center positions; contiguous positive centers grouped, minimum run length 1; no window-edge extension',emini_adaptation='product of official fractional Emini residue propensities / 0.37^7; original Emini window is 6; 7 is project adaptation',z_definition='within each analyzed chain finite-window arithmetic mean and population SD; SD0 gives z0, no region'),
        properties='Biopython ProteinAnalysis theoretical pI and average molecular weight (Da), unmodified amino-acid chain; no glycans, disulfide oxidation, PTMs, oligomers or bound ligands modeled.',
        reference_axis='Left/reference is human except explicitly CANINE_INTERNAL_FAMILY_COMPARISON dog-to-dog; reference_taxon and comparison_taxon are explicit. Internal family is not formal orthology.',
        candidate_conservation='Human candidate center residues denominator, dog deletion/gap counts mismatch. Dog insertions are not human residues; separately penalized in 15mer span metric.',
        windows15='All human 15mers projected onto global alignment; primary denominator all columns between first and last human residues, includes dog insertions and deletions as mismatches; reference15 identity separate sensitivity. >=80 identity cutoff fixed.',
        missing='NA, never 0. No predicted region gives NA conservation. Missing/ambiguous amino acids are not imputed. Empty InterPro union gives NA, unknown status gives NA.',
        interpretation='Scale-based candidate regions are screening proxies, not experimentally mapped or commercial-antibody epitopes; glycosylation, structure and antibody cross-reactivity not established.')
    return {'sequence_epitope_conservation.tsv':_tsv(summaries),
            'sequence_epitope_conservation_summary.tsv':_tsv(wide_summary(summaries)),
            'predicted_epitope_segments.tsv':_tsv(segments, None if segments else ['pair_id','comparison_track','method','human_start','human_end','candidate_identity_percent']),
            'sliding_15mer_conservation.tsv':_tsv(windows, None if windows else ['pair_id','comparison_track','human_start','span_identity_percent','reference_identity_percent','valid_window']),
            'sequence_property_profiles.tsv':_tsv(rawprofiles),
            'sequence_audit_protocol.json':(json.dumps(protocol,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()}


def main():
    result = replay()
    repeated = replay()
    assert result == repeated, 'Non-deterministic sequence audit replay'
    OUT.mkdir(parents=True,exist_ok=True)
    for name,data in result.items():
        (OUT/name).write_bytes(data)
    receipt = dict(replay_identical=True, outputs={name:hashlib.sha256(data).hexdigest() for name,data in result.items()})
    (OUT/'sequence_audit_replay_receipt.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
    print(json.dumps(receipt,sort_keys=True))

if __name__ == '__main__':
    main()
