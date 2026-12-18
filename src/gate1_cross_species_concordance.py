"""Pre-specified sparse cross-species sign/set tests. All outputs isolated to Gate1."""
from pathlib import Path
import zipfile
import json,math,re,hashlib
import numpy as np
import pandas as pd
from scipy.stats import hypergeom,binomtest,binom
from lxml import etree
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'data/processed/gate1'
SEED=20261216;B=10000
GROUPS=['A','B','C'];DOG_GROUPS=['Canine-KCS','Canine-CsA','Canine-NonKCS-Control']
def read(p):return pd.read_csv(p,sep='\t',dtype=str).fillna('')
def flag(v):return str(v).lower() in ['true','1','yes']
def encode(d):return d.to_csv(sep='\t',index=False,na_rep='NA',lineterminator='\n',float_format='%.12g').encode()
def combine(d):
 result={}
 for gene,g in d.groupby('ortholog_key',sort=True):
  signs=set(g.direction)&{'UP','DOWN'}
  result[gene]=next(iter(signs)) if len(signs)==1 else ('CONFLICT' if len(signs)>1 else 'NOT_REPORTED')
 return result

def effect(dog,human):
 keys=sorted(set(dog)&set(human));n=len(keys);same=sum(dog[x]==human[x] for x in keys)
 return n,same,same/n if n else np.nan

def directional(x):return {g:s for g,s in x.items() if s in ['UP','DOWN']}
def empirical(observed,null):
 vals=np.asarray(null);vals=vals[np.isfinite(vals)]
 return (1+int(np.sum(vals>=observed-1e-12)))/(1+len(vals)) if np.isfinite(observed) and len(vals) else np.nan

def permute_sets(dog,humans,universe,seed,B):
 genes=sorted(universe);k=len(dog);up=sum(x=='UP' for x in dog.values())
 null={h:{'overlap':np.zeros(B,dtype=int),'sign':np.full(B,np.nan)} for h in humans}
 rng=np.random.default_rng(seed)
 if not k or len(genes)<k:return null
 # Draws, gene ordering, and sign-label allocation are shared among all fixed
 # human targets. The dog set size and number of UP/DOWN genes are unchanged.
 for b in range(B):
  chosen=rng.choice(len(genes),size=k,replace=False)
  signs={genes[idx]:('UP' if j<up else 'DOWN') for j,idx in enumerate(chosen)}
  for label,h in humans.items():
   n,_,rate=effect(signs,h);null[label]['overlap'][b]=n;null[label]['sign'][b]=rate
 return null

def bh_family(frames):
 tests=[]
 for d in frames.values():
  for col in [c for c in d if c.startswith('p_')]:d['fdr_'+col[2:]]=np.nan
 for table,d in frames.items():
  for i,row in d.iterrows():
   for col in [c for c in d if c.startswith('p_')]:
    if pd.notna(row[col]):tests.append((float(row[col]),table,i,col))
 tests.sort(key=lambda x:(x[0],x[1],x[2],x[3]));m=len(tests);adjusted=1.
 for rank in range(m,0,-1):
  p,table,i,col=tests[rank-1];adjusted=min(adjusted,p*m/rank,1.)
  frames[table].loc[i,'fdr_'+col[2:]]=max(p,adjusted)
 return m

def minimum_n(alpha=.05):
 return next(n for n in range(1,1000) if min(1.,2**(1-n))<=alpha)
def power_metrics(n):
 if not n:return dict(min_exact_two_sided_p=np.nan,nominal_max_power_upper_bound=np.nan,design_power_p080=np.nan)
 minimum=min(1.,2.**(1-n));reject=[k for k in range(n+1) if binomtest(k,n,.5,alternative='two-sided').pvalue<=.05]
 return dict(min_exact_two_sided_p=minimum,nominal_max_power_upper_bound=1. if reject else 0.,design_power_p080=float(sum(binom.pmf(k,n,.8) for k in reject)))

