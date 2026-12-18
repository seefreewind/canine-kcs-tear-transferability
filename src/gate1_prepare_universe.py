"""Gate1.1: frozen-source audit and strict gene-level ortholog evidence. Offline only."""
from pathlib import Path
import hashlib,json,re
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]; P=ROOT/'data/processed'; OUT=P/'gate1';OUT.mkdir(exist_ok=True)
KEY=['cohort_id','protein_id_raw','gene_symbol_raw','protein_name_raw','source_species']
T1='TIER1_ENSEMBL_COMPARA';T2='TIER2_NCBI_OR_HCOP_ORTHOLOG'
SCOPES={
 'Winiarczyk2015_baseline':('baseline','Identification-only detected proteins'),
 'Ritchoo2022_baseline':('baseline','Selected method-sensitive healthy tear spots; incomplete detection background'),
 'Winiarczyk2025_sex_baseline':('baseline','Eight selected healthy sex-associated spots treated only as baseline detections'),
 'Perumal2016_DRYaq':('targeted','Targeted AIMS verification subset; significant directions only'),
 'Perumal2016_DRYlip':('targeted','Targeted AIMS verification subset; significant directions only'),
 'Perumal2016_DRYaqlip':('targeted','Targeted AIMS verification subset; significant directions only'),
 'Jung2017_TF_MRM':('targeted','Three lacrimal tear-fluid MRM validation targets; gland fluid excluded'),
 'pSS2017_tears':('discovery_directional','Only five highest-UP tear proteins curated; full TableS3 unavailable'),
 'pSS2019_tears_selected':('discovery_directional','Complete recovered TableS2 is an UP-only reported list; absence of DOWN is reporting-limited'),
 'Yogo2026_KCS_direction':('discovery_directional','Only three named qualitative UP disease directions unambiguously recoverable'),
 'Sussadee2021_CsA':('discovery_directional','Two explicitly named DOWN treatment-associated markers; no complete bidirectional treatment table'),
 'Sussadee2021_KCS':('discovery_bidirectional','Reported differential 2DE spots include both disease UP and DOWN; spot conflicts retained'),
 'MGD2023_LFQ':('discovery_bidirectional','Recovered differential protein table reports both disease UP and DOWN'),
 'Soria2017_DE':('discovery_bidirectional','Explicit disease/control highest-lowest pairs include both directions; incomplete selected contrast list'),
 'Soria2017_MGD':('discovery_directional','Only three explicit MGD/control UP highest-lowest pairs recovered; no DOWN contrast coverage'),
 'GVHD2020_TableS3':('discovery_bidirectional','Complete recovered nominal-significant source rows include both directions; explicit contaminants excluded'),
 'Winiarczyk2020_diabetes':('discovery_bidirectional','Complete reported differential nine-spot diabetes table includes both directions')}
def js(x):return json.dumps(x,ensure_ascii=False,sort_keys=True)
def read(p):return pd.read_csv(p,sep='\t',dtype=str).fillna('')
def genes(p):return [g['geneName']['value'] for g in p.get('genes',[]) if g.get('geneName',{}).get('value')]
def refs(p,db):return sorted({x['id'] for x in p.get('uniProtKBCrossReferences',[]) if x.get('database')==db})
def direction(vals):
 x=set(vals)
 return 'DISCORDANT' if {'UP','DOWN'}<=x else ('UP' if 'UP' in x else ('DOWN' if 'DOWN' in x else 'DETECTED_BASELINE'))
