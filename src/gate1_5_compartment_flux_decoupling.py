"""Gate1.5 compartment associations on every unique human canonical gene.
Historical inputs are read-only. Tissue annotation is association, not tissue origin.
"""
from pathlib import Path
import csv,json,collections,hashlib,re
from gate1_compartment_flux_decoupling import classify_entry as base_classify_entry,compartment_test,bh_adjust,sha,truth,source_evidence,flux_ratio,critical_fraction_fold,RULES,PRIORITY
R=Path(__file__).resolve().parents[1];O=R/'data/processed/gate1_5'

# Serum manipulation is a culture condition, not annotated residence in serum.
# These context exclusions are applied uniformly to text, never to gene names.
def classify_entry(entry,entry_index=0):
 labels,primary,evidence,rejected=base_classify_entry(entry,entry_index)
 for field in evidence:
  accepted=[];text=field['source_text']
  for match in field['matches']:
   invalid=False
   if match['label']=='Plasma':
    start,end=match['span'];word=match['matched_text'].lower();after=text[end:end+90];before=text[max(0,start-80):start]
    if word=='serum'and re.match(r'[-/\s]+(?:starv|depriv|free\b|rich\b|growth[- ]?factor|stimul)',after,re.I):invalid=True
    if word=='plasma'and(re.match(r'[-\s]+(?:membrane|cell)\b',after,re.I)or re.search(r'(?:contact|interaction)\s+with\s*$',before,re.I)):invalid=True
   if invalid:rejected.append({'label':match['label'],'jsonpath':field['jsonpath'],'source_text':text,'matched_text':match['matched_text'],'reason':'CULTURE_SERUM_CONDITION_OR_CONTACT_NOT_FLUID_LOCALIZATION'})
   else:accepted.append(match)
  field['matches']=accepted
 labs=sorted({m['label']for f in evidence for m in f['matches']})or['Other'];primary=next(x for x in PRIORITY if x in labs)
 return labs,primary,evidence,rejected
LOCALIZATION_KEYWORD=r'\b(?:nucleus|nuclear|cytoplasm|cytoplasmic|membrane|secreted|extracellular|mitochondri\w*|endosome|lysosome|endoplasmic|golgi|peroxisom\w*|ribosom\w*|proteasom\w*|cytoskeleton|intermediate filament)\b'
def evaluable_annotation_fields(evidence):
 return [x for x in evidence if x['field_type']in ['SUBCELLULAR LOCATION','TISSUE SPECIFICITY']or(x['field_type']=='KEYWORD'and re.search(LOCALIZATION_KEYWORD,x['source_text'],re.I))or x['matches']]

def truth(value):return str(value).strip().lower()in {'true','1','yes'}

def read(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,rows):
 if not rows:return
 fields=list(dict.fromkeys(k for r in rows for k in r))
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fields,delimiter='\t');w.writeheader();w.writerows(rows)
def index_entries():
 idx={};paths=[R/'data/processed/uniprot_candidates_v2.json',R/'data/processed/gate1/gate1_rehydrated_uniprot_entries.json',R/'data/processed/gate1/gate1_rescue_uniprot_entries.json',O/'incremental_uniprot_entries.json',O/'compartment_uniprot_entries.json']
 for p in paths:
  if not p.exists():continue
  data=json.loads(p.read_text());digest=sha(p)
  items=[(e.get('primaryAccession'),e,f'$.all_current_entries[{i}]')for i,e in enumerate(data['all_current_entries'])] if 'all_current_entries'in data else [(k,e,f'$["{k}"]')for k,e in data.items() if isinstance(e,dict)]
  for acc,e,jp in items:
   if acc and e.get('primaryAccession')==acc and e.get('organism',{}).get('taxonId')==9606:
    # Incremental mapping API requested selected identity fields only. Never let
    # those partial records erase a previously cached full annotation record.
    score=lambda x:len(x.get('comments',[]))+len(x.get('keywords',[]))
    if acc not in idx or score(e)>score(idx[acc][0])or(p.name=='compartment_uniprot_entries.json'and idx[acc][1].name=='incremental_uniprot_entries.json'):idx[acc]=(e,p,digest,jp)
 return idx

