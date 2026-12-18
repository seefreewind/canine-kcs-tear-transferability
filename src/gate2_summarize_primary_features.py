"""Derived primary-only feature counts; no frozen panel or cached evidence is changed."""
from pathlib import Path
import json,hashlib,io,re
import pandas as pd
from Bio import SeqIO
R=Path(__file__).resolve().parents[1];O=R/'data/processed/gate2'
def js(x):return json.dumps(x,ensure_ascii=False,sort_keys=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 panel=O/'target_panel_sequences.tsv';before=sha(panel);d=pd.read_csv(panel,sep='\t',dtype=str).fillna('');d=d[d.is_primary_for_analysis.str.lower().eq('true')];out=[]
 for key,g in d.groupby(['protein_accession','accession_version','taxon'],sort=True):
  assert g.sequence_sha256.nunique()==1
  sources=sorted(set(g.feature_evidence_path)-{''});p=None;source='';record=None
  for path in sources:
   text=(R/path).read_text()
   if text.lstrip().startswith('{'):
    z=json.loads(text)
    if z.get('sequence',{}).get('value')==g.iloc[0]['sequence'] and isinstance(z.get('features'),list):p=z;source=path;break
  r=g.iloc[0];sig=[];ch=[];dis=[];gly=[];pf=[];status='FEATURE_ANNOTATION_UNAVAILABLE';dc=gc='NA';annotation_acc=''
  if p is not None:
   status='UNIPROT_CANONICAL_FEATURE_ENUMERATION' if p['primaryAccession']==key[0] else 'EXACT_SAME_SEQUENCE_UNIPROT_FEATURE_PROXY';annotation_acc=p['primaryAccession'];ff=p['features']
   sig=[x for x in ff if x['type']=='Signal'];ch=[x for x in ff if x['type']=='Chain'];dis=[x for x in ff if x['type']=='Disulfide bond'];gly=[x for x in ff if x['type']=='Glycosylation'];dc=len(dis);gc=len(gly);pf=sorted({x['id'] for x in p.get('uniProtKBCrossReferences',[]) if x.get('database')=='Pfam'})
  else:
   # RefSeq does not promise complete PTM enumeration. Positive explicit features
   # are retained; missing Bond/Site annotations never imply biochemical zero.
   for path in sources:
    text=(R/path).read_text()
    if not text.startswith('LOCUS'):continue
    rr=[x for x in SeqIO.parse(io.StringIO(text),'genbank') if x.id==key[0]]
    if rr:record=rr[0];source=path;break
   if record:
    status='REFSEQ_PARTIAL_FEATURE_ANNOTATION_NOT_COMPLETE_PTM_COVERAGE'
    for f in record.features:
     desc=js(f.qualifiers);loc=str(f.location);x={'feature_type':f.type,'location':loc,'qualifiers':f.qualifiers}
     if f.type=='sig_peptide':sig.append(x)
     if f.type=='mat_peptide':ch.append(x)
     if f.type in ['Bond','Site','misc_feature'] and re.search(r'disulfide',desc,re.I):dis.append(x)
     if f.type in ['Site','misc_feature'] and re.search(r'glycosylation|N-linked|O-linked|glycan|carbohydrate',desc,re.I):gly.append(x)
     for v in f.qualifiers.get('db_xref',[]):
      if re.fullmatch(r'Pfam:PF[0-9]+',v):pf.append(v.split(':',1)[1])
    if dis:dc=len(dis)
    if gly:gc=len(gly)
  iprstatus=str(r['interpro_status']);known=iprstatus in ['INTERPRO_COORDINATES_AVAILABLE','INTERPRO_IDS_ONLY_COORDINATES_UNAVAILABLE'];ipr=sorted(set(json.loads(r['interpro_ids_json'] or '[]'))) if known else [];pf=sorted(set(pf))
  out.append({'protein_accession':key[0],'accession_version':key[1],'taxon':key[2],'sequence_sha256':r['sequence_sha256'],'target_labels_json':js(sorted(set(g.target_label))),'pair_ids_json':js(sorted(set(g.pair_id))),'selected_primary_rows':len(g),'annotation_source_accession':annotation_acc,'annotation_source_path':source,'all_feature_evidence_paths_json':js(sources),'feature_annotation_status':status,'signal_annotation_status':r['signal_status'],'signal_intervals_json':js(sig) if sig else r['signal_intervals_json'],'chain_annotation_status':r['mature_status'],'chain_intervals_json':js(ch) if ch else r['chain_intervals_json'],'annotated_disulfide_bond_count':dc,'annotated_glycosylation_site_count':gc,'disulfide_bond_annotations_json':js(dis) if dc!='NA' else 'NA','glycosylation_annotations_json':js(gly) if gc!='NA' else 'NA','interpro_ids_json':js(ipr) if known else 'NA','interpro_count':len(ipr) if known and ipr else 'NA','interpro_annotation_status':iprstatus,'pfam_ids_json':js(pf) if pf else 'NA','pfam_count':len(pf) if pf else 'NA','pfam_annotation_status':'ANNOTATED_IDS_AVAILABLE' if pf else 'NO_PFAM_ANNOTATION_UNVERIFIED','count_interpretation':'Counts enumerate reported source annotations, never biochemical measurements. UniProt zero means no feature of that type in a retrieved full annotation list, not proven absence. Missing/partial RefSeq PTM annotation and missing domain annotations remain NA.'})
 assert sha(panel)==before
 pd.DataFrame(out).to_csv(O/'protein_feature_summary.tsv',sep='\t',index=False)
 print('Unique selected accession/version/taxon:',len(out),'panel SHA unchanged:',before)
if __name__=='__main__':main()
