"""Gate1.5 bounded historical-candidate rescue; no historical writes, no inferred NS."""
from pathlib import Path
import json,hashlib,re,xml.etree.ElementTree as ET
import pandas as pd
ROOT=Path(__file__).resolve().parents[1];P=ROOT/'data/processed';OUT=P/'gate1_5';OUT.mkdir(exist_ok=True)
WHITE={'10.1167/iovs.67.10.8','10.3390/ijms232315239','10.3389/fphar.2021.787193','10.3390/ijms23073714','10.1186/s12886-026-04958-8','10.1038/s41598-023-50342-7','10.3390/metabo13111125','10.1167/tvst.9.13.8'}
REGCOLS=['cohort_id','parent_study_id','doi_or_accession','source_accession','cohort_status','subtype_group','disease_subtype','n_cases','n_controls','subtype_definition','healthy_control_verified','human_tear_verified','lcms_discovery_verified','bidirectional_verified','n_sig_up','n_sig_down','n_quantified_ns','n_not_reported','reporting_scope','full_table_verified','full_table_evidence','source_threshold','threshold_evidence','source_metadata_path','source_metadata_sha256','source_table_path','source_table_sha256','notes']
LONGCOLS=['cohort_id','parent_study_id','subtype_group','protein_id_raw','gene_symbol_raw','protein_name_raw','four_state','analysis_state','observation_status','direction','fold_change_raw','log2fc','p_value','adj_p_value','source_threshold','state_evidence','full_table_verified','full_table_evidence','source_table_path','source_table_sha256','source_table_ref','ortholog_key','stable_gene_id','human_canonical_uniprot','dog_canonical_uniprot','evidence_tier','strict_pair_eligible','evidence_paths']
def js(x):return json.dumps(x,ensure_ascii=False,sort_keys=True)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def read(p):return pd.read_csv(p,sep='\t',dtype=str).fillna('')
def rel(p):return str(Path(p).relative_to(ROOT))
def source_text(p):return ' '.join(' '.join(ET.parse(p).getroot().itertext()).split())
def writeframe(rows,path,cols=None):pd.DataFrame(rows,columns=cols).to_csv(path,sep='\t',index=False)

