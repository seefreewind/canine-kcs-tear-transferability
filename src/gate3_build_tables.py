"""Gate3 publication tables; frozen inputs only. Artifact-tool shell + streaming OOXML data.

The artifact tool authors all nine sheet layouts, filters, panes and preview rows.
A bounded-memory standard-library XML writer expands the 8.2-million-cell S7 table;
this avoids building millions of in-memory artifact objects. No historical writes.
"""
from pathlib import Path
import argparse,csv,hashlib,json,math,os,re,shutil,subprocess,zipfile,sys
from collections import Counter
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape
ROOT=Path(__file__).resolve().parents[1]
TABLES=ROOT/'tables';SUPP=ROOT/'supplementary';BUILD=SUPP/'.build'
RUNTIME=Path('/Users/zy/.cache/codex-runtimes/codex-primary-runtime/dependencies/node')
NODE=RUNTIME/'bin/node'
NS='http://schemas.openxmlformats.org/spreadsheetml/2006/main'
FULL_NAMES=['README','S1_PRISMA_Audit_Summary','S2_Ortholog_and_Waiver_Audit','S3_Human_DualTrack_Cores','S4_Permutation_and_Compartment','S5_Target41_Triage_Master','S6_Sequence_Epitope_Full','S7_Predicted_Epitope_Segments','S8_Threshold_Sensitivity']
TRACKS=('Primary_All_Bidirectional','Sensitivity_No_IOVS')
SOURCES={}

def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
def rel(path):return str(Path(path).relative_to(ROOT))
def register(path):
    p=ROOT/path;SOURCES[path]=dict(path=path,sha256=sha(p));return p
def read(path):
    p=register(path)
    with p.open(newline='') as f:return list(csv.DictReader(f,delimiter=',' if p.suffix=='.csv' else '\t'))
def jsread(path):return json.loads(register(path).read_text())
def truth(v):return str(v).lower()=='true'
def numeric(v):
    try:return float(v) if math.isfinite(float(v)) else None
    except (ValueError,TypeError):return None
def plain(v):
    if v is None:return 'NA'
    if isinstance(v,(dict,list)):return json.dumps(v,ensure_ascii=False,sort_keys=True)
    if isinstance(v,float) and not math.isfinite(v):return str(v)
    return v
def tagged(rows,path,kind,**extras):
    p=register(path);digest=SOURCES[path]['sha256']
    for row in rows:
        yield dict(record_type=kind,**extras,**{k:plain(v) for k,v in row.items()},_source_path=path,_source_sha256=digest)
def emit(path,rows,columns=None,delimiter='\t'):
    rows=list(rows)
    cols=columns or list(dict.fromkeys(k for r in rows for k in r))
    if path.parent==BUILD:
        preferred=['record_type','target_label','anchor','human_symbol','analysis_track','subtype_group','ortholog_key','human_gene_symbol','pair_id','primary_sequence_comparison','comparison_track','category','consensus_direction','analysis_variant','group_type','group_id']
        cols=[c for c in preferred if c in cols]+[c for c in cols if c not in preferred]
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,cols,delimiter=delimiter,lineterminator='\n',extrasaction='ignore');w.writeheader();w.writerows(rows)
    return dict(rows=len(rows),columns=cols,path=str(path))
def range_text(row,prefix):
    lo=row.get(prefix+'_min','NA');hi=row.get(prefix+'_max','NA')
    if lo in ('','NA') or hi in ('','NA'):return 'NA'
    return f'{float(lo):.1f}' if lo==hi else f'{float(lo):.1f}–{float(hi):.1f}'
def concise(value):
    try:
        x=json.loads(value)
        return ('/'.join(dict.fromkeys(str(v) for v in x)) or 'NOT_REPORTED') if isinstance(x,list) else value
    except (ValueError,TypeError):return value

