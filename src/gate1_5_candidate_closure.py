"""Bounded metadata/fulltext closure; unresolved availability remains unresolved, never negative biology."""
from gate1_5_rescue_human_bidirectional import *
DECISIONS={
'10.1186/s12964-025-02476-6':('EXCLUDE_NON_TEAR_CLINICAL_DISCOVERY','Salivary gland cell-line AQP5 co-immunoprecipitation proteomics; human validation autoantibody ELISA, not clinical tear abundance discovery.'),
'10.1038/s41598-025-23048-1':('EXCLUDE_NON_PROTEIN_OMICS','Comprehensive lipid analysis of meibum/tears, lipid-class LCMS not proteins.'),
'10.1038/s41433-025-03919-7':('EXCLUDE_OTHER_DISEASE_NOT_DED','22 DK eyes versus11 without DK; DED-related clinical features do not establish DED-case versus healthy contrast.'),
'10.3390/ijms27031590':('EXCLUDE_NON_PROTEIN_OMICS','TOF-SIMS lipidomics of meibum; not tear protein LCMS discovery.'),
'10.1186/s13287-025-04292-8':('EXCLUDE_NO_HEALTHY_COMPARATOR','Open-label single-arm self-controlled MSC treatment11NSDE5SSDE; no healthy comparator.'),
'10.3390/ijms26051884':('EXCLUDE_NONHUMAN_PRIMARY_COHORT','Oxaliplatin/diabetes polyneuropathy mouse tear proteomics.'),
'10.22336/rjo.2023.42':('EXCLUDE_REVIEW','Abstract explicitly identifies up-to-date review of ocular biomarkers.'),
'10.1167/iovs.66.12.50':('DESIGN_ELIGIBLE_TABLE_UNAVAILABLE','Fulltext confirms human5DED/5normal DIA and aggregate402UP197DOWN; no source protein table or supplement link; data available from authors on request. Do not infer protein identities from aggregates.'),
'10.1016/j.ijbiomac.2026.154678':('EXCLUDE_BIOCHEMISTRY','Chemical oxidation of purified albumin and amyloid aggregation; no eligible tear discovery cohort.'),
'10.1016/j.exer.2025.110777':('EXCLUDE_TREATMENT_COMPARATOR_ONLY','Patient tears before/after FK506; clinical FK506 versus fluorometholone; no untreated DED-versus-healthy discovery contrast.'),
'10.1186/s12964-026-02784-5':('EXCLUDE_NON_TEAR_CLINICAL_DISCOVERY','Clinical proteomics is conjunctival epithelial cells from diabetic patients with/without DK, not tear DED versus healthy.'),
'10.1016/j.lfs.2025.123412':('EXCLUDE_NON_HEALTHY_COMPARATOR','Diabetic subjects with versus without dry eye; comparator is diabetic, not healthy.'),
'10.1016/j.bcp.2025.117590':('EXCLUDE_NONHUMAN_PRIMARY_COHORT','CUMS mouse corneal-tissue proteomics and cultured cells, not human tear discovery.'),
'10.3390/ijms241814091':('NO_RETRIEVABLE_PAIRWISE_PROTEIN_TABLE','Human DED/healthy tear LCMS present; source reports microbiome/protein association models, no retrievable disease/healthy bidirectional protein significance table.'),
'10.4103/ijo.ijo_2774_22':('NO_RETRIEVABLE_BIDIRECTIONAL_PROTEIN_TABLE','Technical extraction study includes3DED3SJS12HC; source reports2119 identifications/unique proteins and four illustrated abundance proteins, no retrievable complete pairwise significant UP/DOWN protein table.'),
'10.1167/iovs.65.1.34':('EXCLUDE_NONHUMAN_PRIMARY_COHORT','Mouse desiccation and HCE-T cells; ICPMS potassium, transcriptomics, Western, not human tear proteome.'),
'10.1016/j.exer.2020.108189':('EXCLUDE_NON_PROTEIN_OMICS','Triglyceride/wax lipid composition, not tear protein discovery.'),
'10.3390/ijms22168997':('EXCLUDE_NON_PROTEIN_OMICS','Lipid HPLC analysis, not protein abundance.'),
'10.1074/jbc.ra120.015833':('EXCLUDE_BIOCHEMISTRY','Lacritin proteoform biochemistry does not provide clinical bidirectional tear discovery contrast.'),
'10.1016/j.exer.2022.109283':('EXCLUDE_NON_PROTEIN_OMICS','Sex-steroid chromatographic assay optimization, not protein discovery.'),
'10.3390/ijms232314864':('EXCLUDE_NON_PROTEIN_OMICS','Six steroid hormone assay in10healthy subjects; no DED protein comparison.'),
'10.1016/j.jtos.2023.04.015':('EXCLUDE_TREATMENT_COMPARATOR_ONLY','80DED subjects randomized to three active therapies; pre/post proteome changes, no healthy comparison.'),
'10.1167/iovs.19-27872':('EXCLUDE_TREATMENT_COMPARATOR_ONLY','18nonSSDED subjects CsA versus DQS before/after; no healthy comparison.'),
'10.1371/journal.pone.0200702':('EXCLUDE_TARGETED_DIFFERENTIAL_PANEL','Discovery identification86proteins; actual18DED/normal differences are targeted HR-MRM selected-protein comparison8vs8, not qualifying discovery differential table.'),
'10.1016/j.jare.2020.11.001':('EXCLUDE_POSTSURGICAL_COMPARATOR','70patients paired-eye SMILE versus LASIK with followup; no primary DED-versus-healthy comparison.'),
'10.1016/j.bbrep.2022.101396':('EXCLUDE_NON_LCMS_DIFFERENTIAL_ASSAY','IL6/lactoferrin lateral-flow immunoassay and ELISA validation, not LCMS discovery.'),
'10.1167/iovs.16-21362':('EXCLUDE_NONHUMAN_PRIMARY_COHORT','13NewZealand rabbits with neurostimulators; not human clinical comparison.'),
'10.1016/j.exer.2018.11.015':('EXCLUDE_NON_PROTEIN_OMICS','Fourteen sex-steroid/metabolite assay using pooled5healthy women tears.'),
'10.1167/iovs.18-24433':('EXCLUDE_NON_HEALTHY_COMPARATOR','10ocularGVHD versus10without ocularGVHD after HCT; both HCT recipients, not healthy control.'),
'10.3341/kjo.2016.30.3.163':('EXCLUDE_NON_LCMS_DIFFERENTIAL_ASSAY','Angiogenin immunodot and ELISA52DES29normal; not LCMS discovery.'),
'PMC5095299':('EXCLUDE_MEDICATION_ASSOCIATED_GLAUCOMA_DESIGN','POAG patients with dry eye switching latanoprost to tafluprost, exploratory3patient longitudinal MS; glaucoma/medication contrasts not independent primary DED discovery parent.'),
'10.1016/j.jtos.2015.10.001':('EXCLUDE_NON_PROTEIN_OMICS','Meibum collection techniques in5healthy subjects, lipid species.'),
'10.1016/j.exer.2017.05.006':('EXCLUDE_BIOCHEMISTRY','Purified recombinant PRG4 and CTSS digestion/Western/biophysical assays, not whole clinical tear-proteome discovery.'),
'10.1016/j.jtos.2017.09.003':('EXCLUDE_TREATMENT_COMPARATOR_ONLY','41DED patients FML versus polyvinyl alcohol, stress and treatment changes; no healthy comparison.')}
def close():
 d=read(OUT/'candidate_audit.tsv')
 for i,r in d.iterrows():
  if r.candidate_key in DECISIONS:
   status,reason=DECISIONS[r.candidate_key];d.loc[i,'audit_status']=status;d.loc[i,'reason']=reason;d.loc[i,'new_independent_parent_eligible']='False'
 cp=OUT/'curation/candidate_evidence.json'
 if cp.exists():
  d['curation_review_receipt']=d.candidate_key.map(lambda x:rel(cp) if x in WHITE else '')
  for ev in json.loads(cp.read_text()):
   mask=d.candidate_key.eq(ev['doi']);d.loc[mask,'audit_status']=ev['status'];d.loc[mask,'reason']=ev['reason'];d.loc[mask,'source_evidence_path']=rel(cp);d.loc[mask,'source_evidence_sha256']=sha(cp)
 rp=OUT/'new_cohort_registry.tsv'
 if rp.exists():
  reg=read(rp);new=set(reg.loc[reg.cohort_status.eq('NEW_ELIGIBLE'),'parent_study_id']);d['new_independent_parent_eligible']=d.candidate_key.map(lambda k:'True' if k in new else 'False')
 d.to_csv(OUT/'candidate_audit.tsv',sep='\t',index=False)
 p=OUT/'candidate_coverage_receipt.json';j=json.loads(p.read_text());j.update(audit_status_counts=d.audit_status.value_counts().to_dict(),candidate_audit_path=rel(OUT/'candidate_audit.tsv'),candidate_audit_sha256=sha(OUT/'candidate_audit.tsv'),all_candidates_have_explicit_disposition=True,unresolved_access_not_claimed_negative=True);p.write_text(js(j))
if __name__=='__main__':close()