def stat_scope(evidence,human,scope,B=B,seed=SEED):
 strict=evidence[evidence.strict_pair_eligible.map(flag)&evidence.ortholog_key.ne('')].copy()
 background_rows=read(OUT/'analysis_backgrounds.tsv')
 background_names={'observed_strict_ortholog_union':'U_union','L1_baseline_observed_strict_ortholog_union':'U_L1_baseline'}
 backgrounds={background_names.get(name,name):set(g.ortholog_key)-{''} for name,g in background_rows.groupby('background_id',sort=True)}
 dog={g:directional(combine(strict[(strict.source_species.str.contains('Canis',case=False))&strict.subtype_group.eq(g)])) for g in DOG_GROUPS}
 rows=[];differences=[];excluded=[]
 for bgname,background in backgrounds.items():
  for species_group,sets in [('canine',dog),('human',human)]:
   for label,mapping in sets.items():excluded.append(dict(scope_analysis=scope,background=bgname,role=species_group,group=label,original_directional_gene_count=len(mapping),retained_gene_count=len(set(mapping)&background),excluded_count=len(set(mapping)-background),excluded_gene_keys=';'.join(sorted(set(mapping)-background))))
  fixed={label:{g:s for g,s in values.items() if g in background} for label,values in human.items()}
  fixed['Canine-Diabetes']={g:s for g,s in dog['Canine-NonKCS-Control'].items() if g in background}
  for canine in DOG_GROUPS:
   observed={g:s for g,s in dog[canine].items() if g in background}
   labels=GROUPS+(['Canine-Diabetes'] if canine=='Canine-KCS' else [])
   targets={h:fixed[h] for h in labels}
   # Stable independent seeds for canine/background; shared null among targets.
   salt=int(hashlib.sha256((bgname+'|'+canine).encode()).hexdigest()[:8],16)
   null=permute_sets(observed,targets,background,np.random.SeedSequence([seed,salt]),B)
   for h in labels:
    n,same,rate=effect(observed,targets[h]);N=len(background);D=len(observed);H=len(targets[h])
    row=dict(scope_analysis=scope,background=bgname,canine_group=canine,target_group=h,analysis_role='negative_control' if h=='Canine-Diabetes' else ('primary' if canine=='Canine-KCS' else 'exploratory'),universe_gene_count=N,canine_gene_count=D,target_gene_count=H,overlap_n=n,concordant_n=same,opposite_n=n-same,sign_concordance=rate,null_valid_sign_replicates=int(np.isfinite(null[h]['sign']).sum()),permutation_B=B,seed=seed,
     p_overlap_empirical=empirical(n,null[h]['overlap']) if N else np.nan,p_sign_empirical=empirical(rate,null[h]['sign']) if n else np.nan,p_overlap_hypergeom=float(hypergeom.sf(n-1,N,H,D)) if N else np.nan,p_sign_binomial=float(binomtest(same,n,.5).pvalue) if n else np.nan,status='TESTABLE' if n else 'OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP',shared_gene_keys=';'.join(sorted(set(observed)&set(targets[h]))),nominal_min_n_all_concordant=minimum_n(),**power_metrics(n))
    rows.append(row)
   if canine=='Canine-KCS':
    na,_,ra=effect(observed,targets['A']);nb,_,rb=effect(observed,targets['B'])
    delta=ra-rb if na and nb else np.nan
    null_delta=null['A']['sign']-null['B']['sign'];null_overlap_delta=null['A']['overlap']-null['B']['overlap']
    differences.append(dict(scope_analysis=scope,background=bgname,contrast='KCS_to_A_minus_KCS_to_B',sign_delta_A_minus_B=delta,overlap_delta_A_minus_B=na-nb,A_overlap_n=na,B_overlap_n=nb,p_sign_delta_empirical=empirical(delta,null_delta),p_overlap_delta_empirical=empirical(na-nb,null_overlap_delta) if len(background) else np.nan,null_valid_paired_sign_replicates=int(np.isfinite(null_delta).sum()),permutation_B=B,seed=seed,status='TESTABLE' if na and nb else 'OVERLAP_DELTA_TESTABLE_SIGN_DELTA_UNDEFINED'))
 frames={'concordance_permutation_tests.tsv':pd.DataFrame(rows),'ADDE_EDE_paired_null_difference.tsv':pd.DataFrame(differences)}
 frames['background_exclusions.tsv']=pd.DataFrame(excluded)
 return frames