def candidate_audit():
 old=pd.read_csv(P/'prisma_audit_ledger_gate0.csv',dtype=str).fillna('');later=pd.read_csv(P/'prisma_audit_ledger.csv',dtype=str).fillna('');last=pd.read_csv(P/'gate0_6/prisma_audit_ledger_v2.csv',dtype=str).fillna('');meta={p.get('doi') or p.get('pmcid') or 'PMID:'+p.get('id',''):p for p in json.loads((P/'literature_records.json').read_text())};latest={r['record_id']:r for r in last.to_dict('records')}
 a=set(old.loc[old.source.eq('EuropePMC')&old.layer.eq('L3_Human_DED')&~old.inclusion_status.eq('EXCLUDE'),'record_id']);b=set(later.loc[later.source.eq('EuropePMC')&later.layer.eq('L3_Human_DED')&~later.inclusion_status.eq('EXCLUDE'),'record_id']);human=a|b;px=old[old.source.eq('PRIDE')&~old.inclusion_status.eq('EXCLUDE')];ready=set(read(P/'cohort_registry.tsv').doi_or_accession)
 projects={};project_cache=[]
 for kw in ['tear','lacrimal','keratoconjunctivitis','dry eye']:
  u='https://www.ebi.ac.uk/pride/ws/archive/v2/search/projects';params={'keyword':kw,'pageSize':100,'page':0};key=hashlib.sha256((u+json.dumps(params,sort_keys=True)).encode()).hexdigest()[:24];path=ROOT/'data/raw/api_snapshots'/(key+'.json')
  for z in json.loads(path.read_text()) if path.exists() else []:
   if z.get('accession') in set(px.record_id):projects[z['accession']]=z
  project_cache.append(rel(path))
 rows=[]
 for r in old[old.record_id.isin(human)].to_dict('records'):
  k=r['record_id'];z=meta.get(k,{});abstract=re.sub('<[^>]+>',' ',z.get('abstractText',''));text=(r['title']+' '+abstract).lower();status='NEEDS_FULLTEXT_OR_PAIRWISE_TABLE_VERIFICATION';reason='Candidate-level metadata does not establish a valid bidirectional disease-versus-healthy protein table'
  if k in WHITE:status='ASSIGNED_WHITELIST_REVIEW';reason='Independent fulltext and supplement recheck by curation agent'
  elif k in ready:status='EXISTING_PARENT_NOT_NEW';reason='Already READY parent DOI; complete discovery tables can improve reporting but do not create new independent study'
  elif k=='10.3390/jcm14155525':status='RECOVERED_BIDIRECTIONAL_DISCOVERY';reason='Official S3/S4 recovered: baseline EDE and mixed versus subgroup-matched healthy controls; longitudinal followups not independent'
  elif k=='10.3390/ijms20081932':status='EXCLUDE_NO_CLEAN_HEALTHY_COMPARATOR';reason='Full methods non-SS-DED control pools normal and untreated DED subjects; no separate healthy-only shotgun contrast'
  elif k=='10.3390/ijms22010422':status='EXCLUDE_NO_HEALTHY_COMPARATOR';reason='Binocular DED-patient comparison; no independent disease-versus-healthy contrast'
  elif k=='10.1021/acs.jproteome.4c00134':status='EXCLUDE_TREATMENT_COMPARATOR_ONLY';reason='Acupuncture versus artificial tears and pre/post VDT-DED; abstract does not establish untreated DED-versus-healthy discovery contrast'
  elif 'review' in ' '.join(z.get('pubTypeList',{}).get('pubType',[])).lower():status='EXCLUDE_REVIEW';reason='Publication type review; no primary eligible cohort'
  elif re.search('tendon|supraspinatus|rotator cuff|neocartilage|cartilage|tissue engineered scaffold',r['title'],re.I):status='EXCLUDE_NON_OCULAR_TEAR_TISSUE';reason='Title/abstract identifies tendon/cartilage tissue; lexical tear is tissue rupture, not lacrimal tear fluid'
  elif re.search('metabolom|lipidom|steroid profiling|wax ester|sphingolipid|cholesteryl|fatty acid|meibum.*lipid|tear.*lipid|vitamin a|amino acid',r['title'],re.I) and not re.search('proteom',r['title'],re.I):status='EXCLUDE_NON_PROTEIN_OMICS';reason='Lipid/metabolite/small-molecule profiling, not tear-protein discovery abundance'
  elif re.search('rabbit|rat model|of mice|mouse|animal model|hawk|caiman',r['title'],re.I):status='EXCLUDE_NONHUMAN_PRIMARY_COHORT';reason='Title identifies nonhuman experimental organism; not independent human DED-versus-healthy cohort'
  elif re.search('organoid|conjunctival epithelial cells|cell-derived extracellular vesicle',r['title'],re.I):status='EXCLUDE_NON_PATIENT_TEAR_DISCOVERY';reason='Cell/organoid or therapeutic product profiling cannot substitute patient tear DED-versus-healthy protein discovery'
  elif re.search('glaucoma|retinopathy|parkinson|alzheimer|amyotrophic|keratoconus|macular degeneration|thyroid eye|nasolacrimal duct obstruction|multiple sclerosis|ocular allergy|allergy sufferers|ocular inflammation.*allergy',r['title'],re.I) and not re.search('dry eye disease|sj.gren|meibomian',r['title'],re.I):status='EXCLUDE_OTHER_DISEASE_NOT_DED';reason='Primary condition is another disease; no DED-versus-healthy phenotype contrast demonstrated'
  elif re.search('age-associated|intraday|diurnal|inter- and intra|collection methods|sampling and biomarker|workflow|protocol|spectral librar|tear fluid database|emotionally stimulated|comparison of.*mass spectrometry|core.*proteom|glycoform|glycoprotein|lacritin binding|ligands.*tear|tear film structure',r['title'],re.I):status='EXCLUDE_METHOD_BASELINE_OR_BIOCHEMISTRY';reason='Technical/baseline/biochemical study; eligible clinical DED-versus-healthy discovery table not established'
  elif not re.search('dry eye|sj.gren|meibomian|sicca|keratoconjunctivitis',text,re.I):status='EXCLUDE_NO_DED_PHENOTYPE';reason='Neither title nor indexed abstract establishes a DED/Sjogren/MGD patient phenotype'
  evidence='data/processed/literature_records.json';pmc=ROOT/'data/raw/pmc_papers'/(r['pmcid']+'_ncbi.xml')
  if pmc.exists():evidence=rel(pmc)
  rows.append({'candidate_key':k,'source':'EuropePMC','title':r['title'],'original_scope':'OLD_GATE0_HUMAN_CANDIDATE','audit_status':status,'reason':reason,'pmcid':r['pmcid'],'subtype_hint':r['disease_subtype'],'legacy_latest_status':latest.get(k,{}).get('inclusion_status',''),'source_evidence_path':evidence,'source_evidence_sha256':sha(ROOT/evidence),'indexed_abstract':abstract,'assigned_to':'curation' if k in WHITE else 'orthologs','new_independent_parent_eligible':'UNDETERMINED' if status in ['ASSIGNED_WHITELIST_REVIEW','NEEDS_FULLTEXT_OR_PAIRWISE_TABLE_VERIFICATION'] else False})
 po=OUT/'pride_project_metadata';po.mkdir(exist_ok=True)
 for r in px.to_dict('records'):
  acc=r['record_id'];p=projects.get(acc,{});path=po/(acc+'.json');path.write_text(js({'project':p,'reused_from':project_cache}));inv=P/(acc+'_file_inventory.json');files=json.loads(inv.read_text()) if inv.exists() else []
  if acc=='PXD028922':status='DED_SS_LINKED_WHITELIST_PAPER';reason='Same biological parent as fphar.2021.787193; inventory has RAW+FASTA+SDRF but no protein abundance table, so do not duplicate paper or infer NS from raw data'
  elif acc=='PXD020217':status='EXCLUDE_NON_LCMS_MALDI';reason='Human tear MALDI-TOF-MS repository; not LC-MS discovery for current rescue eligibility'
  elif re.search('sj.gren|dry eye|meibomian|keratoconjunctivitis',p.get('title',''),re.I):status='NEEDS_DESIGN_AND_PROCESSED_TABLE_VERIFICATION';reason='DED keyword alone is insufficient; require healthy contrast and bidirectional processed LC-MS discovery table'
  else:status='EXCLUDE_NO_PRIMARY_DED_HEALTHY_DESIGN';reason='Project title/description indicates baseline, methodological or non-DED condition; no target clinical DED-versus-healthy design demonstrated'
  rows.append({'candidate_key':acc,'source':'PRIDE','title':r['title'],'original_scope':'OLD_GATE0_PRIDE20','audit_status':status,'reason':reason,'pmcid':'','subtype_hint':r['disease_subtype'],'legacy_latest_status':latest.get(acc,{}).get('inclusion_status',''),'source_evidence_path':rel(path),'source_evidence_sha256':sha(path),'indexed_abstract':p.get('projectDescription',''),'assigned_to':'orthologs','new_independent_parent_eligible':False,'file_inventory_path':rel(inv),'file_inventory_sha256':sha(inv) if inv.exists() else '', 'processed_candidate_files_json':js([x['fileName'] for x in files if re.search(r'\.(?:txt|tsv|csv|xls|xlsx|zip)$',x.get('fileName',''),re.I) and not x.get('fileName','').endswith('.sdrf.tsv')])})
 writeframe(rows,OUT/'candidate_audit.tsv')
 receipt={'requested_human_candidates':180,'actual_old_gate0_human_candidates':len(a),'gate05_additional_keys':sorted(b-a),'actual_bounded_human_union':len(human),'pride_candidates':len(px),'human_candidate_keys':sorted(human),'pride_candidate_keys':sorted(px.record_id),'denominator_difference_explanation':'Historical machine-readable Gate0 L3 nonexcluded EuropePMC set contains179, not180; Gate0.5 adds no new keys. No invented record added to force requested count. All8 explicitly prioritized white-list DOIs already belong to this bounded set.','source_hashes':{rel(f):sha(f) for f in [P/'prisma_audit_ledger_gate0.csv',P/'prisma_audit_ledger.csv',P/'gate0_6/prisma_audit_ledger_v2.csv']},'audit_status_counts':pd.DataFrame(rows).audit_status.value_counts().to_dict()};(OUT/'candidate_coverage_receipt.json').write_text(js(receipt));return rows