def main_tables(master,guide,old,new,design,legacy_scope):
    from gate3_3_display import COHORT_LABELS,NOTES,TABLE_TITLES,TABLE_NOTES
    refs={r['doi'].lower():r for r in json.loads((ROOT/'manuscript/references_verified.json').read_text())}
    design={r['cohort_id']:r for r in design};legacy_scope={r['cohort_id']:r for r in legacy_scope}
    scopes={'BASELINE_NO_DISEASE_CONTRAST':'Healthy baseline catalog','QUALITATIVE_OR_OMNIBUS_NOT_PAIRWISE_SIG':'Pooled 2DE (omnibus ANOVA)','QUALITATIVE_DIRECTION_ONLY':'Qualitative 2DE direction','PAIRWISE_DISCOVERY_SIG_VERIFIED':'Bidirectional discovery (selected DE)','OMNIBUS_ONLY_NOT_PAIRWISE_SIG':'LC-MS/MS (omnibus contrasts)','TARGETED_AIMS_PAIRWISE_SIG_NOT_DISCOVERY':'Targeted AIMS panel','TARGETED_MRM_NOT_DISCOVERY':'Targeted MRM panel','PAIRWISE_AUTHOR_SIG_TOP_UP_ONLY':'Up-only selected list','PAIRWISE_UP_ONLY_REPORTED_LIST':'Up-only selected list','TWO_GROUP_ANOVA_NON_LCMS':'2DE (two-group ANOVA)','discovery_bidirectional_full_contrast_table':'Bidirectional discovery (full contrast)','discovery_bidirectional_author_significant_subset':'Bidirectional discovery (author subset)','discovery_bidirectional_source_pairwise_subset':'Bidirectional discovery (selected DE)','discovery_bidirectional':'Bidirectional discovery (full contrast)'}
    table1=[];rowids=[]
    def subtype(r):
        cid=r['cohort_id'];v=r['disease_subtype']
        if r['species'].startswith('Canis'):
            return 'Canine — '+('Baseline'if 'Baseline'in v else'Post-CsA'if 'CsA'in v else'Diabetic (non-KCS)'if'NonKCS'in v else'KCS')
        if 'diabeticDED'in cid:return 'Human — Diabetic DED'
        if v in ['ADDE','DRYaq','Primary-Sjogren-DED','Human-ADDE/SS-DED']:return 'Human — ADDE / SS-DED'
        if v in ['EDE','DRYlip','Human-EDE/MGD']:return 'Human — EDE / MGD'
        return 'Human — Mixed / GVHD-DED'
    group_order={'Canine — Baseline':0,'Canine — KCS':1,'Canine — Post-CsA':1,'Canine — Diabetic (non-KCS)':1,'Human — ADDE / SS-DED':2,'Human — EDE / MGD':3,'Human — Mixed / GVHD-DED':4,'Human — Diabetic DED':5}
    for r in sorted(old+new,key=lambda r:(group_order[subtype(r)],COHORT_LABELS[r['cohort_id']])):
        cid=r['cohort_id'];audit=legacy_scope.get(cid,{})
        code=r.get('source_reporting_scope')or audit.get('direction_evidence_status')or r.get('reporting_scope')or design.get(cid,{}).get('reporting_scope')
        assert code in scopes,(cid,code)
        sampling=r['sampling_method'];platform=r['platform']
        if cid.startswith('Das2021'):sampling='Microcapillary / wash (source discrepancy)';platform='Dimethyl LC-MS/MS (Orbitrap Fusion Lumos)'
        if cid.startswith('Zou2020'):sampling='Schirmer strip';platform='TMT LC-MS/MS ('+('Q Exactive Plus'if'adult'in cid else'Orbitrap Fusion Lumos')+')'
        if cid.startswith('IOVS2026'):sampling='Schirmer strip';platform='LFQ LC-MS/MS (Orbitrap Exploris)'
        if cid.startswith('JCM2025'):platform='LFQ/iBAQ LC-MS/MS (Orbitrap XL)'
        if cid.endswith('_LFQ_discovery'):sampling='Anesthetized basal Schirmer strip; PBS elution';platform='LFQ/iBAQ LC-MS/MS (LTQ-Orbitrap)'
        sampling=' '.join(sampling.split()).replace('Schirmer strips','Schirmer strip').replace('schirmer strips','Schirmer strip')
        sampling=sampling[0].upper()+sampling[1:]
        if sampling.lower()=='capillary':sampling='Capillary'
        if sampling.lower()=='eye flush':sampling='Eye flush'
        if cid=='Jung2017_TF_MRM':sampling='Polyester wick at lower tear meniscus';platform='targeted LC-MRM (Agilent 6490)'
        ref=refs[r['doi_or_accession'].lower()]
        citation=ref['author_year']+'\n'+r['doi_or_accession']
        table1.append({'Cohort / Contrast':COHORT_LABELS[cid],'Citation\nDOI':citation,'Species & Subtype':subtype(r),'Cases / Controls (n)':r['n_cases']+' / '+r['n_controls'],'Sampling & Platform':sampling+'; '+platform,'Reporting Scope':scopes[code],'Comparison':'Disease vs. Healthy Control (Baseline T1)'if cid.startswith('JCM2025')else r['contrast_standardized'],'Key Methodological Notes':NOTES[cid]})
        rowids.append(cid)
    priority={r['target_label']for r in master if r[TRACKS[0]+'__category']in('CAT2','CAT4','CAT5')}
    priority.update('MMP9 TF SERPINA1 CFH ORM1 PDIA4 PIP DMBT1 S100A8 S100A9 ANXA1 C3 LACRT ZG16B'.split())
    pretty={'UP':'↑','DOWN':'↓','DISCORDANT':'Mix','MEASURED_NS':'NS','QUANTIFIED_NS':'NS','NOT_REPORTED':'NR','NOT_ASSESSED_OR_NOT_REPORTED':'NR'}
    def risk(v):return v.title()if v!='NA'else'NA'
    def human(r,track):
        return '; '.join(st+': '+pretty[r[track+'__human_'+st+'_human_direction']]for st in 'ABC')
    evidence={'QUALITATIVE_RELATIVE_SPOT_VOLUME_NO_PAIRWISE_P':'Qualitative 2DE spot volume','POOLED_2DE_AUTHOR_DIRECTION_GLOBAL_ANOVA_NOT_PAIRWISE':'Pooled 2DE (omnibus ANOVA)','KCS_NOT_REPORTED':'Not reported in KCS'}
    table2=[]
    for r in sorted([r for r in master if r['target_label']in priority],key=lambda r:({'CAT2':0,'CAT4':1,'CAT5':2,'CAT3':3}[r[TRACKS[0]+'__category']],r['target_label'].casefold())):
        assert r[TRACKS[0]+'__category']==r[TRACKS[1]+'__category']
        assert r[TRACKS[0]+'__context_policy_target_risk']==r[TRACKS[1]+'__context_policy_target_risk']
        canine=concise(r['dog_kcs_directions_json']);ev=r[TRACKS[0]+'__canine_evidence_quality'];assert ev in evidence,ev
        table2.append({'Target':r['target_label'],'Triage Category':r[TRACKS[0]+'__category'],'Canine KCS':pretty.get(canine,'NR'),'Canine Evidence Type':evidence[ev],'Human Subtypes (Primary: A / B / C)':human(r,TRACKS[0]),'Human Subtypes (No-IOVS: A / B / C)':human(r,TRACKS[1]),'Mature Identity (%)':range_text(r,'mature_identity_percent'),'Predicted Surface (%)':range_text(r,'surface_identity_percent'),'Sequence Risk':risk(r[TRACKS[0]+'__sequence_only_target_risk']),'Context Risk':risk(r[TRACKS[0]+'__context_policy_target_risk'])})
    table3=[]
    paths={('CAT2','MODERATE'):'Calibrate in canine tears; retain sampling, subtype and concentration context before inferring output.',('CAT2','NA'):'Resolve mature-chain annotation; use dog-validated reagents or targeted MS. Cross-reactivity requires direct testing.',('CAT3','LOW'):'Verify canine-matrix binding, spike recovery, precision and dilution parallelism; disease response remains untested.',('CAT3','MODERATE'):'Prefer dog-validated reagents or targeted MS; verify recovery, precision and dilution parallelism.',('CAT3','HIGH'):'Prefer dog-specific reagents or targeted MS; human-reagent cross-reactivity remains unvalidated.',('CAT3','NA'):'Resolve protein bridges and mature-chain annotation; verify canine disease response and retain NA.',('CAT4','HIGH'):'Resolve gene aliases or IgG chain identity, then use species- and chain-qualified reagents.',('CAT5','HIGH'):'Verify canine target identity before transfer; annotation gaps do not establish biological absence.'}
    for cat,riskcode in sorted({(r['category'],r['context_policy_risk'])for r in guide}):
        selected={track:[r for r in guide if r['analysis_track']==track and r['category']==cat and r['context_policy_risk']==riskcode]for track in TRACKS}
        primary=selected[TRACKS[0]];assert len(primary)==len(selected[TRACKS[1]])
        names=sorted(r['target_label']for r in primary);seqcounts=Counter(r['sequence_risk']for r in primary)
        seq=next(iter(seqcounts)).title()if len(seqcounts)==1 and 'NA'not in seqcounts else'NA'if list(seqcounts)==['NA']else', '.join(risk(k)+' ('+str(seqcounts[k])+')'for k in ['LOW','MODERATE','HIGH','NA']if k in seqcounts)
        example=', '.join(names)if len(names)<=6 else', '.join(names[:5])+', … ('+str(len(names))+' targets)'
        if (cat,riskcode)==('CAT3','NA'):example='ANXA1, APEX1, C3, DCTN1, GLOD4 (5 of 23 targets; full list in Figure 5 and Supplementary S5)'
        table3.append({'Triage Category':cat,'Context Risk':risk(riskcode),'Targets (n)*':len(primary),'Sequence Risk':seq,'Example Targets':example,'Recommended Verification Path':paths[(cat,riskcode)]})
    output={}
    for name,rows in [('Table1_Included_Cohorts',table1),('Table2_Priority_Target_Triage',table2),('Table3_Veterinary_Assay_Guidance',table3)]:
        output[name]=emit(TABLES/(name+'.tsv'),rows);emit(TABLES/(name+'.csv'),rows,delimiter=',')
    provenance={'table1_cohort_ids_in_display_order':rowids,'source_files':list(SOURCES.values()),'table_titles':TABLE_TITLES,'table_notes':TABLE_NOTES,'table_rows':{k:v['rows']for k,v in output.items()},'notes':'Presentation vocabulary and ordering only; full audit logs remain in unchanged Supplementary S1. Dual-track collapse requires equality assertions.'}
    (TABLES/'gate3_3_table_display_provenance.json').write_text(json.dumps(provenance,indent=2,ensure_ascii=False)+'\n')
    return output

