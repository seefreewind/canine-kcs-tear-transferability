#!/usr/bin/env python3
"""Auditable annotation compartments and conditional concentration/STT decoupling.

All writes are confined to data/processed/gate1. No gene-name compartment lists.
"""
from __future__ import annotations
import argparse, csv, hashlib, json, math, re
from pathlib import Path
from collections import defaultdict
from scipy.stats import fisher_exact

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/processed/gate1'


def _nonnegative(value, name):
    value=float(value)
    if not math.isfinite(value) or value < 0:
        raise ValueError(f'{name} must be finite and nonnegative')
    return value


def flux_ratio(fold_fraction, total_ratio):
    """Conditional relative fraction fold × total-protein scale, not measured flux.

    A zero fraction or total scale gives zero; negative/nonfinite inputs fail.
    A spot-volume direction alone does not supply fold_fraction.
    """
    return _nonnegative(fold_fraction,'fold_fraction') * _nonnegative(total_ratio,'total_ratio')


def critical_fraction_fold(total_ratio):
    """Fraction fold needed for equality at a given total scale; zero -> infinity."""
    total_ratio=_nonnegative(total_ratio,'total_ratio')
    return 1.0/total_ratio if total_ratio else math.inf


def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for b in iter(lambda:f.read(1024*1024), b''):h.update(b)
    return h.hexdigest()


def read_tsv(path):
    with Path(path).open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))


def bh_adjust(pvalues):
    n=len(pvalues); order=sorted(range(n),key=lambda i:pvalues[i]); result=[None]*n; last=1.0
    for rank in range(n,0,-1):
        i=order[rank-1];last=min(last,pvalues[i]*n/rank);result[i]=last
    return result


# Explicit textual mention is evidence of annotated association, never proof of origin.
# Plasma membrane / plasma cells are explicitly excluded by the plasma regex.
RULES={
    'Plasma':r'\b(?:blood\s+plasma|serum|plasma(?!\s+(?:membrane|cell|cells|membranes)\b))\b',
    'Lacrimal':r'\b(?:lacrimal|lachrymal|lachrimal|tear|tears|tear[- ]film)\b',
    'Ocular':r'\b(?:ocular|cornea|corneal|conjunctiva|conjunctival|meibomian|eye|eyes|retina|retinal|lens|lenses)\b',
}
PRIORITY=['Lacrimal','Ocular','Plasma','Other']


def annotation_fields(entry, entry_index):
    base=f'$.all_current_entries[{entry_index}]'
    for i,c in enumerate(entry.get('comments',[])):
        typ=c.get('commentType')
        if typ not in ['SUBCELLULAR LOCATION','TISSUE SPECIFICITY']:continue
        cb=f'{base}.comments[{i}]'
        for j,t in enumerate(c.get('texts',[])):
            if t.get('value'):yield typ,f'{cb}.texts[{j}].value',t['value']
        for j,t in enumerate(c.get('note',{}).get('texts',[])):
            if t.get('value'):yield typ,f'{cb}.note.texts[{j}].value',t['value']
        for j,s in enumerate(c.get('subcellularLocations',[])):
            for k in ['location','topology','orientation']:
                if s.get(k,{}).get('value'):yield typ,f'{cb}.subcellularLocations[{j}].{k}.value',s[k]['value']
    for i,k in enumerate(entry.get('keywords',[])):
        if k.get('name'):yield 'KEYWORD',f'{base}.keywords[{i}].name',k['name']


def classify_entry(entry, entry_index=0):
    """Return multi-label textual associations and source-field receipts."""
    labels=set(); evidence=[]; rejected=[]
    for typ,path,text in annotation_fields(entry,entry_index):
        hits=[]
        for label,pattern in RULES.items():
            for m in re.finditer(pattern,text,re.I):
                # Keep exclusion auditable; do not turn a negated mention into evidence.
                prefix=re.split(r'[.;]',text[:m.start()])[-1][-90:]
                if re.search(r'\b(?:not|absent|undetectable|no expression|not detected)\b[^.;]*$',prefix,re.I):
                    rejected.append({'label':label,'jsonpath':path,'source_text':text,'matched_text':m.group(),'reason':'NEGATED_OR_AMBIGUOUS_MENTION'})
                else:labels.add(label);hits.append({'label':label,'matched_text':m.group(),'span':[m.start(),m.end()]})
        evidence.append({'field_type':typ,'jsonpath':path,'source_text':text,'matches':hits})
    if not labels:labels={'Other'}
    primary=next(x for x in PRIORITY if x in labels)
    return sorted(labels),primary,evidence,rejected