def extract_jcm():
 base=OUT/'other_candidates/PMC12347701/unpacked/jcm-3707309-supplementary';s3=base/'Supplementary data S3.xlsx';s4=base/'Supplementary data S4.xlsx';s1=base/'Supplementary data S1.xlsx';xml=ROOT/'data/raw/pmc_papers/PMC12347701_ncbi.xml';threshold="Student's two-sided t-test p<0.05 after log2 iBAQ,70% valid values in at least one group, normal-distribution imputation(width0.2/downshift1.8); protein-IDFDR0.01 is separate"
 registry=[];long=[];directionproof=[]
 for sh3,sh4,code,sub,group,nc,nh in [('DRY & CTRL','DRY vs. CTRL','DRY','C','DES',35,23),('DRYlip & CTRL','DRYlip vs. CTRL','DRYlip','B','DRYlip',15,15),('DRYaqlip vs. CTRL','DRYaqlip vs. CTRL','DRYaqlip','C','DRYaqlip',12,12)]:
  q=pd.read_excel(s3,sheet_name=sh3,header=2,dtype=object).fillna('');st=pd.read_excel(s4,sheet_name=sh4,header=4,dtype=object).fillna('');q=q[q['Protein IDs'].astype(str).ne('')];st=st[st['Protein IDs'].astype(str).ne('')];tests={str(r.iloc[0]):(i,r) for i,r in st.iterrows()};co='JCM2025_'+code+'_T1'
  ctrl=[c for c in st if str(c).startswith('CTRL_T1_')];case=[c for c in st if str(c).startswith(group+'_T1_')];assert len(ctrl)==nh and len(case)==nc
  for _,r in st.iterrows():
   fc=pd.to_numeric(r.iloc[4],errors='coerce')
   if pd.notna(fc):
    difference=pd.to_numeric(r[case],errors='coerce').mean()-pd.to_numeric(r[ctrl],errors='coerce').mean();assert abs(fc-difference)<0.0002
  directionproof.append({'cohort_id':co,'source_column':'Log2 difference','verified_orientation':'mean(Disease_T1_log2intensity)-mean(Control_T1_log2intensity)','n_numeric_differences_checked':sum(pd.to_numeric(st.iloc[:,4],errors='coerce').notna()),'sample_header_counts':{'disease':nc,'healthy':nh}})
  for i,r in q.iterrows():
   pid=str(r['Protein IDs']);test=tests.get(pid);state='NOT_DETECTED_OR_NOT_REPORTED';pv='';fc='';ob='QUANTIFIED_NO_CONTRAST_TEST';state_ev='Protein in full measured S3 table; no reported baseline-T1 contrast test in S4. No inference of nonsignificance.';sp=s3;ref=f'{sh3}!row{i+4}'
   if test:
    si,sr=test;pv=sr.iloc[3];fcnum=pd.to_numeric(sr.iloc[4],errors='coerce');pnum=pd.to_numeric(pv,errors='coerce');sp=s4;ref=f'{sh4}!row{si+6}'
    if pd.notna(pnum) and pnum>=.05:state='QUANTIFIED_NS';ob='QUANTIFIED_TESTED_NS';fc='' if pd.isna(fcnum) else str(fcnum);state_ev='Actual baseline-T1 p>=0.05 in S4, protein quantified in S3 and source log2-intensity matrix; original significance threshold p<0.05'
    elif pd.notna(pnum) and pnum<.05 and pd.notna(fcnum) and fcnum!=0:state='SIG_UP' if fcnum>0 else 'SIG_DOWN';ob='QUANTIFIED_TESTED_SIGNIFICANT';fc=str(fcnum);state_ev='Actual baseline-T1 p<0.05 and source signed log2 difference; orientation verified against all source case/control mean log2 intensities'
    else:ob='QUANTIFIED_TEST_RESULT_INCOMPLETE';state_ev='Measured source protein without complete numeric baseline significance/direction result; not treated NS'
   row={'cohort_id':co,'parent_study_id':'10.3390/jcm14155525','subtype_group':sub,'protein_id_raw':pid,'gene_symbol_raw':str(r['Gene names']),'protein_name_raw':str(r['Protein names']),'four_state':state,'analysis_state':{'QUANTIFIED_NS':'MEASURED_NS','NOT_DETECTED_OR_NOT_REPORTED':'NOT_REPORTED'}.get(state,state),'observation_status':ob,'direction':'UP' if state=='SIG_UP' else ('DOWN' if state=='SIG_DOWN' else 'NOT_APPLICABLE'),'fold_change_raw':'','log2fc':fc,'p_value':str(pv),'adj_p_value':'','source_threshold':threshold,'state_evidence':state_ev,'full_table_verified':True,'full_table_evidence':rel(s3),'source_table_path':rel(sp),'source_table_sha256':sha(sp),'source_table_ref':ref,'source_statistical_table_scope':'Union of proteins significant at any of three timepoints; baseline NS only actual reported p, never measured-table subtraction','baseline_only':True}
   long.append(row)
  rr=[r for r in long if r['cohort_id']==co];counts=pd.Series([r['four_state'] for r in rr]).value_counts().to_dict();assert counts.get('SIG_UP',0)>0 and counts.get('SIG_DOWN',0)>0
  registry.append({'cohort_id':co,'parent_study_id':'10.3390/jcm14155525','doi_or_accession':'10.3390/jcm14155525','source_accession':'PMC12347701','cohort_status':'NEW_ELIGIBLE','subtype_group':sub,'disease_subtype':{'B':'Human-EDE/MGD','C':'Human-Mixed-DED'}[sub],'n_cases':nc,'n_controls':nh,'subtype_definition':'DRYlip:TBUT<=10s,SchirmerI>10mm,OSDI>=22; DRYaqlip:TBUT<=10s,2<=SchirmerI<=5mm,OSDI>=22; DRY total includes unclassified/mixed subjects, not pureADDE','healthy_control_verified':True,'human_tear_verified':True,'lcms_discovery_verified':True,'bidirectional_verified':True,'n_sig_up':counts.get('SIG_UP',0),'n_sig_down':counts.get('SIG_DOWN',0),'n_quantified_ns':counts.get('QUANTIFIED_NS',0),'n_not_reported':counts.get('NOT_DETECTED_OR_NOT_REPORTED',0),'reporting_scope':'discovery_bidirectional','full_table_verified':True,'full_table_evidence':rel(s3),'source_threshold':threshold,'threshold_evidence':rel(xml)+'#Methods2.6','source_metadata_path':rel(xml),'source_metadata_sha256':sha(xml),'source_table_path':rel(s4),'source_table_sha256':sha(s4),'notes':'Baseline T1 only; healthy subset counts verified in S1 and matrix sample headers. DRY total and DRYaqlip/DRYlip share DOI and participants/controls; never independent votes. S3 full measurement table; S4 only any-time significant union, so missing T1 tests not NS.'})
 (OUT/'other_candidates/jcm_direction_orientation_receipt.json').write_text(js(directionproof));writeframe(registry,OUT/'other_candidates/jcm_registry.tsv',REGCOLS);writeframe(long,OUT/'other_candidates/jcm4state_source.tsv');return registry,long

def main():
 import argparse
 ap=argparse.ArgumentParser();ap.add_argument('--audit-only',action='store_true');args=ap.parse_args();candidate_audit();extract_jcm()
 from gate1_5_candidate_closure import close
 close()
 if args.audit_only:return
 from gate1_5_compile import compile_outputs
 compile_outputs(remap=True)
if __name__=='__main__':main()