def prepare_sheets():
    old=read('data/processed/cohort_registry.tsv');new=read('data/processed/gate1_5/new_cohort_registry.tsv')
    design=read('data/processed/gate1/study_design_audit.tsv');scope=read('data/processed/gate1_5/legacy_evidence_scope_audit.tsv')
    master=read('data/processed/gate2/translational_triage_master.tsv');guide=read('data/processed/gate2/veterinary_clinical_assay_guide.tsv')
    tables=main_tables(master,guide,old,new,design,scope)
    sheets={};ledgerpath='data/processed/gate0_6/prisma_audit_ledger_v2.csv';candidatepath='data/processed/gate1_5/candidate_audit.tsv'
    ledger=read(ledgerpath);candidates=read(candidatepath)
    s1=list(tagged(ledger,ledgerpath,'Gate0_6_PRISMA_ledger'))+list(tagged(candidates,candidatepath,'Gate1_5_incremental_candidate_audit'))
    for path,rows in [('data/processed/cohort_registry.tsv',old),('data/processed/gate1_5/new_cohort_registry.tsv',new)]:s1+=list(tagged(rows,path,'included_comparison_registry'))
    for stage,rows,key,path in [('Gate0_6',ledger,'inclusion_status',ledgerpath),('Gate1_5',candidates,'audit_status',candidatepath)]:
        for status,count in sorted(Counter(r[key] for r in rows).items()):s1+=list(tagged([dict(stage=stage,status=status,row_count=count,counting_note='Stage-specific overlapping audit records; do not sum stages as independent studies')],path,'stage_flow_summary'))
    s1+=list(tagged(scope,'data/processed/gate1_5/legacy_evidence_scope_audit.tsv','legacy_pairwise_scope_audit'))
    sheets[FULL_NAMES[1]]=emit(BUILD/'S1.tsv',s1)
    anchorpath='data/processed/anchor_families_audit_v2.tsv';s2=list(tagged(read(anchorpath),anchorpath,'anchor23_historical_audit'))
    waiverpath='data/processed/gate1_5/inherited_absence_evidence_review.json'
    for w in jsread(waiverpath):
        summary={k:v for k,v in w.items() if k!='successful_official_responses'}
        summary['successful_official_response_receipts']=[{k:r.get(k) for k in ('receipt','body_sha256','ok')} for r in w['successful_official_responses']]
        s2+=list(tagged([summary],waiverpath,'annotation_gap_waiver5'))
    aliaspath='data/processed/gate2/canonical_selection_and_alias_correction.json';alias=jsread(aliaspath)
    s2+=list(tagged([dict(correction=alias['scientific_interpretation'],source_chain=alias['canine_alias_source_chain'],primary_selection_rule=alias['rule'],historical_scope='Gate2 correction only; frozen earlier Tier3/old permutations not modified or rerun')],aliaspath,'Gate2_same_gene_alias_correction'))
    for path,kind in [('data/processed/gate2/gene_only_sequence_bridge_audit.tsv','gene_only_sequence_bridge'),('data/processed/gate2/candidate_sequence_audit.tsv','target_sequence_audit')]:s2+=list(tagged(read(path),path,kind))
    sheets[FULL_NAMES[2]]=emit(BUILD/'S2.tsv',s2)
    s3=[]
    for track,name,loso in [(TRACKS[0],'human_subtype_consensus.tsv','human_loso_stability.tsv'),(TRACKS[1],'human_source_discrepancy_exclusion_sensitivity.tsv','human_source_discrepancy_exclusion_loso.tsv')]:
        path='data/processed/gate1_5/'+name
        s3+=list(tagged([r for r in read(path) if truth(r['directional_core']) or truth(r['high_robustness_core'])],path,'human_core',analysis_track=track))
        path='data/processed/gate1_5/'+loso;s3+=list(tagged(read(path),path,'human_LOSO',analysis_track=track))
    sheets[FULL_NAMES[3]]=emit(BUILD/'S3.tsv',s3)
    s4=[]
    for path,kind in [('data/processed/gate1_5/concordance_permutation_tests.tsv','permutation'),('data/processed/gate1_5/ADDE_EDE_paired_null_difference.tsv','ADDE_EDE_paired_null')]:s4+=list(tagged(read(path),path,kind))
    path='data/processed/gate1_5/flux_and_leakage_decoupling.json';flux=jsread(path)
    for group in flux['group_results']:
        base={k:v for k,v in group.items() if k!='tests'}
        for test in group['tests']:s4+=list(tagged([dict(base,**test)],path,'compartment_Fisher'))
    sheets[FULL_NAMES[4]]=emit(BUILD/'S4.tsv',s4)
    path='data/processed/gate2/translational_triage_master.tsv';s5=list(tagged(master,path,'target41_triage'))+list(tagged(guide,'data/processed/gate2/veterinary_clinical_assay_guide.tsv','clinical_guide82'))
    sheets[FULL_NAMES[5]]=emit(BUILD/'S5.tsv',s5)
    path='data/processed/gate2/sequence_epitope_conservation.tsv';sheets[FULL_NAMES[6]]=emit(BUILD/'S6.tsv',tagged(read(path),path,'all_primary_and_ALT_sequence_combinations'))
    # S7 streams the complete 124,227-row source rather than loading 8.2 million cells.
    path='data/processed/gate2/predicted_epitope_segments.tsv';p=register(path);n=0
    with p.open(newline='') as src,(BUILD/'S7.tsv').open('w',newline='') as dst:
        r=csv.DictReader(src,delimiter='\t');priority=['target_label','pair_id','primary_sequence_comparison','comparison_track','method','human_start','human_end','candidate_identity_percent','candidate_status'];cols=priority+[k for k in r.fieldnames if k not in priority]+['_source_path','_source_sha256']
        w=csv.DictWriter(dst,cols,delimiter='\t',lineterminator='\n');w.writeheader()
        for row in r:w.writerow(dict(row,_source_path=path,_source_sha256=SOURCES[path]['sha256']));n+=1
    sheets[FULL_NAMES[7]]=dict(rows=n,columns=cols,path=str(BUILD/'S7.tsv'))
    s8=[]
    for path,kind in [('data/processed/gate2/target_risk_threshold_sensitivity.tsv','target_threshold_sensitivity'),('data/processed/gate2/pair_risk_threshold_sensitivity.tsv','pair_threshold_sensitivity'),('data/processed/gate2/comparison_vs_2025_paradigm.tsv','static_identity_pI_context_comparison'),('data/processed/gate2/benchmark_reference_comparison.tsv','external_index_NOT_fulltext_verified')]:s8+=list(tagged(read(path),path,kind))
    sheets[FULL_NAMES[8]]=emit(BUILD/'S8.tsv',s8)
    readme=[dict(section='Workbook',item='Scope',value='Frozen Gate0–Gate2 evidence; no new scientific analysis or historical rewriting'),dict(section='Missingness',item='NA',value='Unavailable or not evaluable; never replaced by zero. Source blank remains blank. NS differs from unreported.'),dict(section='Tracks',item=TRACKS[0],value='Pure bidirectional evidence including flagged IOVS parent'),dict(section='Tracks',item=TRACKS[1],value='Entire IOVS2026 parent excluded; all-scopes rows retain explicit scope labels'),dict(section='Counts',item='Participants',value='Registry sample sizes retained verbatim; shared controls, technical replicates, nested cohorts and repeated platforms are not independent participants'),dict(section='Methods',item='Workbook data',value='Artifact-tool authored layouts/panes/filters; streaming OOXML expansion preserves all rows of the large raw-data sheet. All values are frozen data, not editable models.'),dict(section='Interpretation',item='Sequence risk',value='LOW denotes project sequence-rule compatibility, not assay validation. Unverified mature boundaries remain NA.'),dict(section='Interpretation',item='Canf1 / OBP2B',value='Gate2 same-gene alias evidence corrects historical presumed paralogy. Earlier Tier3 and old permutation results are retained without numerical-impact claims.'),dict(section='Interpretation',item='External2025',value='Published BLAST similarity is not global identity. Indexed numeric excerpts lack local-fulltext verification and are excluded from primary benchmark disagreement counts.'),dict(section='Interpretation',item='Predicted segments',value='Sequence-scale physicochemical candidates, not experimentally determined epitopes or commercial binding sites.'),dict(section='Interpretation',item='Compartment',value='Annotation association is not measured tissue of origin or proven plasma leakage.'),dict(section='Interpretation',item='Flux',value='STT mm/min is a wetting proxy; group concentration×STT does not establish individual or protein-specific output.')]
    for name,meta in sheets.items():readme.append(dict(section='Sheet index',item=name,value=name[:31],row_count=meta['rows'],notes='Full source columns; primary and ALT explicitly labeled' if name.startswith(('S6','S7')) else 'Source-preserving union schema; record_type distinguishes heterogeneous records'))
    for path,meta in sorted(SOURCES.items()):readme.append(dict(section='Frozen source',item=Path(path).name,source_path=path,source_sha256=meta['sha256'],value='Read-only source'))
    for name,meta in tables.items():readme.append(dict(section='Main table',item=name,row_count=meta['rows'],value='TSV and CSV; concise Word-friendly projection; full evidence in supplementary sheets'))
    sheets['README']=emit(BUILD/'README.tsv',readme)
    sheets={name:sheets[name] for name in FULL_NAMES}
    return sheets,tables