def compartment_test(directions, target_label, focal_direction):
    """Fisher compares only explicitly reported, unambiguous UP/DOWN genes.

    directions: {gene: {'direction': 'UP'|'DOWN', 'labels': [...]}}.
    Rows: focal direction, opposite direction. Columns: target label yes/no.
    Other/annotation-missing entries are not positive target labels and are
    retained in the denominator, with annotation coverage separately reported.
    """
    opposite='DOWN' if focal_direction=='UP' else 'UP'
    sets={d:[v for v in directions.values() if v['direction']==d] for d in ['UP','DOWN']}
    a=sum(target_label in v['labels'] for v in sets[focal_direction]); b=len(sets[focal_direction])-a
    c=sum(target_label in v['labels'] for v in sets[opposite]); d=len(sets[opposite])-c
    result={'target_compartment':target_label,'focal_direction':focal_direction,'opposite_direction':opposite,
        'focal_n':a+b,'focal_label_n':a,'focal_ratio':a/(a+b) if a+b else None,
        'opposite_n':c+d,'opposite_label_n':c,'table_2x2':[[a,b],[c,d]],
        'row_order':[focal_direction,opposite],'column_order':['has_target_annotation','no_target_annotation'],
        'alternative':'greater','odds_ratio':None,'p_value':None,'q_value':None,'test_status':None}
    if not a+b or not c+d:result['test_status']='NA_ONE_DIRECTION_OR_EMPTY_TABLE'
    elif not a+c or not b+d:result['test_status']='NA_NO_COMPARTMENT_VARIATION'
    else:
        res=fisher_exact([[a,b],[c,d]],alternative='greater');odds=float(res.statistic)
        result.update(odds_ratio=odds if math.isfinite(odds) else None,odds_ratio_display=str(odds),p_value=float(res.pvalue),test_status='TESTED_REPORTED_DIRECTION_BACKGROUND')
    return result


def truth(x):return str(x).lower()=='true'


