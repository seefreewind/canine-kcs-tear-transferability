"""Source-table curation only; no statistical integration or inferred effect sizes."""
from pathlib import Path
import json,hashlib,re,shutil
import pandas as pd
from lxml import etree
from common import ROOT,OUT,RAW
COLS='cohort_id doi_or_accession species layer disease_subtype contrast_standardized protein_id_raw gene_symbol_raw protein_name_raw direction log2fc fold_change_raw p_value adj_p_value is_significant source_table_ref'.split()
def xml(pmc):
 ps=list((RAW/'pmc_papers').glob(pmc+'*.xml'))+list((RAW/'supplements_v2/xml').glob(pmc+'.xml'))
 return next((p for p in ps if not p.name.startswith('._')),None)
def rows(root,tid):
 t=root.xpath('.//table-wrap[@id="'+tid+'"]')[0]
 return [[' '.join(c.itertext()).strip() for c in tr if etree.QName(c).localname in ['td','th']] for tr in t.findall('.//tr')]
def main():
 target=OUT/'curated_cohorts';target.mkdir(exist_ok=True); registry=[];evidence=[]
 def add(cid,doi,pmc,tid,species,layer,subtype,cases,controls,sampling,platform,normal,contrast,data,notes=''):
  p=xml(pmc)
  if not p or not data:return
  sha=hashlib.sha256(p.read_bytes()).hexdigest();reference=str(p.relative_to(ROOT))+'#'+tid
  rr=[]
  for rownum,(protein,gene,name,direction,fc,pv,qv,sig) in enumerate(data,1):
   rr.append(dict(zip(COLS,[cid,doi,species,layer,subtype,contrast,protein,gene,name,direction,'',fc,pv,qv,sig,reference+':row'+str(rownum)])))
  pd.DataFrame(rr,columns=COLS).drop_duplicates().to_csv(target/(cid+'.tsv'),sep='\t',index=False)
  registry.append(dict(cohort_id=cid,doi_or_accession=doi,inclusion_status='INCLUDE_READY',species=species,layer=layer,disease_subtype=subtype,n_cases=cases,n_controls=controls,sampling_method=sampling,platform=platform,normalization_basis=normal,contrast_standardized=contrast,source_path=str(p.relative_to(ROOT)),source_sha256=sha,extracted_protein_count=len(rr),independence_group=doi,notes=notes))
  evidence.append(dict(cohort_id=cid,source_path=str(p.relative_to(ROOT)),sha256=sha,table_id=tid,notes=notes))
 dog='Canis lupus familiaris';human='Homo sapiens'
 p=xml('PMC4689550'); r=etree.parse(str(p));dat=[]
 for t in rows(r,'pone.0144242.t001')[1:]:
  if len(t)>=6:dat.append((t[2],t[5] if t[5]!='N/A' else '',t[1],'DETECTED_BASELINE','','','',''))
 add('Winiarczyk2015_baseline','10.1371/journal.pone.0144242','PMC4689550','pone.0144242.t001',dog,'L1_Baseline','Canine-Baseline',0,6,'Schirmer strip','1DE-MALDI-TOF-MS/MS','identification_only','Healthy baseline detection',dat,'Raw source accession species heterogeneous; preserve raw IDs, mapping must check species. No disease comparison.')
 p=xml('PMC9768899');r=etree.parse(str(p));dat=[]
 for t in rows(r,'Tab1')[1:]:
  if len(t)>=6:dat.append(('','',t[1],'DETECTED_BASELINE','','','',''))
 add('Ritchoo2022_baseline','10.1186/s12917-022-03543-7','PMC9768899','Tab1',dog,'L1_Baseline','Canine-Baseline',0,16,'Schirmer strip / capillary / sponge','2DE-LC-MS/MS','relative_abundance','Healthy baseline detection',dat,'16 healthy dogs; pools of four. Identification table of selected method-sensitive spots, not full-spectrum background.')
 p=xml('PMC8304416');r=etree.parse(str(p));dat=[]
 for t in rows(r,'T1')[1:]:
  if len(t)>=9 and t[0].isdigit():dat.append(('','',t[1],{'Upregulated':'UP','Downregulated':'DOWN'}[t[-3]],'',t[-1],'','true'))
 add('Sussadee2021_KCS','10.14202/vetworld.2021.1711-1717','PMC8304416','T1',dog,'L2_Canine_Disease','Canine-KCS',13,15,'Schirmer strip','2DE-MS (instrument not specified)','relative_abundance','Disease vs. Healthy Control',dat,'Group-pooled tears; triplicate gels are technical repeats. Spot rows retained, duplicated protein names are distinct numbered source spots. CsA table compares treatment to healthy, NOT Post-CsA vs Pre-CsA; no paired treatment FC reconstructed.')
 p=xml('PMC10606780');r=etree.parse(str(p));dat=[]
 for t in rows(r,'ijms-24-15115-t001')[1:]:
  if len(t)==5:
   try:fc=float(t[4]);dat.append((t[0],t[2],t[1],'UP' if fc>1 else 'DOWN' if fc<1 else 'UNCHANGED',t[4],t[3],'','true'))
   except ValueError:pass
 add('MGD2023_LFQ','10.3390/ijms242015115','PMC10606780','ijms-24-15115-t001',human,'L3_Human_DED','Human-EDE/MGD',10,11,'Schirmer strip','LC-MS/MS-LFQ','relative_abundance','Disease vs. Healthy Control',dat,'Selected differential protein list; Table 3 sample counts, methods 4.2/4.3. Ratios are MGD/control, not log2FC.')
 p=xml('PMC5727318');r=etree.parse(str(p))
 for group,subtype,n in [('DE','Human-ADDE/SS-DED',7),('MGD','Human-EDE/MGD',12)]:
  dat=[]
  for t in rows(r,'Tab3')[1:]:
   if len(t)==8 and set([t[5],t[6]])==set([group,'CT']):
    # FOLD is highest/lowest; retain original and report orientation without reconstructing ratios.
    dat.append((t[0],t[2],t[1],'UP' if t[5]==group else 'DOWN','','',t[3],'true'))
  add('Soria2017_'+group,'10.1038/s41598-017-17536-2','PMC5727318','Tab3',human,'L3_Human_DED',subtype,n,18,'capillary','LC-MS/MS-LFQ','relative_abundance','Disease vs. Healthy Control',dat,'Only explicit disease/control highest-lowest pairs included. FOLD (highest/lowest) omitted from standardized ratio field; q value is omnibus across three groups, not a pairwise contrast p value. ADDE defined by Schirmer ≤5mm; shared controls and independence_group prevent double counting.')
 p=xml('PMC4951640');r=etree.parse(str(p))
 for group,subtype,col in [('DRYaq','Human-ADDE/SS-DED',8),('DRYlip','Human-EDE/MGD',6),('DRYaqlip','Human-Mixed-DED',10)]:
  dat=[]
  for t in rows(r,'t2')[3:]:
   if len(t)>=12 and t[col] in ['decrement','increment']:
    dat.append(('',t[0],t[0],'UP' if t[col]=='increment' else 'DOWN','',t[col+1],'','true'))
  add('Perumal2016_'+group,'10.1038/srep29629','PMC4951640','t2',human,'L3_Human_DED',subtype,20,20,'Schirmer strip','LC-MS/MS-LFQ + targeted AIMS','relative_abundance','Disease vs. Healthy Control',dat,'Table 3: each group 10 male +10 female. Equal 2.5µg/person pooled to50µg, technical triplicates. Only explicitly reported significant directions extracted; non-significance is not recoded UNCHANGED. Source p=0.0000 retained as printed, not exact zero. Targeted verification subset, not full background.')
 p=xml('PMC5264463');r=etree.parse(str(p));dat=[]
 for t in rows(r,'Tab5')[1:]:
  if len(t)>=6:dat.append(('',t[1],t[2],'UP','','','','true'))
 add('pSS2017_tears','10.1186/s13075-017-1228-x','PMC5264463','Tab5',human,'L3_Human_DED','Human-ADDE/SS-DED',11,11,'Schirmer strip','LC-MS/MS-DDA (Q Exactive)','relative_abundance (MS2 TIC)','Disease vs. Healthy Control',dat,'Top five tear proteins only; full 197-protein list is Table S3. Methods/results state 11 tear cases +11 tear controls. Do not substitute saliva n20/n32 or EV-pooled n11/n5.')
 # GVHD supplementary Table S3 only; keratoconus/S1 and pterygium/S2 are excluded.
 inv=pd.read_csv(OUT/'supplements_v2_inventory.tsv',sep='\t',dtype=str).fillna('') if (OUT/'supplements_v2_inventory.tsv').exists() else pd.DataFrame()
 if len(inv):
  hit=inv[(inv.doi=='10.1186/s12014-020-09307-5') & inv.path.str.contains('MOESM3_ESM.xlsx',regex=False)]
  if len(hit):
   sp=ROOT/hit.iloc[0]['path'];frame=pd.read_excel(sp,header=0).fillna('');dat=[]
   for rr in frame.itertuples(index=False,name=None):
    if len(rr)!=9 or str(rr[1]).startswith('CON__'):continue
    try:
     pv=float(rr[8]);a0=float(rr[4]);a1=float(rr[5])
    except (ValueError,TypeError):continue
    if pv<0.05:dat.append((str(rr[2]),str(rr[0]),str(rr[3]),'UP' if a1>a0 else 'DOWN' if a1<a0 else 'UNCHANGED','',str(rr[8]),'','true'))
   add('GVHD2020_TableS3','10.1186/s12014-020-09307-5','PMC7720622','Table S3',human,'L3_Human_DED','Human-Mixed-DED',10,6,'eye flush','LC-MS/MS-LFQ (LTQ Orbitrap Velos)','relative_abundance (log2 transformed)','Disease vs. Healthy Control',dat,'Severe dry eye related to chronic ocular GVHD; retained in GVHD stratum, not assumed pure ADDE. Directions from published mean log2 abundances; no FC reconstructed. Only source nominal p<0.05 rows; CON__-leading contaminant groups excluded. Distinct controls6; cases10 from methods.')
   sha=hashlib.sha256(sp.read_bytes()).hexdigest();registry[-1]['source_path']=str(sp.relative_to(ROOT));registry[-1]['source_sha256']=sha
   cp=target/'GVHD2020_TableS3.tsv';dd=pd.read_csv(cp,sep='\t',dtype=str).fillna('');dd['source_table_ref']=[str(sp.relative_to(ROOT))+'#Table S3:row'+str(i+1) for i in range(len(dd))];dd.to_csv(cp,sep='\t',index=False)
   evidence.append(dict(cohort_id='GVHD2020_TableS3',source_path=str(sp.relative_to(ROOT)),sha256=sha,table_id='Table S3',notes='Only GVHD worksheet; source means already log2 transformed.'))
 # Yogo Results3.3/3.5 explicitly reports named protein directions; Table3 alone is identification-only.
 add('Yogo2026_KCS_direction','10.3390/ani16020160','PMC12837657','animals-16-00160-t003',dog,'L2_Canine_Disease','Canine-KCS',7,5,'Schirmer strip','2DE-MALDI-TOF-MS','relative_abundance (normalized spot volumes)','Disease vs. Healthy Control',[
 ('P49822','','Serum albumin','UP','','','',''),
 ('Q9XSJ6','','Lactotransferrin isoform 1','UP','','','',''),
 ('A0A5F4C7V2','','Immunoglobulin gamma heavy chain C','UP','','','','')
 ],'Qualitative direction only from Results3.3 and3.5, linked to Table3 identification IDs. Methods2.3 normalizedspotvolumes; no per-proteinFC or p values reported. Do not apply identification Mascot p<0.05 to differential expression. Canf1/LYZ have no unambiguous named disease direction and are omitted. Whole protein concentration30.7±13.5vs11.5±1.8mg/mL, MWU p<0.032 (Results3.1), not protein-specific; estimated totalflux0.64 is descriptive with no test.')
 # Treatment directions explicitly stated in Results, independently of Table1 healthy-control labels.
 add('Sussadee2021_CsA','10.14202/vetworld.2021.1711-1717','PMC8304416','T1',dog,'L2_Canine_Disease','Canine-CsA',10,13,'Schirmer strip','2DE-MS (instrument not specified)','relative_abundance','Post-CsA vs. Pre-CsA/KCS',[
 ('','HSPB1','Heat shock protein beta-1','DOWN','','','',''),
 ('','S100A12','Protein S100-A12','DOWN','','','','')
 ],'Methods: G3=10of13G2KCS dogs; 2%CsA twice daily45days. Group-pooled source comparison; no individual paired protein measurements. Results explicitly HSPB1 higher inKCS thanCsA, S100A12 onlyKCS/absentCsA. No globalANOVA p reused as pairwise treatmentp. LYZ and keratins not inferred. Same independence_group as KCS cohort; cannot count as a new independent KCS study. Group/time/technical-pool confounding precludes causal pharmacodynamic effect estimation.')
 # Explicit canine diabetes negative control; Table2 Rt denominator is healthy control.
 p=xml('PMC7766195');r=etree.parse(str(p));dat=[]
 for t in rows(r,'animals-10-02416-t002')[1:]:
  if len(t)>=12 and re.match(r'^[DU][0-9]+$',t[0]):
   dat.append((t[2],'',t[1],'UP' if t[0].startswith('U') else 'DOWN',t[-2],t[-1],'','true'))
 add('Winiarczyk2020_diabetes','10.3390/ani10122416','PMC7766195','animals-10-02416-t002',dog,'L2_Canine_Disease','Canine-NonKCS-Control',15,13,'Schirmer strip','2DE-MALDI-TOF-MS','relative_abundance (normalized spot volume)','Disease vs. Healthy Control',dat,'NonKCS diabetic dogs; ocular pathology excluded. SourceTable2 explicitly Rt=groupmeans relative spotvolume with healthycontrol denominator. RawcrossspeciesMASCOT IDs and annotationprovenance preserved; do notforce to caninetaxon. Methods erroneous total43dogs conflicts with final15+13; final analyzed samplecounts reproduced from Results.')
 # pSS2019 Table4 footnote incorrectly mentions saliva; tear identity independently verified in Results paragraph.
 add('pSS2019_tears_selected','10.1186/s13075-019-1961-4','PMC6670195','Tab4',human,'L3_Human_DED','Human-ADDE/SS-DED',10,10,'Schirmer strip','LC-MS/MS-DDA (Q Exactive)','relative_abundance (spectral counts)','Disease vs. Healthy Control',[
 ('','LMO7','LIM domain only protein 7','UP','','','',''),
 ('','HUWE1','E3 ubiquitin-protein ligase HUWE1','UP','','','',''),
 ('','TPD52','Tumour protein D52','UP','','','','')
 ],'Results explicitly LCMS tear fluid15nonSSsicca,10pSS,10healthycontrols and named3UP in pSS vs BOTH healthy andsicca. Selected healthycomparison only; notcount15sicca ashealthy. Table4footnote mistakenly says wholesaliva; bodyResults,tabletitle andFig2 confirm tearfluid; preserve discrepancy. FullTableS1/S2 remains PDF requiring MinerU for fullproteinlibrary, so only3independently supported sourcegenes extracted.')
 # Healthy sex comparison supplies selected baseline detections, not a full proteome background.
 meta=json.loads((OUT/'supplements_v2_metadata.json').read_text())
 m=next((x for x in meta if x['doi']=='10.3390/ani15070904'),None)
 if m and Path(m['xml_path']).is_file():
  rr=etree.parse(str(ROOT/m['xml_path']));dat=[]
  for t in rows(rr,'animals-15-00904-t001')[1:]:
   if len(t)>=11 and t[0].isdigit():dat.append((t[2],'',t[1],'DETECTED_BASELINE','','','',''))
  add('Winiarczyk2025_sex_baseline','10.3390/ani15070904',m['pmcid'],'animals-15-00904-t001',dog,'L1_Baseline','Canine-Baseline',0,22,'Schirmer strip','2DE-MALDI-TOF-MS','relative_abundance','Healthy baseline detection',dat,'22healthy dogs11male11female; healthysexcomparison. Only8selecteddifferentialspots usedasbaselinedetections. No healthy male/female contrast repurposed as disease.')
 # Independent validation cohort; use onlyTFrows, never lacrimalfluidLFrows.
 r=etree.parse(str(xml('PMC5645331')));dat=[]
 for t in rows(r,'Tab2')[1:]:
  if len(t)==7 and t[-1]=='Up in TF':dat.append(('',t[1],t[0],'UP',t[3],t[4],'','true'))
 add('Jung2017_TF_MRM','10.1038/s41598-017-13817-y','PMC5645331','Tab2',human,'L3_Human_DED','Human-Mixed-DED',17,17,'polyester wick at lower tear meniscus','targeted LC-MRM (Agilent6490)','relative_abundance (beta-galactose peptide normalized)','Disease vs. Healthy Control',dat,'MRMassay validation17DEDvs17control fromTable1; no substitute5vs5discoverycounts. Only3UpinTFrows included; allLFacrimalglandfluidrows excluded. Polyesterwick isnotSchirmer/capillary. Relativepeptideareas normalizedtobeta-galactose peptide perMethods. Sourceprintedp0.00retainedasrounded,notexactzero.')
 # Expand pSS2019 to complete healthy-control TableS2 after parent MinerUattempt+documentedfallback.
 fp=ROOT/'mineru_output/pss2019/S2_tables.json'
 if fp.exists():
  dat=[]
  for page in json.loads(fp.read_text()):
   for row in page['rows']:
    if len(row)!=4 or row[0]=='Gene name':continue
    cells=[x.splitlines() for x in row];n=len(cells[0])
    if not all(len(c)==n for c in cells):raise ValueError('S2columnalignmentfailed')
    for token,pv,control,case in zip(*cells):
     if not re.match(r'^[A-Z0-9]+_HUMAN$',token.strip()):raise ValueError('S2sourceentrynameunexpected:'+token)
     if float(case)<=float(control):raise ValueError('S2updirectionnotconfirmed:'+token)
     dat.append((token.strip(),'',token.strip(),'UP','',pv.strip(),'','true'))
  registry[:]=[x for x in registry if x['cohort_id']!='pSS2019_tears_selected']
  evidence[:]=[x for x in evidence if x['cohort_id']!='pSS2019_tears_selected']
  add('pSS2019_tears_selected','10.1186/s13075-019-1961-4','PMC6670195','Table S2',human,'L3_Human_DED','Human-ADDE/SS-DED',10,10,'Schirmer strip','LC-MS/MS-DDA (Q Exactive)','relative_abundance (spectral counts)','Disease vs. Healthy Control',dat,'CompleteTableS2 healthycomparison; n10pSS/n10healthy fromfullResults. HeaderGeneName actuallyUniProtentrynames (_HUMAN): rawproteinIDretained,gene_symbolleftblank. ParentMinerUflashfailurethenPyMuPDFfallback MD+structuredtablealignedperpage. AllsourceSCpSS>SCcontrolverified. SourcePinequalitiesretained,noFC/pseudocountcomputed. ExcludeTableS1nonSSsicca comparison. Table4salivafootnotetyporesolvedbyS2tearlabelandfullResults.')
  inv=pd.read_csv(OUT/'supplements_v2_inventory.tsv',sep='\t',dtype=str).fillna('');sel=inv[(inv.doi=='10.1186/s13075-019-1961-4') & inv.path.str.contains('MOESM5_ESM.pdf',regex=False)]
  if len(sel)!=1:raise ValueError('S2originalPDFambiguous')
  sp=ROOT/sel.iloc[0]['path'];sha=hashlib.sha256(sp.read_bytes()).hexdigest();registry[-1]['source_path']=str(sp.relative_to(ROOT));registry[-1]['source_sha256']=sha
  cp=target/'pSS2019_tears_selected.tsv';dd=pd.read_csv(cp,sep='\t',dtype=str).fillna('');dd['source_table_ref']=[str(sp.relative_to(ROOT))+'#Table S2:row'+str(i+1) for i in range(len(dd))];dd.to_csv(cp,sep='\t',index=False)
  evidence[-1].update(source_path=str(sp.relative_to(ROOT)),sha256=sha,table_id='Table S2',parsed_table_path=str(fp.relative_to(ROOT)))
 # TableS1 sicca comparator retained separately; never enter healthy-control ready inputs.
 s1=ROOT/'mineru_output/pss2019/S1_tables.json'
 if s1.exists():
  records=[]
  for page in json.loads(s1.read_text()):
   for row in page['rows']:
    if len(row)!=4 or row[0]=='Gene name':continue
    cc=[c.splitlines() for c in row]
    if len({len(c) for c in cc})!=1:raise ValueError('S1columnalignmentfailed')
    for protein,pv,nonss,pss in zip(*cc):records.append(dict(protein_id_raw=protein,gene_symbol_raw='',p_value=pv,SC_nonSS=nonss,SC_pSS=pss,contrast='pSS vs. non-SS sicca',inclusion_status='EXCLUDE',exclusion_reason='NON_HEALTHY_COMPARATOR',source_table_ref='Table S1',source_page=page['page']))
  pd.DataFrame(records).to_csv(OUT/'pss2019_nonhealthy_comparator_inventory.tsv',sep='\t',index=False)
 pd.DataFrame(registry).to_csv(OUT/'cohort_registry.tsv',sep='\t',index=False)
 (OUT/'cohort_evidence_receipts.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2))
 ledger=OUT/'prisma_audit_ledger.csv'
 archive=OUT/'prisma_audit_ledger_gate0.csv'
 if not archive.exists():shutil.copyfile(ledger,archive)
 d=pd.read_csv(ledger,dtype=str).fillna('')
 # Reset inherited readiness; Gate0.5 has stricter per-cohort contracts.
 d.loc[d.inclusion_status=='INCLUDE_READY',['inclusion_status','exclusion_reason']]=['INCLUDE_NEEDS_MANUAL_SUPP','GATE0_5_SEMANTIC_REVIEW_REQUIRED']
 for i,row in d.iterrows():
  t=row['title'].lower();reason=''
  if re.search('parkinson|alzheimer',t):reason='SYSTEMIC_NEUROLOGICAL_COHORT'
  elif re.search('uveitis|herpes|hsv.?1|thyroid.associated|orbital decompression|keratoconus|pterygium|contact lens',t):reason='NON_DED_OCULAR_DISEASE'
  elif row['record_id']=='10.3390/metabo13111125':reason='METABOLOMICS_NOT_PROTEOMICS'
  elif row['record_id'] in ['10.3390/proteomes13030029']:reason='NON_DED_DIABETES_COHORT'
  elif row['record_id'] in ['10.1038/s41598-025-17105-y','10.3390/ijms232314653']:reason='NON_DED_OCULAR_DISEASE'
  elif row['record_id']=='10.1167/iovs.64.13.13':reason='HEALTHY_HUMAN_VARIABILITY_ONLY'
  elif row['record_id']=='10.1038/s41598-023-50342-7':reason='MGD_SEVERITY_ONLY_NO_HEALTHY_CONTROL'
  elif row['record_id']=='10.3390/ijms232315239':reason='DED_SUBTYPE_COMPARISON_NO_HEALTHY_CONTROL'
  if reason:d.loc[i,['inclusion_status','exclusion_reason']]=['EXCLUDE',reason]
 for rec in registry:
  ix=d.record_id==rec['doi_or_accession'];d.loc[ix,['inclusion_status','exclusion_reason','has_processed_table']]=['INCLUDE_READY','','True']
  d.loc[ix,'disease_subtype']=rec['disease_subtype']
  d.loc[ix,'notes']=rec['notes']
  d.loc[ix,'platform']=rec['platform']
  d.loc[ix,'sampling_method']=rec['sampling_method']
  d.loc[ix,'normalization_basis']=rec['normalization_basis']
 ix=d.record_id=='10.3390/ani10122416';d.loc[ix,'layer']='L2_Canine_Disease';d.loc[ix,'disease_subtype']='Canine-NonKCS-Control'
 # Retain explicit fulltext audit dispositions on reproducible reruns.
 audit_path=OUT/'whitelist_semantic_audit.json'
 if audit_path.exists():
  for receipt in json.loads(audit_path.read_text()):
   if receipt['doi'] not in {x['doi_or_accession'] for x in registry}:
    ix=d.record_id==receipt['doi'];d.loc[ix,['inclusion_status','exclusion_reason']]=[receipt['inclusion_status'],receipt['reason']]
 d.to_csv(ledger,index=False)
 a=pd.read_csv(OUT/'asset_inventory.csv',dtype=str).fillna('');a['validated_for_gate1']=a.record_id.isin([x['doi_or_accession'] for x in registry]);a.to_csv(OUT/'asset_inventory.csv',index=False)
 papers=json.loads((OUT/'literature_records.json').read_text());cs=[]
 for p in papers:
  text=(p.get('title') or '')+' '+(p.get('abstractText') or '')
  if re.search(r'cyclosporine|\bCsA\b',text,re.I):cs.append({k:p.get(k,'') for k in ['doi','pmcid','title','abstractText']})
 for p in cs:
  p['screen_status']='HUMAN_CSA_PROTEOMICS_DETECTED_FULLTABLE_NOT_VERIFIED' if p['doi']=='10.1016/j.jtos.2023.04.015' else ('HUMAN_CSA_METABOLOMICS_NOT_PROTEOMICS' if p['doi']=='10.3389/fmed.2025.1653585' else 'NO_VERIFIED_HUMAN_CSA_PROTEOMIC_COMPARISON')
 (OUT/'csa_inventory_screen.json').write_text(json.dumps(cs,ensure_ascii=False,indent=2))
 print('Curated cohorts:',len(registry),'proteins rows',sum(x['extracted_protein_count'] for x in registry))
if __name__=='__main__':main()