def stat_tables(evidence,B=B,seed=SEED):
 consensus=read(OUT/'human_subtype_consensus.tsv');collected={}
 for scope in ['all_scopes','bidirectional_only']:
  selected=consensus[consensus.scope_analysis.eq(scope)]
  human={g:dict(selected[(selected.subtype_group==g)&selected.consensus_direction.isin(['UP','DOWN'])][['ortholog_key','consensus_direction']].itertuples(index=False,name=None)) for g in GROUPS}
  frames=stat_scope(evidence,human,scope,B,seed)
  for name,d in frames.items():collected.setdefault(name,[]).append(d)
 combined={name:pd.concat(dfs,ignore_index=True) for name,dfs in collected.items()}
 statframes={k:d for k,d in combined.items() if k!='background_exclusions.tsv'}
 count=bh_family(statframes)
 for d in statframes.values():d['fdr_family_size']=count
 return combined

def canine_consensus(evidence):
 d=evidence[evidence.source_species.str.contains('Canis',case=False)&evidence.subtype_group.isin(DOG_GROUPS)&evidence.strict_pair_eligible.map(flag)&evidence.ortholog_key.ne('')]
 rows=[]
 for (contrast,gene),g in d.groupby(['subtype_group','ortholog_key'],sort=True):
  signs=set(g.direction)&{'UP','DOWN'}
  rows.append(dict(canine_group=contrast,ortholog_key=gene,human_gene_symbol=';'.join(sorted(set(g.human_gene_symbol)-{''})),consensus_direction=next(iter(signs)) if len(signs)==1 else ('CONFLICT' if len(signs)>1 else 'NOT_REPORTED'),n_parent_studies=g.parent_study_id.nunique(),parent_studies=';'.join(sorted(set(g.parent_study_id))),source_directions_json=json.dumps(sorted(signs)),source_protein_names=';'.join(sorted(set(g.protein_name_raw)-{''}))))
 return pd.DataFrame(rows)

