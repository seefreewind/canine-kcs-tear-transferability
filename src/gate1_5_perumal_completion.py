"""Source-only discovery completion. Exact EMF text, no OCR or inferred t-tests."""
from pathlib import Path
import csv,json,hashlib,zipfile,struct,collections
R=Path(__file__).resolve().parents[1];O=R/'data/processed/gate1_5/curation';B=O/'perumal_libreoffice'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rel(p):return str(p.relative_to(R))
def write(p,rows):
 cols=list(dict.fromkeys(k for r in rows for k in r))
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,cols,delimiter='\t');w.writeheader();w.writerows(rows)
def main():
 source=O/'assets/PMC4951640/srep29629-s1.doc';converted=B/'srep29629-s1.docx';z=zipfile.ZipFile(converted);records={};tables={'1A':[],'1B':[]}
 for n in range(1,7):
  name=f'image{n}';d=z.read(f'word/media/{name}.emf');pos=0;out=[]
  while pos+8<=len(d):
   typ,size=struct.unpack_from('<II',d,pos)
   if size<8:raise ValueError('Invalid EMF size')
   if typ==84:
    x,y,nc,off=struct.unpack_from('<iiII',d,pos+36);out.append({'x':x,'y':y,'text':d[pos+off:pos+off+nc*2].decode('utf-16le')})
   pos+=size
  starts=[e for e in out if e['x']<50 and e['text'].isdigit()];rr=[]
  for j,e in enumerate(starts):
   lo=e['y']-8;hi=starts[j+1]['y']-8 if j+1<len(starts) else 99999;cells=[q for q in out if lo<=q['y']<hi];bins=[[]for _ in range(28 if n<=4 else 18)]
   for q in cells:
    x=q['x']
    if n<=4:i=0 if x<50 else 1 if x<300 else 2 if x<390 else 3 if x<480 else 4+round((x-502)/84)
    else:i=0 if x<50 else 1 if x<160 else 2 if x<330 else 3 if x<450 else 4 if x<580 else 5 if x<640 else 6 if x<760 else 7 if x<830 else 8 if x<950 else 9 if x<1030 else 10+round((x-1048)/80)
    bins[i].append(q['text'])
   values=[' '.join(c)for c in bins];rr.append({'source_image':name,'source_row':int(e['text']),'values':values});tables['1A' if n<=4 else '1B'].append(rr[-1])
  records[name]=out
 assert [x['source_row']for x in tables['1A']]==list(range(1,201));assert [x['source_row']for x in tables['1B']]==list(range(1,80))
 (B/'emf_coordinate_records.json').write_text(json.dumps(records,indent=2));(B/'vector_tables.json').write_text(json.dumps(tables,indent=2))
 de={x['values'][1]:x for x in tables['1B']}; made=[];registry=[];counts={}
 for label,sub,idx in [('DRYlip','B',4),('DRYaq','A',6),('DRYaqlip','C',8)]:
  co='Perumal2016_'+label+'_LFQ_discovery';cr=[]
  for a in tables['1A']:
   v=a['values'];match=[de[g] for g in v[2].split(';') if g in de];assert len(match)<=1
   d=match[0] if match else None;sig=d['values'][idx] if d else '';state={'increment':'SIG_UP','decrement':'SIG_DOWN','Non-signifcant':'QUANTIFIED_NS'}.get(sig,'NOT_DETECTED_OR_NOT_REPORTED');pv=d['values'][idx+1] if d else ''
   rr={'cohort_id':co,'parent_study_id':'10.1038/srep29629','doi_or_accession':'10.1038/srep29629','subtype_group':sub,'species':'Homo sapiens','disease_subtype':label,'contrast_standardized':'Disease vs. Healthy Control','protein_id_raw':v[3],'gene_symbol_raw':v[2],'protein_name_raw':v[1],'four_state':state,'direction':state[4:] if state.startswith('SIG_') else 'NS' if state=='QUANTIFIED_NS' else 'NOT_REPORTED','p_value':pv,'adj_p_value':'','fold_change':'','log2fc':'','source_author_SIG_report':state.startswith('SIG_'),'quantified_with_contrast_test':bool(d),'source_quantified_values_json':json.dumps(dict(zip(['CTRL_R1','CTRL_R2','CTRL_R3','DRYlip_R1','DRYlip_R2','DRYlip_R3','DRYaqlip_R1','DRYaqlip_R2','DRYaqlip_R3','DRYaq_R1','DRYaq_R2','DRYaq_R3'],v[4:16]))),'source_table_path':rel(source),'source_table_sha256':sha(source),'source_table_ref':f'Data1A row{a["source_row"]}; '+(f'Data1B row{d["source_row"]} {label}vsCTRL' if d else 'NO Data1B per-contrast test reported'),'extraction_sidecar_path':rel(B/'vector_tables.json'),'extraction_sidecar_sha256':sha(B/'vector_tables.json'),'source_significance_flag':sig,'significance_threshold':'Two-sample t-test on log2LFQ P<0.01; source Data1B author increment/decrement/non-significant flags; no FC cutoff','n_cases':20,'n_controls':20,'sampling_method':'Anesthetized basal Schirmer strip; PBS elution','platform':'Discovery LFQ/iBAQ 1DE LC-ESI-LTQ-Orbitrap MS/MS; MaxQuant1.4.1.2/Perseus','normalization_basis':'Equal2.5ug from each of20 subjects pooled50ug/group; MaxQuant LFQ enabled. Three technical replicates, not20 independently assayed biological samples.','reporting_scope':'discovery_bidirectional_source_pairwise_subset','analysis_version':'EXISTING_PARENT_COMPLETION','full_table_verified':True,'full_contrast_test_background':False,'pooled_sample_technical_test_limitation':True}
   cr.append(rr);made.append(rr)
  c=collections.Counter(x['four_state']for x in cr);counts[label]=dict(c)
  assert c['SIG_UP']+c['SIG_DOWN']=={'DRYlip':22,'DRYaq':58,'DRYaqlip':67}[label]
  registry.append({k:cr[0][k]for k in ['cohort_id','parent_study_id','doi_or_accession','subtype_group','species','disease_subtype','contrast_standardized','n_cases','n_controls','sampling_method','platform','normalization_basis','reporting_scope','significance_threshold','source_table_path','source_table_sha256','full_table_verified','full_contrast_test_background']}|{'inclusion_status':'EXISTING_PARENT_COMPLETION_POOLED_DISCOVERY','independence_group':'10.1038/srep29629','extracted_protein_count':200,'reported_quantification_groups':200,'measured_or_identified_protein_groups':200,'contrast_tested_protein_count':79,'n_sig_up':c['SIG_UP'],'n_sig_down':c['SIG_DOWN'],'n_quantified_ns':c['QUANTIFIED_NS'],'n_no_contrast_test_or_missing':c['NOT_DETECTED_OR_NOT_REPORTED'],'new_parent_quota_eligible':False,'notes':'Same published parent as old AIMS panel. LFQ discovery is separately recovered; AIMS remains targeted. Source pooled20/group and3technical replicates; individual-level uncertainty unavailable. Remaining121 quantified proteins lack published direct per-protein contrast test, not NS.'})
 write(O/'perumal_source_long.tsv',made);write(O/'perumal_registry.tsv',registry)
 receipt={'source_doc':{'path':rel(source),'sha256':sha(source)},'converted_docx':{'path':rel(converted),'sha256':sha(converted)},'method':'LibreOffice DOC→DOCX preserves vector EMF. Read exact Unicode EMR_EXTTEXTOUTW records, coordinate bins for source cells. No numeric t-test recomputation.','printed_p_boundary_audit':[{'gene':'HSPA1A','comparison':'DRYaq vsCTRL','source_label':'decrement','printed_p':'1.0E-02','decision':'Preserve author label; printed rounded boundary is not unrounded p'}],'column_order_visual_evidence':rel(B/'page_7.png'),'column_order':'Data1B DRYlip vsCTRL; DRYaq vsCTRL; DRYaqlip vsCTRL; iBAQ CTRL,DRYlip,DRYaq,DRYaqlip. Source P<0.01 header visually verified.','mineru_attempt':'flash pages7,8 failed PDF render worker disconnected; fallback pymupdf Markdown+render consulted','fallback_markdown':rel(B/'fallback.md'),'counts':counts,'discovery_vs_targeted':'Data1A/1B discovery LFQ separate from Data1E AIMS; same DOI parent, no new-parent quota','limitations':['20 pooled biological samples pergroup;3technical replicates are not independent patient-level replication','79 union DEG table includes direct source non-significance for other comparisons; remaining121 identified LFQ proteins do not acquire NS','No expression fold change inferred from iBAQ fraction or LFQ rounded replicate means'],'source_fulltext_path':'data/raw/pmc_papers/PMC4951640_ncbi.xml','source_fulltext_sha256':sha(R/'data/raw/pmc_papers/PMC4951640_ncbi.xml')}
 (O/'perumal_discovery_evidence.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(counts))
if __name__=='__main__':main()