def typed(value,column):
    if value=='':return None
    if value in ('True','False'):return value=='True'
    # IDs, version numbers, accession chains and source quotations remain literal text.
    if re.search(r'(^|_)id(_|$)',column.lower()) or column.lower().endswith(('_key','_version','_sha256')) or any(k in column.lower() for k in ('accession','taxon','seed','doi')):return value
    if re.fullmatch(r'[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?',value):
        n=float(value)
        if math.isfinite(n):return int(n) if re.fullmatch(r'[+-]?\d+',value) and abs(n)<2**53 else n
    return value

def artifact_shell(sheets):
    payload=[]
    for name,meta in sheets.items():
        with Path(meta['path']).open(newline='') as f:
            r=csv.DictReader(f,delimiter='\t');sample=[]
            for _,row in zip(range(3),r):sample.append([typed(row[c],c) for c in meta['columns']])
        payload.append(dict(name=name[:31],fullName=name,columns=meta['columns'],sample=sample))
    (BUILD/'payload.json').write_text(json.dumps(payload,ensure_ascii=False))
    modules=BUILD/'node_modules'
    if not modules.exists():modules.symlink_to(RUNTIME/'node_modules',target_is_directory=True)
    code=r'''
import fs from 'node:fs/promises';
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
const defs=JSON.parse(await fs.readFile('payload.json','utf8'));
const wb=Workbook.create();
for (let i=0;i<defs.length;i++){
 const d=defs[i], sh=wb.worksheets.add(d.name), n=d.columns.length;
 sh.showGridLines=false;
 sh.getRangeByIndexes(1,1,1,n).format.borders={bottom:{style:'thin',color:'#CAD3DD'}};
 sh.getRange('B2').values=[[d.fullName]];
 sh.getRange('B3').values=[[d.name]];
 sh.getRangeByIndexes(4,1,1,n).values=[d.columns];
 if(d.sample.length)sh.getRangeByIndexes(5,1,d.sample.length,n).values=d.sample;
 const used=sh.getRangeByIndexes(1,1,Math.max(7,d.sample.length+4),n);
 used.format.font={name:'Helvetica Neue',size:10};used.format.verticalAlignment='center';used.format.columnWidth=22;used.format.rowHeight=14;
 sh.getRange('B2').format.font={name:'Helvetica Neue',size:14};sh.getRange('B2').format.rowHeight=22;
 sh.getRange('A1:A9').format.columnWidth=2.83203125;
 const head=sh.getRangeByIndexes(4,1,1,n);head.format.fill='#F2F2F2';head.format.font.bold=true;head.format.wrapText=true;head.format.rowHeight=70;head.format.horizontalAlignment='center';
 sh.freezePanes.freezeRows(5);sh.freezePanes.freezeColumns(3);
 const table=sh.tables.add(sh.getRangeByIndexes(4,1,d.sample.length+1,n),true,'Gate3Data'+i);table.showFilterButton=true;table.style='TableStyleLight1';head.format.font.color='#1F2933';
 const preview=await wb.render({sheetName:d.name,range:'B2:H8',scale:1,format:'png'});
 await fs.writeFile('preview_'+i+'.png',new Uint8Array(await preview.arrayBuffer()));
}
wb.recalculate();
const out=await SpreadsheetFile.exportXlsx(wb);await out.save('shell.xlsx');
console.log(JSON.stringify({sheets:defs.length,layout:'artifact-tool',sampleRows:3}));
'''
    log=BUILD/'artifact_layout.log'
    with log.open('w') as f:subprocess.run([str(NODE),'--input-type=module','-e',code],cwd=BUILD,check=True,stdout=f,stderr=subprocess.STDOUT,timeout=180)