def panel(evidence):
 mapping=read(ROOT/'data/processed/unified_ortholog_map_v2.tsv');anchors=read(ROOT/'data/processed/anchor_families_audit_v2.tsv')
 l2=evidence[evidence.source_species.str.contains('Canis',case=False)&evidence.subtype_group.isin(DOG_GROUPS)]
 hc=read(OUT/'human_subtype_consensus.tsv');hc=hc[hc.scope_analysis.eq('all_scopes')]
 human={g:{r.ortholog_key:r for r in hc[hc.subtype_group.eq(g)].itertuples()} for g in GROUPS}
 cc=canine_consensus(evidence);dog_cons={(r.canine_group,r.ortholog_key):r.consensus_direction for r in cc.itertuples()}
 out=[]
 # Every L2 named protein remains visible, including Ig, family-only and unresolved.
 for _,row in l2.iterrows():
  for group in GROUPS:
   strict=flag(row.strict_pair_eligible);hr=human[group].get(row.ortholog_key) if row.ortholog_key else None
   h=hr.consensus_direction if hr is not None else 'NOT_REPORTED'
   s=row.direction;merged=dog_cons.get((row.subtype_group,row.ortholog_key),'NOT_REPORTED')
   status='NON_ORTHOLOG_PANEL' if not strict else ('CANINE_CONFLICT' if merged=='CONFLICT' else ('HUMAN_CONFLICT' if h in ['CONFLICT','DISCORDANT'] else (('CONCORDANT_UP' if merged=='UP' else 'CONCORDANT_DOWN') if merged==h else 'OPPOSITE_DIRECTION') if merged in ['UP','DOWN'] and h in ['UP','DOWN'] else 'NOT_REPORTED_OR_NON_DIRECTIONAL'))
   out.append(dict(panel_kind='CANINE_L2_PROTEIN',panel_label=row.get('protein_name_raw','') or row.get('gene_symbol_raw','') or row.get('protein_id_raw',''),cohort_id=row.cohort_id,source_key=row.source_key,canine_group=row.subtype_group,human_group=group,ortholog_key=row.ortholog_key,canine_direction=s,canine_gene_consensus_direction=merged,human_direction=h,human_assessment_status=('NOT_ASSESSED_OR_NOT_REPORTED' if h=='NOT_REPORTED' else 'REPORTED'),human_consensus_status=hr.consensus_status if hr is not None else 'NOT_REPORTED',human_n_parent_reported=int(hr.n_reported) if hr is not None else 0,human_directional_core=hr.directional_core if hr is not None else False,pair_status=status,evidence_tier=row.evidence_tier,relation_type=row.relation_type))
 # Anchors appear even when no named dog disease measurement was reported.
 for _,anchor in anchors.iterrows():
  dogids=set(str(anchor.get('dog_canonical_uniprot','')).split(';'))-{''}
  candidates=mapping[mapping.source_canonical_uniprot.isin(dogids)]
  keys=set(candidates.source_key)
  for canine in DOG_GROUPS:
   chosen=l2[(l2.source_key.isin(keys)|l2.source_canonical_uniprot.isin(dogids))&l2.subtype_group.eq(canine)]
   for group in GROUPS:
    dirs=set(chosen.direction)&{'UP','DOWN'};direction=next(iter(dirs)) if len(dirs)==1 else ('CONFLICT' if len(dirs)>1 else 'NOT_REPORTED')
    # Provider ortholog_key is the verified human gene symbol; stable IDs remain provenance.
    humanids=set(str(anchor.get('human_canonical_uniprot','')).split(';'))-{''}
    linked=evidence[evidence.human_canonical_uniprot.map(lambda value:bool((set(value.split(';'))-{''})&humanids))]
    anchor_keys=(set(linked.ortholog_key)|set(chosen.ortholog_key)|set(str(anchor.get('gene_symbol_raw','')).split(';')))-{''}
    anchor_keys={k for k in anchor_keys if k in human[group]}
    detail={k:{'direction':human[group][k].consensus_direction,'status':human[group][k].consensus_status,'n_parent_reported':int(human[group][k].n_reported)} for k in sorted(anchor_keys) if k in human[group]}
    hdirs={r['direction'] for r in detail.values()};hdirection=next(iter(hdirs)) if len(hdirs)==1 else ('MULTIPLE_GENE_DIRECTIONS' if hdirs else 'NOT_REPORTED')
    out.append(dict(panel_kind='ANCHOR',panel_label=anchor.anchor,human_gene_direction_details_json=json.dumps(detail,sort_keys=True),cohort_id=';'.join(sorted(set(chosen.cohort_id))),source_key=';'.join(sorted(set(chosen.source_key))),canine_group=canine,human_group=group,ortholog_key=';'.join(sorted(anchor_keys)),canine_direction=direction,human_direction=hdirection,human_assessment_status=('NOT_ASSESSED_OR_NOT_REPORTED' if hdirection=='NOT_REPORTED' else 'REPORTED'),pair_status='ANCHOR_CONTEXT_PANEL',evidence_tier=anchor.evidence_tier,relation_type=anchor.relation_type))
 return pd.DataFrame(out).drop_duplicates()