def resolve_annotations(rows, cache_path):
    cache=json.loads(cache_path.read_text()); entries={}; idx={}
    for i,e in enumerate(cache['all_current_entries']):
        entries[e['primaryAccession']]=e;idx[e['primaryAccession']]=i
    source_sha=sha(cache_path); result=[]
    extra_path=OUT/'api_cache/uniprot_A0A5F4C7V2.json'
    extra=json.loads(extra_path.read_text()) if extra_path.exists() else {}
    extra_entry=extra.get('body') if extra.get('status')==200 and isinstance(extra.get('body'),dict) else None
    supplemental={}
    for sp in sorted((OUT/'source_conflict_query_cache').glob('*.json')):
        if sp.name.startswith('.'):continue
        sd=json.loads(sp.read_text())
        if not sd.get('ok') or 'rest.uniprot.org' not in sd.get('url',''):continue
        for si,se in enumerate(sd.get('response',{}).get('results',[])):
            if se.get('primaryAccession'):supplemental[se['primaryAccession']]=(se,sp,f'$.response.results[{si}]')
    for sp in [OUT/'gate1_rehydrated_uniprot_entries.json',OUT/'gate1_rescue_uniprot_entries.json']:
        if sp.exists():
            for sa,se in json.loads(sp.read_text()).items():
                if isinstance(se,dict) and se.get('primaryAccession')==sa:supplemental[sa]=(se,sp,f'$.{sa}')
    for r in rows:
        strict=truth(r['strict_pair_eligible'])
        accession=r['human_canonical_uniprot'] if strict else r['source_canonical_uniprot']
        # Non-strict source identity is never substituted with a predicted human target.
        if not accession and r['layer']=='L2_Canine_Disease' and re.fullmatch(r'[A-Z0-9]+',r['protein_id_raw']):accession=r['protein_id_raw']
        entry=entries.get(accession); used_path=cache_path; used_sha=source_sha
        entrypath=f'$.all_current_entries[{idx[accession]}]' if entry else ''
        labels,primary,ev,rejected=classify_entry(entry,idx[accession]) if entry else (['Other'],'Other',[],[])
        if entry is None and extra_entry and extra_entry.get('primaryAccession')==accession:
            entry=extra_entry; used_path=extra_path; used_sha=sha(extra_path); entrypath='$.body'
            labels,primary,ev,rejected=classify_entry(entry,0)
            for e in ev+rejected:e['jsonpath']=e['jsonpath'].replace('$.all_current_entries[0]','$.body')
        if entry is None and accession in supplemental:
            entry,used_path,entrypath=supplemental[accession];used_sha=sha(used_path)
            labels,primary,ev,rejected=classify_entry(entry,0)
            for e in ev+rejected:e['jsonpath']=e['jsonpath'].replace('$.all_current_entries[0]',entrypath)
        row={k:r.get(k,'') for k in ['cohort_id','source_key','ortholog_key','stable_gene_id','human_gene_symbol','source_gene_symbols','source_canonical_uniprot','human_canonical_uniprot','protein_id_raw','protein_name_raw','layer','subtype_group','direction','strict_pair_eligible','is_ig','evidence_tier','relation_type','reporting_scope']}
        row['source_identity_audit_json']=json.dumps({k:v for k,v in r.items() if any(t in k.lower() for t in ['rescue','identity_review','name_id_conflict','source_conflict','gate1_resolution','legacy_mapping_identity'])},ensure_ascii=False)
        row.update(annotation_accession=accession,annotation_taxon=entry.get('organism',{}).get('taxonId','') if entry else '',
            annotation_basis='human_ortholog_association' if strict else 'source_protein_descriptive_only',
            annotation_status=('INACTIVE_DELETED_ENTRY_NO_TISSUE_ANNOTATION' if entry.get('entryType')=='Inactive' else ('CACHED_ENTRY_ANNOTATED_ASSOCIATION' if labels!=['Other'] else 'CACHED_ENTRY_NO_TARGET_ASSOCIATION')) if entry else 'ENTRY_NOT_CACHED_OR_UNRESOLVED_ID',
            compartment_labels=';'.join(labels),primary_compartment=primary,multi_label=len(labels)>1,
            has_plasma='Plasma' in labels,has_lacrimal='Lacrimal' in labels,has_ocular='Ocular' in labels,
            evidence_json=json.dumps(ev,ensure_ascii=False),rejected_mentions_json=json.dumps(rejected,ensure_ascii=False),
            source_path=str(used_path.relative_to(ROOT)),source_sha256=used_sha,
            annotation_entry_jsonpath=entrypath,
            entry_canonical_sha256=hashlib.sha256(json.dumps(entry,sort_keys=True,separators=(',',':')).encode()).hexdigest() if entry else '',
            interpretation_limit='Annotation association is not tissue-of-origin or leakage proof. Human ortholog annotation is not measured canine tissue expression. Other means no explicit rule match, not absence of secretion.')
        result.append(row)
    return result


def group_summary(rows,group_type,group_id):
    # A one:many source can contribute to separate verified target gene keys, explicitly
    # flagged; duplicate sources for the SAME human gene never count repeatedly.
    by_gene=defaultdict(list)
    for r in rows:
        if truth(r['strict_pair_eligible']) and r['direction'] in ['UP','DOWN','DISCORDANT']:
            by_gene[r['ortholog_key']].append(r)
    directions={};conflicts=[]
    for gene,rr in by_gene.items():
        ds={r['direction'] for r in rr}
        if 'DISCORDANT' in ds or len(ds)>1:conflicts.append(gene);continue
        directions[gene]={'direction':next(iter(ds)),'labels':sorted({x for r in rr for x in r['compartment_labels'].split(';')})}
    tests=[compartment_test(directions,'Plasma','UP'),compartment_test(directions,'Lacrimal','DOWN')]
    return {'group_type':group_type,'group_id':group_id,'source_cohort_ids':sorted({r['cohort_id'] for r in rows}),
        'strict_reported_gene_n':len(by_gene),'unambiguous_direction_gene_n':len(directions),
        'direction_conflicted_gene_keys':sorted(conflicts),'n_up':sum(x['direction']=='UP' for x in directions.values()),'n_down':sum(x['direction']=='DOWN' for x in directions.values()),
        'annotation_missing_gene_keys':sorted({r['ortholog_key'] for r in rows if r['annotation_status']=='ENTRY_NOT_CACHED_OR_UNRESOLVED_ID'}),
        'multi_label_gene_keys':sorted({r['ortholog_key'] for r in rows if truth(r['multi_label'])}),
        'non_one2one_gene_keys':sorted({r['ortholog_key'] for r in rows if r['relation_type']!='ortholog_one2one'}),
        'eligible_gene_keys':sorted(directions),'tests':tests,
        'background':'Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.',
        'interpretation':'Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation.'}


