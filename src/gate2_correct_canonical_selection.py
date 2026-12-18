"""Bounded offline canonical-first correction; retain every sequence alternative."""
from gate2_fetch_sequences_and_domains import *
from gate2_finalize_sequence_panel import rankrow
RULE='Reviewed canonical UniProt > complete canonical gene-linked UniProt > longest canonical UniProt > stable accession; only without canonical UniProt: MANE_or_RefSeqSelect > complete > NP_curated > longest > stable_accession; never identity-based'
def main():
 path=O/'target_panel_sequences.tsv';before=sha(path.read_bytes());rows=read(path).to_dict('records');old={(r['pair_id'],r['sequence_side']):r['protein_accession'] for r in rows if truth(r['is_primary_for_analysis'])}
 # Official RefSeq NP_001003190.1 CDS explicitly links Can f1 to OBP2B GeneID403830, LCN1 synonym.
 chain={'can_f1_uniprot':'O18873','refseq':'NP_001003190.1','dog_gene_id':'403830','gene':'OBP2B','gene_synonym':'LCN1','ensembl_gene':'ENSCAFG00845009522','uniprot_evidence':'data/raw/gate2/0b62f2cc65b0b87a074ea5bb.body','refseq_cds_evidence':'data/raw/gate2/e1d2931ff4ee1d60ae5b184e.body','ensembl_protein_evidence':'data/raw/gate2/4d5e8515f873948fc8df283f.body','interpretation':'Same-gene OBP2B / Can f1 records; distinct canine paralog relationship is not supported. One-residue sequence difference does not establish its molecular cause.'}
 template=next(r for r in rows if r['protein_accession']=='O18873' and r['sequence_role']=='CANONICAL_UNIPROT')
 added=[]
 for pid,side in [('LCN1__GENE_ENSCAFG00845009522','right'),('OBP2B__Canf1_INTERNAL','left')]:
  base=next(r for r in rows if r['pair_id']==pid and r['sequence_side']==side)
  if not any(r['pair_id']==pid and r['sequence_side']==side and r['protein_accession']=='O18873' for r in rows):
   r={**template,**{k:base[k] for k in ['pair_id','sequence_side','target_label','panel_label','candidate_group','relation_type','evidence_tier','pair_purpose','ortholog_evidence_json'] if k in base}};r['alias_gene_link_evidence_json']=js(chain);rows.append(r);added.append([pid,side,'O18873'])
 for r in rows:
  r['alias_gene_link_evidence_json']=r.get('alias_gene_link_evidence_json','')
  if r['target_label'] in ['LCN1','OBP2B']:
   r['canine_name_relationship']='SAME_GENE_ALIAS_RECORD_COMPARISON_NOT_ESTABLISHED_PARALOGS';r['alias_gene_link_evidence_json']=js(chain)
  else:r['canine_name_relationship']=''
 changes=[]
 for pid,side in sorted({(r['pair_id'],r['sequence_side']) for r in rows}):
  rr=[r for r in rows if r['pair_id']==pid and r['sequence_side']==side];v=[r for r in rr if r['sequence']];p=sorted(v,key=rankrow)[0] if v else None
  for r in rr:r.update(is_primary_for_analysis=r is p,primary_selected_accession=p['protein_accession'] if p else '',analysis_sequence_role='PRIMARY' if r is p else ('ALT_SENSITIVITY_ONLY' if r['sequence'] else 'MISSING_SEQUENCE'),primary_selection_rule=RULE,alternative_count=max(0,len(v)-1))
  if p and old.get((pid,side))!=p['protein_accession']:changes.append({'pair_id':pid,'sequence_side':side,'before':old.get((pid,side)), 'after':p['protein_accession'],'before_sha256':next((r['sequence_sha256'] for r in rr if r['protein_accession']==old.get((pid,side))),''),'after_sha256':p['sequence_sha256']})
 write(rows,'target_panel_sequences.tsv')
 pairs=read(O/'target_pair_registry.tsv').to_dict('records')
 for x in pairs:
  for side in ['left','right']:
   p=next((r for r in rows if r['pair_id']==x['pair_id'] and r['sequence_side']==side and r['is_primary_for_analysis']),None);x[side+'_primary_accession']=p['protein_accession'] if p else '';x[side+'_primary_taxon']=p['taxon'] if p else ''
 write(pairs,'target_pair_registry.tsv')
 audit=read(O/'candidate_sequence_audit.tsv').to_dict('records')
 for a in audit:a['dog_primary_accessions_json']=js(sorted({r['protein_accession'] for r in rows if r['target_label']==a['target_label'] and r['sequence_side']=='right' and r['is_primary_for_analysis']}))
 write(audit,'candidate_sequence_audit.tsv')
 receipt=json.loads((O/'sequence_retrieval_receipt.json').read_text());receipt.update(primary_selection_rule=RULE,target_rows=len(rows),primary_sequence_count=sum(r['is_primary_for_analysis'] for r in rows));(O/'sequence_retrieval_receipt.json').write_text(js(receipt))
 correction={'rule':RULE,'before_panel_sha256':before,'after_panel_sha256':sha(path.read_bytes()),'changed_primary_slots':changes,'added_same_gene_record_slots':added,'canine_alias_source_chain':chain,'no_sequence_values_modified':True,'primary_choice_uses_sequence_similarity':False,'scientific_interpretation':'LCN1 human canonical P31025 retained as main; longer human RefSeq isoforms are sensitivity alternatives. OBP2B and Can f1 are same-gene/name records, not demonstrated separate canine paralogs.'};(O/'canonical_selection_and_alias_correction.json').write_text(js(correction));print(js({'changed':len(changes),'rows':len(rows),'sha256':correction['after_panel_sha256'],'changes':changes}))
if __name__=='__main__':main()