def full_tested_background_test(states,target_label,focal_direction):
 """Significant focal direction vs opposite significant direction+tested NS."""
 opposite='DOWN'if focal_direction=='UP'else 'UP'
 binary={g:{'direction':focal_direction if x['direction']==focal_direction else opposite,'labels':x['labels']}for g,x in states.items()if x['direction']in ['UP','DOWN','NS']}
 result=compartment_test(binary,target_label,focal_direction)
 if result['test_status']=='TESTED_REPORTED_DIRECTION_BACKGROUND':result['test_status']='TESTED_EXPLICIT_CONTRAST_BACKGROUND'
 result.update(estimand='full_tested_background',background_states=['SIG_UP','SIG_DOWN','QUANTIFIED_NS'],opposite_direction='SIG_'+opposite+' + QUANTIFIED_NS',row_order=['SIG_'+focal_direction,'SIG_'+opposite+' + QUANTIFIED_NS'],tested_NS_gene_n=sum(x['direction']=='NS'for x in states.values()),background_rule='Only explicit per-contrast tested NS included. Quantification without source contrast test and NOT_REPORTED omitted. Significant vote takes priority over NS; opposite SIG conflicts excluded.')
 return result

UNKNOWN_ANNOTATION={'CANONICAL_ENTRY_UNAVAILABLE','PARTIAL_CURRENT_ENTRY_ANNOTATION_FIELDS_NOT_REQUESTED','NO_AVAILABLE_EVALUABLE_ANNOTATION_FIELDS'}

def summarize(rows,typ,gid,variant,predefined=None,unknown_as_unassigned=False):
 gene_rows=collections.defaultdict(list)
 for r in rows:
  if r.get('ortholog_key'):gene_rows[r['ortholog_key']].append(r)
 directions={};tested_states={};conflicts=[]
 for g,rr in gene_rows.items():
  evaluable=[r for r in rr if r['annotation_status']not in UNKNOWN_ANNOTATION]
  if not evaluable and not unknown_as_unassigned:
   source_ds={x['four_state']for x in rr if x['four_state']in ['SIG_UP','SIG_DOWN']}
   if(predefined is not None and predefined.get(g)=='DISCORDANT')or(predefined is None and len(source_ds)>1):conflicts.append(g)
   continue
  ds={x['four_state'][4:]for x in rr if x['four_state']in ['SIG_UP','SIG_DOWN']}
  if predefined is not None:
   direction=predefined.get(g)
   if direction=='DISCORDANT':conflicts.append(g);continue
   if direction=='MEASURED_NS':direction='NS'
   if direction not in ['UP','DOWN','NS']:continue
  else:
   if len(ds)>1:conflicts.append(g);continue
   if not ds:
    if any(x['four_state']=='QUANTIFIED_NS'for x in rr):direction='NS'
    else:continue
   else:direction=next(iter(ds))
  value={'direction':direction,'labels':sorted({s for x in rr for s in x['compartment_labels'].split(';')})}
  tested_states[g]=value
  if direction in ['UP','DOWN']:directions[g]=value
 tests=[]
 for label,focal in [('Plasma','UP'),('Lacrimal','DOWN'),('Ocular','UP')]:
  test=compartment_test(directions,label,focal);test['estimand']='reported_significant_UP_vs_DOWN';test['background_states']=['SIG_UP','SIG_DOWN'];tests.append(test)
  tests.append(full_tested_background_test(tested_states,label,focal))
 counts=collections.Counter(r['four_state']for r in rows)
 return {'group_type':typ,'group_id':gid,'analysis_variant':variant,'source_cohort_ids':sorted({r['cohort_id']for r in rows}),'canonical_human_gene_count':len(gene_rows),'reported_source_state_counts':dict(counts),'n_up':sum(x['direction']=='UP'for x in directions.values()),'n_down':sum(x['direction']=='DOWN'for x in directions.values()),'eligible_gene_keys':sorted(directions),'direction_conflict_genes':sorted(conflicts),'annotation_unknown_policy':'unknown_as_unassigned_sensitivity'if unknown_as_unassigned else 'exclude_unassessable_annotation_from_Fisher','annotation_unavailable_or_partial_genes':sorted(g for g,rr in gene_rows.items()if all(x['annotation_status']in UNKNOWN_ANNOTATION for x in rr)),'annotation_evaluable_gene_count':sum(any(x['annotation_status']not in UNKNOWN_ANNOTATION for x in rr)for rr in gene_rows.values()),'annotation_evaluable_gene_fraction':sum(any(x['annotation_status']not in UNKNOWN_ANNOTATION for x in rr)for rr in gene_rows.values())/len(gene_rows)if gene_rows else None,'target_compartment_association_gene_count':sum(any(x['annotation_status']=='ANNOTATION_MATCH'for x in rr)for rr in gene_rows.values()),'multi_label_genes':sorted(g for g,rr in gene_rows.items()if any(truth(x['multi_label'])for x in rr)),'tested_background_gene_count':len(tested_states),'tested_NS_gene_count':sum(x['direction']=='NS'for x in tested_states.values()),'tests':tests,'background':'Unique canonical human genes with explicit significant UP/DOWN in this comparison. NS is retained as a measured state and reported descriptively; NS and unreported genes do not enter this UP-versus-DOWN Fisher test. No canine-orthology filter. Gene conflicts excluded, no duplicate-protein votes.','interpretation':'Conditional annotation association among reported directions; not tissue-of-origin or plasma-leakage proof.'}