def sampling_audit(evidence=None):
 path=ROOT/'data/raw/pmc_papers/PMC9768899_ncbi.xml';root=etree.parse(str(path));paragraphs=[' '.join(p.itertext()) for p in root.findall('.//p')]
 mt=next(t for t in paragraphs if t.startswith('The study demonstrated the downregulation of actin'))
 mtpart,ospart=mt.split('When tears were collected using OS',1)
 # Exact reported p values are parsed from source paragraphs, never reconstructed.
 def parse(text,direction,contrast):
  pairs=re.findall(r'([A-Za-z][A-Za-z,\- 0-9]+?)\s*\(\s*P-value\s*=\s*([.0-9]+)\s*\)',text)
  rows=[]
  for name,p in pairs:
   name=re.sub(r'^.*?(?:downregulation of |proteins such as )','',name).strip(' ,');name=re.sub(r'^and ','',name)
   rows.append(dict(panel_kind='ORIGINAL_METHOD_COMPARISON',protein_name=name,contrast=contrast,direction_reported=direction,p_value=float(p),nominal_p_lt005=float(p)<.05,sampling_status='REPORTED_METHOD_DIFFERENCE' if float(p)<.05 else 'REPORTED_NONSIGNIFICANT_COMPARISON',source_table_ref=str(path.relative_to(ROOT))+'#Results:method-comparison-paragraph',source_quote=text))
  return rows
 rows=parse(mtpart,'DOWN','Microcapillary vs Schirmer')+parse(ospart,'UP','Ophthalmic sponge vs Schirmer')
 aliases={'ALB':'albumin','LTF':'lactoferrin','ACTB':'actin, cytoplasmic 1','AFP':'alpha fetoprotein','HP':'haptoglobin','ALDH3A1':'aldehyde dehydrogenase, dimeric NADP-preferring','MCL1':'induced myeloid leukemia cell differentiation protein Mcl-1 homolog','KRT75':'keratin 75','NCCRP1':'NCCRP1, F-box associated domain containing','SFN':'stratifin'}
 original=list(rows)
 anchors=read(ROOT/'data/processed/anchor_families_audit_v2.tsv')
 panel=[{'panel_kind':'ANCHOR','protein_name':a,'gene_symbol':a,'source_key':'','cohort_id':''} for a in anchors.anchor]
 if evidence is not None:
  l2=evidence[evidence.source_species.str.contains('Canis',case=False)&evidence.subtype_group.isin(DOG_GROUPS)]
  for row in l2.drop_duplicates(['cohort_id','source_key']).itertuples():panel.append({'panel_kind':'CANINE_L2','protein_name':row.protein_name_raw or row.protein_id_raw,'gene_symbol':row.source_gene_symbols,'source_key':row.source_key,'cohort_id':row.cohort_id})
 for item in panel:
  genes=set(item['gene_symbol'].split(';'));names={aliases[g].lower() for g in genes if g in aliases}
  names.add(item['protein_name'].lower())
  matched=[r for r in original if r['protein_name'].lower() in names]
  if matched:
   for r in matched:rows.append({**r,**item,'source_reported_protein_name':r['protein_name'],'alias_basis':'Exact source name or gene/protein link explicitly named in original Figure4/Results; alias does not create an unreported comparison'})
  else:rows.append({**item,'contrast':'Collection method audit','direction_reported':'NOT_REPORTED','p_value':np.nan,'nominal_p_lt005':'','sampling_status':'NOT_TESTED_OR_NOT_REPORTED','source_table_ref':str(path.relative_to(ROOT))+'#Tab1;Results','source_quote':'No explicit named sampling comparison located for this identity. Unlisted proteins cannot be labeled unaffected.'})
 # Verify the downloaded Additional file1 content without quantitative image extraction.
 inventory=read(ROOT/'data/processed/supplements_v2_inventory.tsv')
 for asset in inventory[inventory.doi.eq('10.1186/s12917-022-03543-7')].itertuples():
  if asset.path.endswith('.docx'):
   with zipfile.ZipFile(ROOT/asset.path) as z:description=' '.join(etree.fromstring(z.read('word/document.xml')).itertext())
   rows.append(dict(panel_kind='SUPPLEMENT_METADATA',protein_name='Additional file1',contrast='Collection method audit',direction_reported='NOT_APPLICABLE',p_value=np.nan,nominal_p_lt005='',sampling_status='UNCROPPED_GELS_NO_PROTEIN_DIRECTION_TABLE_EXTRACTED',source_table_ref=asset.path,source_quote=description))
 return pd.DataFrame(rows)