def colname(n):
    out=''
    while n:n,k=divmod(n-1,26);out=chr(65+k)+out
    return out

def expand_workbook(sheets):
    shell=BUILD/'shell.xlsx';dest=SUPP/'Supplementary_Tables_S1_to_S8.xlsx'
    with zipfile.ZipFile(shell) as zin,zipfile.ZipFile(dest,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as zout:
        for item in zin.infolist():
            match=re.fullmatch(r'xl/worksheets/sheet(\d+)\.xml',item.filename)
            if match:
                idx=int(match[1])-1;meta=list(sheets.values())[idx];raw=zin.read(item.filename).decode();root=ET.fromstring(raw)
                data=root.find('{'+NS+'}sheetData');prefix_rows=[x for x in data if int(x.attrib['r'])<=5]
                style_by_col={}
                for row in data:
                    if row.attrib.get('r')=='6':
                        for c in row:style_by_col[re.sub(r'\d','',c.attrib['r'])]=c.attrib.get('s','0')
                old=re.search(r'<(?:\w+:)?sheetData(?: [^>]*)?>.*?</(?:\w+:)?sheetData>',raw,re.S)
                if not old:raise RuntimeError('Unexpected artifact worksheet XML layout')
                last=colname(len(meta['columns'])+1)+str(meta['rows']+5)
                before=raw[:old.start()];after=raw[old.end():]
                if re.search(r'<(?:\w+:)?dimension\b',before):
                    before=re.sub(r'(<(?:\w+:)?dimension[^>]* ref=")[^"]*',lambda m:m[1]+'B2:'+last,before)
                else:
                    boundary=before.index('>',before.index('<x:worksheet'))+1
                    before=before[:boundary]+f'<x:dimension ref="B2:{last}"/>'+before[boundary:]

                with zout.open(item.filename,'w',force_zip64=True) as output:
                    output.write(before.encode());output.write(b'<x:sheetData>')
                    for row in prefix_rows:output.write(ET.tostring(row,encoding='utf-8'))
                    with Path(meta['path']).open(newline='') as f:
                        reader=csv.DictReader(f,delimiter='\t')
                        for rownum,row in enumerate(reader,6):
                            bits=[f'<x:row r="{rownum}" ht="14" customHeight="1">']
                            for j,c in enumerate(meta['columns'],2):
                                v=typed(row[c],c)
                                if v is None:continue
                                coord=colname(j)+str(rownum);style=style_by_col.get(colname(j),'0')
                                if isinstance(v,bool):bits.append(f'<x:c r="{coord}" s="{style}" t="b"><x:v>{int(v)}</x:v></x:c>')
                                elif isinstance(v,(int,float)):bits.append(f'<x:c r="{coord}" s="{style}" t="n"><x:v>{v!r}</x:v></x:c>')
                                else:
                                    text=str(v)
                                    if len(text)>32767:raise ValueError(f'Excel cell length limit: {meta["path"]} {coord}')
                                    # Preserve literal source text without formula interpretation.
                                    text=re.sub('[\\x00-\\x08\\x0b\\x0c\\x0e-\\x1f]','',text)
                                    bits.append(f'<x:c r="{coord}" s="{style}" t="inlineStr"><x:is><x:t xml:space="preserve">{escape(text)}</x:t></x:is></x:c>')
                            bits.append('</x:row>');output.write(''.join(bits).encode())
                    output.write(b'</x:sheetData>');output.write(after.encode())
            elif re.fullmatch(r'xl/tables/table\d+\.xml',item.filename):
                raw=zin.read(item.filename).decode();table_root=ET.fromstring(raw)
                # Artifact table name deterministically ties it to the sheet index.
                idx=int(table_root.attrib['name'].replace('Gate3Data',''));meta=list(sheets.values())[idx]
                ref='B5:'+colname(len(meta['columns'])+1)+str(meta['rows']+5)
                raw=re.sub(r' ref="[^"]*"',f' ref="{ref}"',raw)
                zout.writestr(item.filename,raw)
            else:zout.writestr(item.filename,zin.read(item.filename))
    return dest

def verify_workbook(path,sheets):
    result=[]
    with zipfile.ZipFile(path) as z:
        shared=[''.join(n.itertext()) for n in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        assert z.testzip() is None
        for i,(name,meta) in enumerate(sheets.items(),1):
            seen=0;headers=[];data_count=0
            with z.open(f'xl/worksheets/sheet{i}.xml') as f,Path(meta['path']).open(newline='') as original:
                source_rows=csv.DictReader(original,delimiter='\t')
                for event,node in ET.iterparse(f,events=['end']):
                    if node.tag=='{'+NS+'}row':
                        n=int(node.attrib['r'])
                        if n==5:headers=[shared[int(c.find('{'+NS+'}v').text)] if c.attrib.get('t')=='s' else ''.join(c.itertext()) for c in node]
                        if n>=6:
                            data_count+=1;source=next(source_rows)
                            cells={re.sub(r'\d','',c.attrib['r']):c for c in node}
                            for j,column in enumerate(meta['columns'],2):
                                expected=typed(source[column],column);cell=cells.get(colname(j))
                                if expected is None:assert cell is None or not ''.join(cell.itertext());continue
                                assert cell is not None,(name,n,column,'missing')
                                kind=cell.attrib.get('t','n');value=''.join(cell.itertext())
                                actual=shared[int(value)] if kind=='s' else (value=='1' if kind=='b' else (float(value) if kind=='n' else value))
                                if isinstance(expected,(int,float)) and not isinstance(expected,bool):assert actual==expected,(name,n,column,actual,expected)
                                else:assert actual==expected,(name,n,column,'literal mismatch')
                        node.clear()
            assert headers==meta['columns'],(name,'headers')
            assert data_count==meta['rows'],(name,data_count,meta['rows'])
            result.append(dict(sheet=name[:31],full_name=name,rows=data_count,columns=len(headers),source_table_sha256=sha(meta['path'])))
    return result

def main():
    for p in (TABLES,SUPP,BUILD):p.mkdir(parents=True,exist_ok=True)
    sheets,tables=prepare_sheets()
    artifact_shell(sheets);book=expand_workbook(sheets)
    formatter=Path('/Users/zy/.codex/plugins/cache/openai-primary-runtime/spreadsheets/26.1214.11506/skills/spreadsheets/container_tools/set_default_font.py')
    args=[sys.executable,str(formatter),str(book),'--middle','--print-support','README']
    for name in FULL_NAMES[1:]:args.extend(['--print-input',name[:31]])
    with (BUILD/'saved_style.log').open('w') as log:subprocess.run(args,check=True,stdout=log,stderr=subprocess.STDOUT,timeout=180)
    verified=verify_workbook(book,sheets)
    readme=['# Supplementary tables S1–S8','', 'The workbook packages frozen Gate0–Gate2 evidence. It adds no new inference and changes no historical files.','', '| Worksheet | Full requested title | Data rows | Columns |','|---|---|---:|---:|']
    for r in verified:readme.append(f'| {r["sheet"]} | {r["full_name"]} | {r["rows"]:,} | {r["columns"]} |')
    readme+=['','NA means unavailable or not evaluable. It is never replaced by zero. QUANTIFIED_NS requires an explicit contrast test; unreported or untested proteins remain distinct.','', 'Participant totals must not be summed across overlapping cohorts, shared controls, longitudinal visits, repeated platforms or technical replicates. Table1 retains each frozen cohort/comparison-platform row and its original sample counts.','', 'S1 screening stages overlap and are separately labeled. S2 preserves historical23-anchor and5-waiver audits alongside the Gate2 same-gene Canf1/OBP2B correction. The correction does not rewrite earlier Tier3 records or rerun old permutations. S3 includes both tracks, all explicitly labeled source scopes and all core-positive rows plus LOSO. S4 keeps all permutation and compartment tests, including NA and nonsignificant results. S5 retains all41 target master records and82 full dual-track clinical-guide records. S6/S7 retain every primary and alternate record. S8 preserves all threshold offsets and separates unverified external-index values from benchmark truth.','', 'The workbook is a static scientific data package. Full-length surface values remain full-length proxies when mature boundaries are unverified. LOW is a sequence-rule label, not clinical assay validation. Predicted regions are not experimentally mapped epitopes. Compartment associations do not prove tissue origin. Total protein concentration times STT is a wetting proxy and does not establish individual or protein-specific flux.','', 'Three main tables are available as TSV and CSV in ../tables/. The workbook README lists every frozen source path and SHA256. Long-table cells retain their source values; use the formula bar to inspect long strings.','']
    (SUPP/'README.md').write_text('\n'.join(readme))
    receipt=dict(workbook=rel(book),workbook_sha256=sha(book),sheets=verified,main_tables={n:dict(rows=m['rows'],columns=len(m['columns'])) for n,m in tables.items()},source_files=list(SOURCES.values()),authoring='Artifact-tool formatted shell; standard-library bounded-memory OOXML row expansion; source values only; no historical writes',verification='ZIP CRC, XML parse, exact header vectors, every data-cell typed value and all-row counts passed')
    (SUPP/'gate3_table_source_coverage.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps(dict(main_tables=receipt['main_tables'],sheets=[dict(sheet=r['sheet'],rows=r['rows']) for r in verified],workbook_sha256=receipt['workbook_sha256']),indent=2))
def presentation_only():
    TABLES.mkdir(exist_ok=True)
    out=main_tables(read('data/processed/gate2/translational_triage_master.tsv'),read('data/processed/gate2/veterinary_clinical_assay_guide.tsv'),read('data/processed/cohort_registry.tsv'),read('data/processed/gate1_5/new_cohort_registry.tsv'),read('data/processed/gate1/study_design_audit.tsv'),read('data/processed/gate1_5/legacy_evidence_scope_audit.tsv'))
    print(json.dumps({k:v['rows']for k,v in out.items()}))
if __name__=='__main__':
    if '--full-workbook'in sys.argv:main()
    else:presentation_only()