def main():
 evidence_path=O/'four_state_evidence.tsv';consensus_path=O/'human_subtype_consensus.tsv'
 rows=read(evidence_path);idx=index_entries();annot=[]
 for r in rows:
  if not r.get('ortholog_key') or ';'in r['ortholog_key']:continue
  acc=r.get('human_canonical_uniprot')or r.get('source_canonical_uniprot')or r.get('canonical_uniprot','');entry=idx.get(acc)
  if entry and entry[0].get('organism',{}).get('taxonId')!=9606:entry=None
  if entry:
   e,p,digest,jp=entry;labels,primary,ev,rejected=classify_entry(e)
   for x in ev+rejected:x['jsonpath']=x['jsonpath'].replace('$.all_current_entries[0]',jp)
  else:labels,primary,ev,rejected=['Other'],'Other',[],[]
  a={k:r.get(k,'')for k in ['cohort_id','parent_study_id','subtype_group','ortholog_key','human_gene_symbol','source_key','source_identity_key','source_table_path','source_table_sha256','source_table_ref','source_evidence_path','protein_id_raw','gene_symbol_raw','protein_name_raw','human_canonical_uniprot','source_canonical_uniprot','strict_pair_eligible','evidence_tier','relation_type','human_gene_symbol_resolution_status','canonical_resolution_status','human_gene_symbol_candidates_json','four_state','reporting_scope','bidirectional_eligible','input_generation','source_count_discrepancy','direction_evidence_status']}
  a.update(annotation_accession=acc,annotation_taxon=9606 if entry else '',annotation_status='ANNOTATION_MATCH'if entry and labels!=['Other']else 'PARTIAL_CURRENT_ENTRY_ANNOTATION_FIELDS_NOT_REQUESTED'if entry and p==O/'incremental_uniprot_entries.json'and not e.get('comments')and not e.get('keywords')else 'NO_AVAILABLE_EVALUABLE_ANNOTATION_FIELDS'if entry and not evaluable_annotation_fields(ev) else 'CACHED_NO_TARGET_ANNOTATION'if entry else 'CANONICAL_ENTRY_UNAVAILABLE',evaluable_annotation_field_count=len(evaluable_annotation_fields(ev)),compartment_labels=';'.join(labels),primary_compartment=primary,multi_label=len(labels)>1,has_plasma='Plasma'in labels,has_lacrimal='Lacrimal'in labels,has_ocular='Ocular'in labels,evidence_json=json.dumps(ev,ensure_ascii=False),rejected_mentions_json=json.dumps(rejected,ensure_ascii=False),annotation_source_path=str(p.relative_to(R))if entry else '',annotation_source_sha256=digest if entry else '',annotation_entry_jsonpath=jp if entry else '',source_path=str(p.relative_to(R))if entry else '',source_sha256=digest if entry else '',entry_canonical_sha256=hashlib.sha256(json.dumps(e,sort_keys=True,separators=(',',':')).encode()).hexdigest()if entry else '',annotation_basis='human_canonical_annotation_association_independent_of_dog_orthology',interpretation_limit='Human annotation association only; Other does not mean absent secretion. Tissue origin and canine tissue expression are not measured.')
  annot.append(a)
 write(O/'protein_compartment_annotations.tsv',annot);summaries=[]
 for co in sorted({r['cohort_id']for r in annot}):
  selected=[r for r in annot if r['cohort_id']==co]
  summaries.append(summarize(selected,'cohort',co,'primary_all_scopes'))
  if any(truth(r['bidirectional_eligible'])for r in selected):summaries.append(summarize([r for r in selected if truth(r['bidirectional_eligible'])],'cohort',co,'primary_bidirectional_only'))
 consensus=read(consensus_path)
 for sensitivity,cp in [(False,consensus),(True,read(O/'human_source_discrepancy_exclusion_sensitivity.tsv'))]:
  for scope in ['all_scopes','bidirectional_only']:
   for sub in ['A','B','C','ALL']:
    base=[r for r in annot if (sub=='ALL'or r['subtype_group']==sub)and(scope=='all_scopes'or truth(r['bidirectional_eligible']))and(not sensitivity or not truth(r['source_count_discrepancy']))]
    pre={r['ortholog_key']:r['consensus_direction']for r in cp if r['scope_analysis']==scope and r['subtype_group']==sub}
    variant=('exclude_source_count_discrepancy_'if sensitivity else 'primary_')+scope
    summaries.append(summarize(base,'human_subtype_consensus',sub,variant,pre))
    core={r['ortholog_key']:r['consensus_direction']for r in cp if r['scope_analysis']==scope and r['subtype_group']==sub and truth(r['directional_core'])}
    summaries.append(summarize([r for r in base if r['ortholog_key']in core],'human_subtype_directional_core',sub,variant+'_core_descriptive',core))
 # Repeat every comparison with missing annotations assigned to Other only as
 # an explicitly separate sensitivity, never as main negative-label evidence.
 primary_groups=list(summaries)
 for group in primary_groups:
  variant=group['analysis_variant']+'_unknown_as_unassigned_sensitivity'
  if group['group_type']=='cohort':
   selected=[r for r in annot if r['cohort_id']==group['group_id']and('bidirectional_only'not in variant or truth(r['bidirectional_eligible']))]
   summaries.append(summarize(selected,'cohort',group['group_id'],variant,unknown_as_unassigned=True))
  else:
   scope='bidirectional_only'if 'bidirectional_only'in variant else 'all_scopes';sub=group['group_id'];is_sens=variant.startswith('exclude_');cp=read(O/'human_source_discrepancy_exclusion_sensitivity.tsv')if is_sens else consensus
   selected=[r for r in annot if(sub=='ALL'or r['subtype_group']==sub)and(scope=='all_scopes'or truth(r['bidirectional_eligible']))and(not is_sens or not truth(r['source_count_discrepancy']))]
   pre={r['ortholog_key']:r['consensus_direction']for r in cp if r['scope_analysis']==scope and r['subtype_group']==sub and(not group['group_type'].endswith('core')or truth(r['directional_core']))}
   if group['group_type'].endswith('core'):selected=[r for r in selected if r['ortholog_key']in pre]
   summaries.append(summarize(selected,group['group_type'],sub,variant,pre,unknown_as_unassigned=True))
 parent_votes_path=O/'human_parent_study_votes.tsv';parent_votes=read(parent_votes_path)
 discrepant_parents={r['parent_study_id']for r in annot if truth(r['source_count_discrepancy'])}
 for group in summaries:
  if not group['group_type'].startswith('human_subtype'):continue
  scope='bidirectional_only'if 'bidirectional_only'in group['analysis_variant']else 'all_scopes'
  votes=[v for v in parent_votes if v['scope_analysis']==scope and v['subtype_group']==group['group_id']and(not group['analysis_variant'].startswith('exclude_')or v['parent_study_id']not in discrepant_parents)]
  if group['group_type'].endswith('core'):votes=[v for v in votes if v['ortholog_key']in group['eligible_gene_keys']]
  group['parent_gene_vote_counts']=dict(collections.Counter(v['four_state_vote']for v in votes))
  group['parent_votes_with_SIG_and_NS_count']=sum(truth(v.get('measured_ns_with_sig',''))for v in votes)
  group['parent_vote_policy']='One gene/parent vote; significant direction has priority over NS; bidirectional significant conflict retained as conflict. NS never supplies independent directional replication.'
 # Keep correction families transparent; cores and parent-exclusion variants never
 # alter the primary all-direction comparison background.
 families=collections.defaultdict(list)
 for group in summaries:
  family=group['analysis_variant']+'__'+('core'if group['group_type'].endswith('core')else 'all_direction')
  for t in group['tests']:
   t['BH_family']=family
   if t['p_value']is not None:families[family].append(t)
 for family,tests in families.items():
  for t,q in zip(tests,bh_adjust([t['p_value']for t in tests])):t['q_value']=q;t['BH_family_size']=len(tests)
 result={'inputs':{str(p.relative_to(R)):sha(p)for p in [evidence_path,consensus_path,parent_votes_path,O/'human_source_discrepancy_exclusion_sensitivity.tsv']},'annotation_rule':{'regex':RULES,'display_priority':PRIORITY,'multi_label_statistics':True,'main_missing_annotation_policy':'Exclude unavailable/partial/no evaluable annotation-field records from main Fisher. Coverage and omitted genes reported. Unknown-as-unassigned only explicitly separate sensitivity.','annotation_assessability_rule':'At least one SUBCELLULAR LOCATION/TISSUE SPECIFICITY statement, an explicit compartment match, or a localization keyword matching the recorded regex. Administrative/functional-only keywords are not evaluable location background.','localization_keyword_regex':LOCALIZATION_KEYWORD,'textual_context_exclusions':'Uniformly reject serum starvation/deprivation/free/rich/growthfactor/stimulation culture conditions, plasma-membrane mentions and contact-with-plasma descriptions. Rejected original sentence retained. No gene hardcoding.','fields':'UniProt SUBCELLULAR LOCATION/TISSUE SPECIFICITY/KEYWORD only; exact JSONpath, original statement and cache SHA retained','BH_rule':'Unified BH across BOTH estimands (UPvsDOWN and SIG-focal vsoppositeSIG+testedNS) and all testable PlasmaUP/LacrimalDOWN/OcularUP tests for cohorts and subtype summaries within each primary scope. No selection of smaller q. Whole-parent-discrepancy exclusion and core-only results are separate correction families.','population':'ALL unique human canonical genes, independent of strict canine orthology availability','Other':'No explicit compartment association under rule or no annotation entry; not evidence against secretion'},'annotation_cache_completion_receipt':{'path':'data/processed/gate1_5/compartment_annotation_completion_receipt.json','sha256':sha(O/'compartment_annotation_completion_receipt.json')},'annotation_rows':len(annot),'unique_human_gene_count':len({r['ortholog_key']for r in annot}),'group_results':summaries,'flux_conditional_evidence':source_evidence(),'limitations':['Compartment annotations are neither specific tissue origin nor evidence of leakage.','Relative protein abundance, normalized fraction and concentration are distinct; no numeric protein flux is inferred from a qualitative spot direction.','Yogo STT is mm/min wetting proxy, not volumetric flow; product of group means is not average individual flux.','Discovery-parent pooling and differential table incompleteness remain source-design limitations.','Core-only annotation results are separate descriptive analyses; they do not truncate primary direction backgrounds.']}
 (O/'flux_and_leakage_decoupling.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False)+'\n');print(json.dumps({'annotations':len(annot),'groups':len(summaries),'unique_human_genes':result['unique_human_gene_count']}))
if __name__=='__main__':main()