PROTOCOL={'seed':SEED,'B':B,'estimand':'Primary all_scopes non-conflict human UP/DOWN consensus; bidirectional_only sensitivity; SINGLE_STUDY_ONLY retained labeled in human_subtype_consensus; core flag does not filter all sparse comparisons.','null':'Dog gene-label resampling without replacement; retain filtered dog set size and UP/DOWN counts; human sets fixed; null shared across A/B/C and paired delta.','backgrounds':{'U_union':'Union of all strict eligible gene keys across evidence including baseline','U_L1_baseline':'Strict eligible canine L1 baseline detection gene keys','identity_audit_clean_sensitivity':'Additional provider-specified backgrounds exclude genes without non-suspect identity support; all planned tests included in the same BH family'},'direction_consensus':'Within a canine contrast, any UP and DOWN across parent studies gives CONFLICT and is excluded from signed tests; no vote or effect reconstruction. Human evidence follows same any-conflict rule.','null_zero_overlap':'Observed zero overlap: sign concordance and sign-test p/FDR NA; overlap count remains testable with empirical and hypergeometric upper-tail p=1. Null zero-overlap sign rate NA; conditional valid-replicate denominator recorded. Overlap null retains zero. Paired overlap-count difference is testable even if observed A and B overlaps are both zero; this is a count delta, never an undefined overlap ratio. Paired sign-rate null requires both target overlaps >0.','tails':'Empirical tests one-sided enrichment/concordance/A>B; hypergeometric upper tail; binomial exact two-sided p0=.5. All tails fixed before observed outcomes.','FDR':'One BH family across all finite p_ columns in both statistical tables, including exploratory/negative-control/statistic/background tests.','power':'Exact n and minimum attainable two-sided binomial p=2^(1-n). Max power upper bound 0 if no outcome can reject at alpha.05;1 otherwise. Design power assumes independent Bernoulli concordance p=.8, never posthoc observed power.','gene_unit':'Unique verified human gene symbol ortholog_key; stable GeneID/Ensembl IDs remain provenance; official one-to-many mappings remain separate human gene keys and can induce dependent gene outcomes; no claim of independent biological replicates. Binomial p0=.5 is a reference model; label permutation conditions on observed sign margins.', 'limitations':'Selected/targeted protein lists are not complete assay backgrounds; U backgrounds are sensitivity inventories, not whole tear proteomes. Overlap is association, not causality, mechanism, drug efficacy or validated translation.'}
def compute_outputs(evidence_path=None,B=B,seed=SEED):
 evidence=read(evidence_path or OUT/'gene_direction_evidence.tsv')
 frames=stat_tables(evidence,B=B,seed=seed)
 frames['cross_species_gene_matrix.tsv']=panel(evidence)
 frames['canine_gene_direction_consensus.tsv']=canine_consensus(evidence)
 hc=read(OUT/'human_subtype_consensus.tsv');frames['human_conflicts_excluded.tsv']=hc[hc.consensus_direction.eq('DISCORDANT')].copy()
 frames['sampling_confounding_audit.tsv']=sampling_audit(evidence)
 result={name:encode(frame) for name,frame in sorted(frames.items())}
 protocol={**PROTOCOL,'B':B,'seed':seed};result['concordance_null_protocol.json']=(json.dumps(protocol,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
 return result

def replay(evidence_path=None,B=B,seed=SEED):
 """Pure deterministic replay: return filename->bytes, perform no writes."""
 return compute_outputs(evidence_path,B,seed)
def main():
 first=replay();second=replay()
 if first!=second:raise AssertionError('Repeated B10000 fixed-seed replay differed bytewise')
 OUT.mkdir(parents=True,exist_ok=True)
 for name,payload in first.items():(OUT/name).write_bytes(payload)
 input_names=['gene_direction_evidence.tsv','analysis_backgrounds.tsv','human_subtype_consensus.tsv']
 receipt={'seed':SEED,'B':B,'identical_replays':True,'input_sha256':{name:hashlib.sha256((OUT/name).read_bytes()).hexdigest() for name in input_names},'outputs':{name:hashlib.sha256(value).hexdigest() for name,value in first.items()}}
 (OUT/'concordance_reproducibility.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
 print('Concordance: two deterministic replays byte-identical; outputs',len(first),flush=True)
if __name__=='__main__':main()