def subtype(z):return 'A' if 'ADDE' in z else ('B' if 'EDE/' in z else ('C' if 'Human-Mixed' in z else z))
def keytuple(r):return tuple(r.get(k,'') for k in KEY)
def main():
 reg=read(P/'cohort_registry.tsv'); mp=read(P/'unified_ortholog_map_v2.tsv'); anchors=read(P/'anchor_families_audit_v2.tsv')
 waiver=json.loads((ROOT/'manifests/gate0_6_waiver.json').read_text());waived=set(waiver['genes'])
 entries={p['primaryAccession']:p for vv in json.loads((P/'uniprot_candidates_v2.json').read_text()).values() for p in vv}
 from gate1_source_identity_audit import setup,audit,rehydrate
 entries=rehydrate(entries,mp.to_dict('records'))
 rescues=setup(entries,anchors.to_dict('records'))
 audited=[audit(r,entries,rescues) for r in mp.to_dict('records')];bykey={keytuple(r):r for r,_ in audited};audit_rows=[a for _,a in audited]
 pd.DataFrame(audit_rows).to_csv(OUT/'source_identifier_name_audit.tsv',sep='\t',index=False)
 rows=[];design=[];sources={}
 for meta in reg.to_dict('records'):
  co=meta['cohort_id'];d=read(P/'curated_cohorts'/(co+'.tsv')).rename(columns={'species':'source_species'});scope,reason=SCOPES[co]
  shared=reg[reg.independence_group.eq(meta['independence_group'])].cohort_id.tolist();samecontrol=[x for x in shared if not x.endswith('_CsA')]
  des=dict(meta);des.update(parent_study_id=meta['doi_or_accession'].lower(),shared_control_group=(meta['doi_or_accession'].lower()+':healthy_controls') if co in samecontrol else '',related_cohorts_json=js(shared),shared_control_caveat='Common source study; shared healthy control denominator within disease subgroups where reported; CsA repeats original KCS dogs, not independent healthy controls',reporting_scope=scope,reporting_scope_evidence=reason,subtype_group=subtype(meta['disease_subtype']),source_row_count=len(d),unique_source_unit_count=len(d[KEY].drop_duplicates()),raw_up_count=int(d.direction.eq('UP').sum()),raw_down_count=int(d.direction.eq('DOWN').sum()),raw_baseline_count=int(d.direction.eq('DETECTED_BASELINE').sum()),background_caveat='Observed/reported proteins only; neither recovered tables nor selected subsets establish a complete assay detection universe')
  design.append(des)
  for k,g in d.groupby(KEY,dropna=False,sort=False):
   m=bykey[tuple(k)];p=entries.get(m['human_canonical_uniprot'],{});human_symbols=sorted(set(genes(p)));sym=human_symbols[0] if len(human_symbols)==1 else ''
   human_symbol_status='UNIQUE_CURRENT_HUMAN_CANONICAL_SYMBOL' if len(human_symbols)==1 else ('AMBIGUOUS_MULTILOCUS_HUMAN_PROTEIN' if human_symbols else 'HUMAN_CANONICAL_SYMBOL_UNAVAILABLE')
   links=json.loads(m['ortholog_targets_json']);ig=m['evidence_tier']=='IG_MULTILOCUS';exclude=bool(set(m['source_gene_symbols'].split(';')+[sym])&waived)
   strict=m['evidence_tier'] in [T1,T2] and m['canonical_resolution_status']=='RESOLVED_WITHIN_SPECIES' and not exclude and not ig and len(human_symbols)==1
   ids=refs(p,'GeneID');human_keys=['NCBIGene:'+ids[0]] if len(ids)==1 else []
   if not human_keys:
    gids=sorted({x for t in links for x in ([t['human_ensembl']] if t.get('human_ensembl') else t.get('human_ensembl_ids',[])) if x.startswith('ENSG')})
    human_keys=gids
   if strict and not human_keys:raise ValueError('No canonical human stable ID '+m['source_key'])
   stable_gene_id=';'.join(human_keys)
   for hk in [sym if strict else '']:
    r={**m,'parent_study_id':des['parent_study_id'],'shared_control_group':des['shared_control_group'],'disease_subtype':meta['disease_subtype'],'subtype_group':des['subtype_group'],'layer':meta['layer'],'contrast_standardized':meta['contrast_standardized'],'sampling_method':meta['sampling_method'],'platform':meta['platform'],'reporting_scope':scope,'reporting_scope_evidence':reason,'ortholog_key':hk,'human_gene_id':stable_gene_id,'stable_gene_id':stable_gene_id,'human_gene_symbol':sym,'human_gene_symbol_candidates_json':js(human_symbols),'human_gene_symbol_resolution_status':human_symbol_status,'direction':direction(g.direction),'source_directions_json':js(sorted(set(g.direction))),'source_row_count':len(g),'source_table_refs_json':js(sorted(set(g.source_table_ref))),'strict_pair_eligible':strict,'waiver_excluded':exclude,'is_ig':ig,'human_gene_key_basis':'Unique current canonical human primary geneName is ortholog_key; stable GeneID/Ensembl IDs retained separately; shared multi-human-gene proteins excluded, multiple dog ortholog targets retained','strict_pair_scope':'Gene-level orthology; protein accession/identity can be unavailable','source_curated_path':'data/processed/curated_cohorts/'+co+'.tsv'}
    rows.append(r)
 out=pd.DataFrame(rows);assert out.source_key.nunique()==mp.source_key.nunique()==617
 out.to_csv(OUT/'gene_direction_evidence.tsv',sep='\t',index=False);pd.DataFrame(design).to_csv(OUT/'study_design_audit.tsv',sep='\t',index=False);pd.DataFrame(design).to_csv(OUT/'cohort_design_matrix.csv',index=False)
 bg=out[out.strict_pair_eligible].copy();bgrows=[]
 for label,frame in [('observed_strict_ortholog_union',bg),('L1_baseline_observed_strict_ortholog_union',bg[bg.layer.eq('L1_Baseline')])]:
  for hk,g in frame.groupby('ortholog_key'):
   bgrows.append({'background_id':label,'ortholog_key':hk,'human_gene_symbol':';'.join(sorted(set(g.human_gene_symbol))), 'cohort_ids_json':js(sorted(set(g.cohort_id))),'parent_study_ids_json':js(sorted(set(g.parent_study_id))),'source_unit_count':g.source_key.nunique(),'background_interpretation':'Observed/reported strict ortholog union; not a complete tested or detected assay background'})
 pd.DataFrame(bgrows).to_csv(OUT/'analysis_backgrounds.tsv',sep='\t',index=False)
 background_dict={label:{'ortholog_keys':sorted(set(frame.ortholog_key)),'gene_count':frame.ortholog_key.nunique(),'interpretation':'Observed/reported strict ortholog gene union only; not a complete assay detection or testing background','strict_tiers':[T1,T2]} for label,frame in [('observed_strict_ortholog_union',bg),('L1_baseline_observed_strict_ortholog_union',bg[bg.layer.eq('L1_Baseline')])]}
 reviewed_bg=bg[~bg.identity_background_sensitivity_exclude]
 sensitivity=[]
 for label,frame in [('observed_strict_ortholog_union_identity_sensitivity',reviewed_bg),('L1_baseline_observed_strict_ortholog_union_identity_sensitivity',reviewed_bg[reviewed_bg.layer.eq('L1_Baseline')])]:
  background_dict[label]={'ortholog_keys':sorted(set(frame.ortholog_key)),'gene_count':frame.ortholog_key.nunique(),'interpretation':'Identity sensitivity: exclude potentially mismatching source units; retain a gene when another non-suspect observed source independently supports it','strict_tiers':[T1,T2]}
  for hk,g in frame.groupby('ortholog_key'):
   sensitivity.append({'background_id':label,'ortholog_key':hk,'human_gene_symbol':';'.join(sorted(set(g.human_gene_symbol))),'cohort_ids_json':js(sorted(set(g.cohort_id))),'parent_study_ids_json':js(sorted(set(g.parent_study_id))),'source_unit_count':g.source_key.nunique(),'background_interpretation':'Identity sensitivity of the observed union; not a full detection background'})
 pd.DataFrame(sensitivity).to_csv(OUT/'identity_sensitivity_backgrounds.tsv',sep='\t',index=False)
 pd.DataFrame(bgrows+sensitivity).to_csv(OUT/'analysis_backgrounds.tsv',sep='\t',index=False)
 (OUT/'background_universes.json').write_text(js(background_dict))
 panels=[]
 for a in anchors.to_dict('records'):
  measured=out[(out.source_canonical_uniprot.eq(a['source_canonical_uniprot'])&out.source_canonical_uniprot.ne(''))|(out.gene_symbol_raw.eq(a['anchor']))|(out.source_gene_symbols.eq(a['anchor']))]
  panels.append({'panel_entry_type':'ANCHOR','panel_label':a['anchor'],'source_key':a['source_key'],'cohort_id':'ANCHOR','evidence_tier':a['evidence_tier'],'source_gene_symbols':a['source_gene_symbols'],'source_canonical_uniprot':a['source_canonical_uniprot'],'human_canonical_uniprot':a['human_canonical_uniprot'],'ortholog_targets_json':a['ortholog_targets_json'],'measured_cohort_ids_json':js(sorted(set(measured.cohort_id))),'direction':'NOT_REPORTED','strict_pair_eligible':a['evidence_tier'] in [T1,T2] and a['anchor'] not in waived,'panel_interpretation':'Independent family/anchor audit panel; anchor presence does not imply disease differential direction'})
 for r in out[~out.strict_pair_eligible].to_dict('records'):
  panels.append({**r,'panel_entry_type':'SOURCE_NONSTRICT','panel_label':r['source_gene_symbols'] or r['gene_symbol_raw'] or r['protein_name_raw'] or r['protein_id_raw'],**{k:r[k] for k in ['source_key','cohort_id','evidence_tier','source_gene_symbols','source_canonical_uniprot','human_canonical_uniprot','ortholog_targets_json','direction','strict_pair_eligible']},'measured_cohort_ids_json':js([r['cohort_id']]),'panel_interpretation':'Retained outside strict gene pairing; no orthologue or missing disease direction imputed'})
 pd.DataFrame(panels).to_csv(OUT/'independent_family_panel.tsv',sep='\t',index=False);pd.DataFrame(panels).to_csv(OUT/'non_ortholog_and_species_specific_panel.tsv',sep='\t',index=False)
 receipt={'source_registry_cohorts':len(reg),'raw_source_rows':sum(x['source_row_count'] for x in design),'unique_source_units':mp.source_key.nunique(),'direction_evidence_rows':len(out),'strict_source_units':out[out.strict_pair_eligible].source_key.nunique(),'background_counts':{k:len(g) for k,g in pd.DataFrame(bgrows).groupby('background_id')},'waiver_genes':sorted(waived),'human_key_rule':'ortholog_key=unique current canonical human gene symbol; actual stable_gene_id and structured official relations retained; ambiguous multi-human-gene proteins excluded','source_hashes':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [P/'cohort_registry.tsv',P/'unified_ortholog_map_v2.tsv',P/'anchor_families_audit_v2.tsv',P/'uniprot_candidates_v2.json',ROOT/'manifests/gate0_6_waiver.json',*sorted((P/'curated_cohorts').glob('*.tsv'))]},'reporting_scope_enum':sorted(set(s for s,_ in SCOPES.values())),'source_identity_status_counts':pd.DataFrame(audit_rows).source_identity_review_status.value_counts().to_dict()}
 (OUT/'universe_preparation_receipt.json').write_text(js(receipt));print(js(receipt))
if __name__=='__main__':main()
