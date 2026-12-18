import concurrent.futures as cf,json
import pandas as pd
from Bio.Align import PairwiseAligner,substitution_matrices
from common import *
GENES=['LCN1','Can f 1','LYZ','LTF','PRR4','OPRPN','PROL1','LACRT','PIP','SCGB2A1','S100A8','S100A9','S100A12','MMP9','HSPB1','KRT1','KRT5','ANXA1','ALB','TF','IGHG','C3','SERPINA1']
def query(g,tax):
 q=f'(organism_id:{tax}) AND '+('(protein_name:"Can f 1" OR gene:LCN1)' if g=='Can f 1' else ('(gene:IGHG*)' if g=='IGHG' else f'(gene_exact:{g})'))
 d=fetch('https://rest.uniprot.org/uniprotkb/search',{'query':q,'format':'json','size':500})
 rows=d.get('results',[])
 if g not in ['Can f 1','IGHG']:
  allowed={g} if g!='PROL1' else {'PROL1','OPRPN'}
  rows=[x for x in rows if any(z.get('geneName',{}).get('value') in allowed for z in x.get('genes',[]))]
 reviewed=[x for x in rows if x.get('entryType')=='UniProtKB reviewed (Swiss-Prot)']
 if reviewed:rows=reviewed
 return sorted(rows,key=lambda x:(x.get('entryType')!='UniProtKB reviewed (Swiss-Prot)',x.get('proteinExistence',''),x['primaryAccession']))
def sym(p):return next((x.get('geneName',{}).get('value','') for x in p.get('genes',[]) if x.get('geneName')), '')
def main():
 tasks=[(g,t) for g in GENES for t in [9606,9615]]
 with cf.ThreadPoolExecutor(max_workers=6) as pool: results=dict(zip(tasks,pool.map(lambda x:query(*x),tasks)))
 mappings=[];anchors=[];audit=[]
 for g in GENES:
  hs=results[g,9606];ds=results[g,9615]
  # Can f 1 is queried independently; no assumed LCN1 equivalence.
  hom=fetch('https://rest.ensembl.org/homology/symbol/human/'+g,{'target_species':'canis_lupus_familiaris','type':'orthologues','content-type':'application/json'}) if g not in ['Can f 1','PROL1','IGHG'] else {}
  hh=[h for x in hom.get('data',[]) for h in x.get('homologies',[])]
  if not hs or not ds:
   anchors.append(dict(anchor=g,human_uniprot=';'.join(x['primaryAccession'] for x in hs),dog_uniprot=';'.join(x['primaryAccession'] for x in ds),human_gene=';'.join(filter(None,map(sym,hs))),dog_gene=';'.join(filter(None,map(sym,ds))),human_length=';'.join(str(x['sequence']['length']) for x in hs),dog_length=';'.join(str(x['sequence']['length']) for x in ds),verification_status='UNRESOLVED_NO_EXACT_GENE_MATCH',global_identity_percent='',identity_basis='not computed; no assumed functional substitute'))
   mappings.append(dict(anchor=g,human_uniprot=hs[0]['primaryAccession'] if hs else '',dog_uniprot='',relation_type='unmapped',evidence='missing exact gene match; inspect family audit'))
   continue
  # Save every candidate, do not silently select one of multiple canine accessions.
  for h in hs:
   for d in ds:
    hgene=sym(h);dgene=sym(d)
    he={z['id'] for z in h.get('uniProtKBCrossReferences',[]) if z['database']=='Ensembl'}
    de={z['id'] for z in d.get('uniProtKBCrossReferences',[]) if z['database']=='Ensembl'}
    # Cross references contain transcript IDs and gene properties.
    for p,ss in [(h,he),(d,de)]:
     for z in p.get('uniProtKBCrossReferences',[]):
      if z['database']=='Ensembl':ss.update(v['value'].split('.')[0] for v in z.get('properties',[]) if v['key']=='GeneId')
    matched=[x for x in hh if x['source']['id'].split('.')[0] in he and x['target']['id'].split('.')[0] in de]
    relation=matched[0]['type'] if len(matched)==1 else 'unmapped'
    a=PairwiseAligner();a.substitution_matrix=substitution_matrices.load('BLOSUM62');a.open_gap_score=-10;a.extend_gap_score=-0.5
    al=a.align(h['sequence']['value'],d['sequence']['value'])[0];ident=100*sum(x==y and x!='-' for x,y in zip(al[0],al[1]))/len(al[0])
    row=dict(anchor=g,human_uniprot=h['primaryAccession'],dog_uniprot=d['primaryAccession'],human_gene=hgene,dog_gene=dgene,relation_type=relation,human_reviewed=h['entryType'],dog_reviewed=d['entryType'],human_length=h['sequence']['length'],dog_length=d['sequence']['length'],global_identity_percent=round(ident,3),identity_basis='global BLOSUM62; gap open -10 extend -0.5; identical/alignment columns including gaps',verification_status='COMPARA_VERIFIED' if matched else 'UNRESOLVED_COMPARA_NOT_LINKED',evidence='archived UniProt primaryAccession + Ensembl gene cross-reference intersection')
    anchors.append(row);mappings.append(row)
  for p in hs+ds:
   for secondary in p.get('secondaryAccessions',[]):audit.append(dict(secondary=secondary,primary=p['primaryAccession']))
 pd.DataFrame(mappings).fillna('').drop_duplicates().to_csv(OUT/'unified_ortholog_map.tsv',sep='\t',index=False)
 pd.DataFrame(anchors).fillna('').drop_duplicates().to_csv(OUT/'anchor_families_audit.tsv',sep='\t',index=False)
 pd.DataFrame(audit,columns=['secondary','primary']).drop_duplicates().to_csv(OUT/'secondary_accession_audit.tsv',sep='\t',index=False)
 (OUT/'uniprot_candidates.json').write_text(json.dumps({f'{g}:{t}':r for (g,t),r in results.items()},indent=2))
 print('anchor rows',len(anchors),'mapping rows',len(mappings),flush=True)
if __name__=='__main__':main()