def source_evidence():
    from lxml import etree
    yogo=ROOT/'data/raw/pmc_papers/PMC12837657_ncbi.xml';csa=ROOT/'data/raw/pmc_papers/PMC8304416_ncbi.xml'
    def paras(p,terms):
        t=etree.parse(str(p));out=[]
        for e in t.xpath('//body//p'):
            s=' '.join(''.join(e.itertext()).split())
            if any(k.lower() in s.lower() for k in terms):out.append(s)
        return out
    concentration=30.7/11.5;stt=5.4/22.9;total=concentration*stt
    return {
        'Yogo2026':{'source_path':str(yogo.relative_to(ROOT)),'source_sha256':sha(yogo),
            'observed_total_concentration':{'KCS_mean_mg_mL':30.7,'KCS_sd':13.5,'healthy_mean_mg_mL':11.5,'healthy_sd':1.8,'ratio_of_group_means':concentration,'test':'Mann-Whitney U','p_value':'<0.032'},
            'STT_proxy':{'KCS_mean_mm_min':5.4,'KCS_sd':1.8,'healthy_mean_mm_min':22.9,'healthy_sd':5.6,'ratio_of_group_means':stt,'measurement_type':'Strip wetting mm/min, not measured tear volume or volumetric flow'},
            'total_protein_proxy':{'product_of_mean_ratios':total,'calculation':'(30.7/11.5)*(5.4/22.9)','paper_descriptive_ratio':0.64,'source_rounding_note':'Recalculation from reported rounded means is approximately 0.6295; preserve publication 0.64 separately, not overwrite.','statistical_test':None,'is_directly_measured_absolute_protein_secretion':False,'is_mean_individual_flux':False},
            'conditional_fraction_thresholds':{'concentration_scale':critical_fraction_fold(concentration),'STT_times_concentration_scale_recalculated':critical_fraction_fold(total),'STT_times_concentration_scale_paper_0_64':critical_fraction_fold(.64),'definition':'Fraction fold F times selected total scale R equals 1 at F=1/R. Symbolic conditional threshold only; not an observed protein FC.'},
            'protein_specific_interpretation':{'named_UP':['Serum albumin','Lactotransferrin isoform 1','Immunoglobulin gamma heavy chain C'],'named_UP_effect_type':'Qualitative normalized-spot abundance direction, no numerical fraction FC','protein_specific_FC':None,'protein_specific_absolute_flux':None,'LYZ_direction':None,'Can_f_1_direction':None,'unidentified_sub_10kDa_signals':'Reduced/absent, cannot assign to LYZ/PRR4/OPRPN or any identified protein'},
            'limitations':['STT is a wetting/flow proxy, not volume.','Product of concentration group mean and STT group mean is not mean individual protein flux.','Reported normalized spot directions do not supply numerical fraction folds; neither UP nor DOWN alone determines absolute protein-specific output.','Total concentration increase and proxy total output decrease can coexist. This does not establish absolute lacrimal secretory failure or an individually measured secretion deficit.','No uncertainty interval or biological per-protein test is inferred from descriptive source tables.'],
            'evidence_paragraphs':paras(yogo,['30.7','0.64','up-regulated','Statistical testing was limited'])},
        'Sussadee2021_CsA':{'source_path':str(csa.relative_to(ROOT)),'source_sha256':sha(csa),'contrast':'Post-CsA versus untreated KCS','direct_supported_direction':{'HSPB1':'DOWN','S100A12':'DOWN'},
            'LYZ_separate_evidence':{'KCS_vs_healthy':'DOWN','post_CsA_vs_healthy':'Persistent low/non-restored lysozyme is described in source, with ambiguous endpoint wording; no numerical post/healthy effect recovered.','post_vs_pre_CsA':None,'restriction':'Do not encode persistent low expression or ambiguous narrative as a matched post/pre contrast.'},
            'design':{'healthy_dogs':15,'untreated_KCS_dogs':13,'treated_dogs_subset_of_KCS':10,'CsA_percent':2,'days':45,'pooling':'Eluted tear protein pooled by group','replication':'Triplicate gels are technical replicates, not independent dog protein measurements'},
            'limitations':['Post-treatment group contains 10 of 13 baseline KCS dogs; no individual matched protein measurements.','Group pooling and responder selection prevent paired protein inference.','ANOVA spot significance is global; no pairwise protein p-values imputed.','No CsA-associated LYZ restoration inferred.'],
            'evidence_paragraphs':paras(csa,['higher intensity of staining','concentration of lysozyme was still','pooled from each group','G3 consisted of 10'])}}


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--directions',type=Path,default=OUT/'gene_direction_evidence.tsv');parser.add_argument('--annotation-cache',type=Path,default=None);args=parser.parse_args()
    OUT.mkdir(exist_ok=True)
    allrows=read_tsv(args.directions)
    selected=[r for r in allrows if r['layer']=='L2_Canine_Disease' or (r['layer']=='L3_Human_DED' and truth(r['strict_pair_eligible']))]
    cache=args.annotation_cache or ROOT/'data/processed/uniprot_candidates_v2.json'
    annotations=resolve_annotations(selected,cache)
    table=OUT/'protein_compartment_annotations.tsv'
    with table.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(annotations[0]),delimiter='\t');w.writeheader();w.writerows(annotations)
    strict=[r for r in annotations if truth(r['strict_pair_eligible'])]
    bycohort=defaultdict(list)
    for r in strict:bycohort[r['cohort_id']].append(r)
    summaries=[group_summary(v,'cohort',k) for k,v in sorted(bycohort.items())]
    for subtype in ['A','B','C','ALL']:
        rows=[r for r in strict if r['layer']=='L3_Human_DED' and (subtype=='ALL' or r['subtype_group']==subtype)]
        for scope in ['all_scopes','bidirectional_only']:
            rr=rows if scope=='all_scopes' else [r for r in rows if r['reporting_scope']=='discovery_bidirectional']
            g=group_summary(rr,'human_subtype',f'{subtype}:{scope}');g['subtype_group']=subtype;g['scope_analysis']=scope;summaries.append(g)
    tested=[t for g in summaries for t in g['tests'] if t['p_value'] is not None]
    for t,q in zip(tested,bh_adjust([t['p_value'] for t in tested])):t['q_value']=q
    corefile=OUT/'human_subtype_consensus.tsv';core=[]
    if corefile.exists():
        for r in read_tsv(corefile):
            if truth(r.get('directional_core','')):
                hk=r.get('ortholog_key',r.get('human_gene_id',''));rr=[a for a in strict if a['ortholog_key']==hk and a['layer']=='L3_Human_DED']
                core.append({'ortholog_key':hk,'subtype_group':r.get('subtype_group'),'scope_analysis':r.get('scope_analysis'),'consensus_direction':r.get('consensus_direction'),'compartment_labels':sorted({x for a in rr for x in a['compartment_labels'].split(';')}),'role':'Core descriptive view only; not used to truncate Fisher background'})
    result={'task':'Gate1.4 Compartment / concentration-flow proxy decoupling','annotation_rules':{'version':'1.0','allowed_fields':['SUBCELLULAR LOCATION','TISSUE SPECIFICITY','KEYWORD'],'regex':RULES,'case_insensitive':True,'gene_symbol_hardcoding':False,'priority_for_single_display':PRIORITY,'statistics_membership':'Full multi-label set; display priority does not alter counts. Plasma and Lacrimal memberships can overlap.','Other_definition':'No explicit rule match or missing cached entry; not evidence of absent secretion.','Lacrimal_definition':'Explicit lacrimal/lachrymal or tear-fluid association; presence in tears alone is not exclusive lacrimal-gland production.','Plasma_definition':'Explicit plasma/serum association, which may include disease-associated detection; not proof of serum leakage.','cross_species_limit':'Human ortholog associations are annotation transfer only, never measured canine expression or proven tissue origin.','source_for_strict':'human_canonical_uniprot; Tier1/Tier2 gene-level orthology including one:many/cardinality-unspecified, relations retained','source_for_nonstrict_L2':'Native canonical protein/raw single accession only; descriptive layer excluded from strict statistical comparisons'},
        'input_counts':{'selected_annotation_rows':len(annotations),'strict_rows':len(strict),'L2_total_rows':sum(r['layer']=='L2_Canine_Disease' for r in annotations),'L2_nonstrict_descriptive_rows':sum(r['layer']=='L2_Canine_Disease' and not truth(r['strict_pair_eligible']) for r in annotations),'human_strict_rows':sum(r['layer']=='L3_Human_DED' for r in strict),'multi_label_rows':sum(truth(r['multi_label']) for r in annotations)},
        'group_summaries':summaries,'human_core_annotations':core,'core_consensus_ready':corefile.exists(),
        'multiplicity':{'method':'Benjamini-Hochberg','family':'All valid per-cohort and human-subtype/scope directional compartment tests in this JSON; NA tests omitted','tested_n':len(tested),'dependency_note':'Shared cohorts/controls and overlapping subtypes/scopes produce dependent exploratory tests. BH q-values are descriptive multiplicity control, not independent replication.'},
        'nonstrict_L2_descriptive_panel':[{k:r[k] for k in ['cohort_id','source_key','protein_id_raw','protein_name_raw','direction','is_ig','annotation_accession','annotation_basis','compartment_labels','annotation_status']} for r in annotations if r['layer']=='L2_Canine_Disease' and not truth(r['strict_pair_eligible'])],
        'flux_and_treatment_evidence':source_evidence(),
        'source_identity_review_receipts':[{'path':str(p.relative_to(ROOT)),'sha256':sha(p)} for p in [OUT/'yogo_ltf_independent_review.json',OUT/'source_identifier_name_audit.tsv',OUT/'gate1_rehydrated_uniprot_entries.json',OUT/'gate1_rescue_uniprot_entries.json',OUT/'canonical_entry_rehydration_receipt.json']+sorted(p for p in (OUT/'source_conflict_query_cache').glob('*.json') if not p.name.startswith('.')) if p.exists()],
        'limitations':['Plasma/tissue mentions indicate association or detection, not exclusive source, leakage or secretion mechanism.','Incomplete target association annotation makes target ratios conservative annotation counts rather than tissue-origin prevalence; a canonical secreted tear protein may remain Other when allowed UniProt fields lack a lacrimal/tear mention.','Only reported UP/DOWN genes form 2x2 backgrounds; no unreported or undetected proteins are classified as unchanged.','Conflicting gene directions are excluded and listed. One-direction tables and constant-compartment tables are NA.','One:many targets are kept as separate verified gene keys, with non-one2one labels; genes within orthology groups and experiments are not necessarily statistically independent.','Ig and other nonstrict L2 remain visible only in source-protein descriptive panel.','Core annotations are a separate view; all per-cohort strict reported directions define enrichment backgrounds.','UP-only reports can dominate aggregate subtype UP denominators; all_scopes versus bidirectional_only summaries are reporting-coverage sensitivity analyses, not confirmation of general secretion biology.'],
        'source_receipts':[{'path':str(p.relative_to(ROOT)),'sha256':sha(p)} for p in [args.directions,cache,table]+([corefile] if corefile.exists() else [])+sorted(p for p in (OUT/'api_cache').glob('*.json') if not p.name.startswith('.'))]}
    (OUT/'flux_and_leakage_decoupling.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
    print(json.dumps({'annotation_rows':len(annotations),'groups':len(summaries),'tested':len(tested),'core_ready':corefile.exists()}))


if __name__=='__main__':main()
