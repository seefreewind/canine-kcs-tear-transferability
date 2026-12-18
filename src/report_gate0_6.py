"""Gate0.6 engineering-resolution audit; never treats orthology as source ID resolution."""
import json,re,hashlib
from pathlib import Path
import pandas as pd
from common import ROOT,OUT
KEY=['cohort_id','protein_id_raw','gene_symbol_raw','protein_name_raw','source_species']
ANCHORS={'LCN1','Can f 1','LYZ','LTF','PRR4','OPRPN','PROL1','LACRT','PIP','SCGB2A1','S100A8','S100A9','S100A12','MMP9','HSPB1','KRT1','KRT5','ANXA1','ALB','TF','IGHG','C3','SERPINA1'}
# Producers and tests share these paths; historical tables remain untouched.
PATHS={'map':OUT/'unified_ortholog_map_v2.tsv','anchors':OUT/'anchor_families_audit_v2.tsv','diagnostics':ROOT/'reports/unmapped_diagnostics.tsv','coverage':OUT/'coverage_v2.tsv'}
TIERS={'TIER1_ENSEMBL_COMPARA','TIER2_NCBI_OR_HCOP_ORTHOLOG','TIER3_PARALOG_OR_FAMILY_ONLY','TRUE_ABSENCE_OR_UNANNOTATED_IN_DOG'}
DIAGNOSTIC_BUCKETS={'A','B','C','D'}
API_FAILURE_BUCKET='A'
D_TIER='EXCLUDED_CONTAMINANT_OR_FRAGMENT'
def source_resolved(d):return d.canonical_resolution_status.eq('RESOLVED_WITHIN_SPECIES')
def bridge_unresolved(d):return d.evidence_tier.eq('UNRESOLVED_ID_BRIDGE')
def read(p):
 d=pd.read_csv(p,sep='\t',dtype=str).fillna('')
 if 'is_immunoglobulin' not in d and 'evidence_tier' in d:d['is_immunoglobulin']=d.evidence_tier.eq('IG_MULTILOCUS').map({True:'True',False:'False'})
 if 'initial_bucket' in d and 'diagnostic_bucket' not in d:d['diagnostic_bucket']=d.initial_bucket
 if 'evidence_tier' in d and 'biological_tier' not in d:d['biological_tier']=d.evidence_tier
 return d
def evidence_paths(value):
 try:
  decoded=json.loads(value)
  if isinstance(decoded,list):return decoded
 except (ValueError,TypeError):pass
 return [x for x in value.split(';') if x]

def truth(x):return str(x).lower() in ['true','1','yes']
def old_inputs():
 m=read(OUT/'unified_ortholog_map.tsv');m=m[m.cohort_id!='']
 rows=[]
 for _,group in m.groupby(KEY,sort=False,dropna=False):
  row=group.iloc[0].copy()
  if group.mapping_status.eq('COMPARA_VERIFIED_ORTHOLOG').any():row['mapping_status']='COMPARA_VERIFIED_ORTHOLOG'
  row['is_immunoglobulin']='True' if group.is_immunoglobulin.map(truth).any() else 'False'
  rows.append(row)
 return pd.DataFrame(rows)

def baseline_nonig_inputs(current):
 old=old_inputs();keys=set(old.loc[~old.is_immunoglobulin.map(truth),KEY].itertuples(index=False,name=None))
 mask=[key in keys for key in current[KEY].itertuples(index=False,name=None)]
 return current.loc[mask].copy()

def canonical_registry():
 registry=json.loads((OUT/'uniprot_candidates.json').read_text())
 entries={p['primaryAccession']:p for group in registry.values() for p in group}
 aliases={a:p['primaryAccession'] for p in entries.values() for a in p.get('secondaryAccessions',[])}
 aliases.update({x:x for x in entries})
 return entries,aliases

def legacy_source_resolution(row,entries,aliases):
 # Trace raw accession tokens to real archived primary/secondary records. A human
 # homolog accession is never used to infer canonical resolution of a dog input.
 expected={'Homo sapiens':'9606','Canis lupus familiaris':'9615'}.get(row['source_species'],'')
 if not expected:return ''
 tokens=[x for x in re.split(r'[;,\s]+',row['protein_id_raw']) if x]
 normalized=[]
 for token in tokens:
  accession=token.split('|')[1] if '|' in token and len(token.split('|'))>1 else token
  canonical=aliases.get(accession) or aliases.get(accession.rsplit('-',1)[0])
  if not canonical:return ''
  actual=str(entries[canonical].get('organism',{}).get('taxonId',''))
  if actual!=expected:return ''
  normalized.append(canonical)
 # Ambiguous multi-protein groups are not counted as a reconstructed unique source.
 return normalized[0] if normalized and len(set(normalized))==1 else ''

def before_counts():
 old=old_inputs();non=old[~old.is_immunoglobulin.map(truth)]
 entries,aliases=canonical_registry()
 resolved=non.apply(lambda r:bool(legacy_source_resolution(r,entries,aliases)),axis=1)
 # Bound is explicit: records absent from the archived candidate JSON cannot be
 # declared unresolved or resolved; old receipt may be insufficient to reconstruct.
 return {'non_ig_total':len(non),'source_canonical_receipts_reconstructed':int(resolved.sum()),'source_resolution_reconstructed_percent':100*resolved.mean(),'metric_scope':'Archived primary/secondary accession evidence only; strict source taxon match and unambiguous canonical group; conservative lower bound, not legacy orthology coverage','legacy_orthology_count':int((non.mapping_status=='COMPARA_VERIFIED_ORTHOLOG').sum()),'legacy_bridge_unresolved_count':int(non.mapping_status.eq('UNRESOLVED_ID_BRIDGE').sum()),'legacy_bridge_unresolved_percent':100*non.mapping_status.eq('UNRESOLVED_ID_BRIDGE').mean()}

def md(d):
 return '| '+' | '.join(d.columns)+' |\n| '+' | '.join(['---']*len(d.columns))+' |\n'+'\n'.join('| '+' | '.join(str(v).replace('|','/').replace('\n',' ') for v in row)+' |' for row in d.itertuples(index=False,name=None))

def evaluate():
 m=read(PATHS['map']);a=read(PATHS['anchors']);diag=read(PATHS['diagnostics']);c=read(PATHS['coverage'])
 inputs=m[m.cohort_id!=''].drop_duplicates(KEY);non=baseline_nonig_inputs(inputs)
 current_non=inputs[~inputs.is_immunoglobulin.map(truth)]
 resolved=source_resolved(non);bridge=bridge_unresolved(non)
 true_ortholog=non.evidence_tier.isin(['TIER1_ENSEMBL_COMPARA','TIER2_NCBI_OR_HCOP_ORTHOLOG'])
 counts={'non_ig_total':len(non),'source_resolved_count':int(resolved.sum()),'source_resolution_percent':100*resolved.mean() if len(non) else 0,'engineering_bridge_unresolved':int(bridge.sum()),'engineering_bridge_percent':100*bridge.mean() if len(non) else 100,'anchor_unresolved':int(bridge_unresolved(a).sum()),'true_tier1_plus_tier2_count':int(true_ortholog.sum()),'true_tier1_plus_tier2_percent':100*true_ortholog.mean() if len(non) else 0,'current_engineering_bridge_percent':100*bridge_unresolved(current_non).mean() if len(current_non) else 100,'current_non_ig_total':len(current_non),'current_non_ig_resolution_percent':100*source_resolved(current_non).mean() if len(current_non) else 0,'new_ig_from_original_non_ig':int(non.is_immunoglobulin.map(truth).sum())}
 thresholds={'pooled_resolution_90':counts['current_non_ig_resolution_percent']>=90,'per_cohort_resolution_85':bool(((pd.to_numeric(c.current_non_ig_total)<10)|(pd.to_numeric(c.adjusted_source_resolution_percent)>=85)).all()),'anchor23_no_bridge':set(a.anchor)==ANCHORS and counts['anchor_unresolved']==0,'engineering_bridge_max5':counts['current_engineering_bridge_percent']<=5,'resolved_tier_classified':bool(current_non.loc[source_resolved(current_non),'biological_tier'].isin(TIERS).all())}
 old=old_inputs();expected=old[(~old.is_immunoglobulin.map(truth))&(old.mapping_status!='COMPARA_VERIFIED_ORTHOLOG')]
 thresholds['original_inputs_preserved']=len(non)==593 and not inputs.duplicated(KEY).any() and set(inputs[KEY].itertuples(index=False,name=None))==set(old[KEY].itertuples(index=False,name=None))
 thresholds['diagnostics144_partition']=len(diag)==144 and not diag.duplicated(KEY).any() and set(diag[KEY].itertuples(index=False,name=None))==set(expected[KEY].itertuples(index=False,name=None)) and diag.diagnostic_bucket.isin(DIAGNOSTIC_BUCKETS).all()
 thresholds={name:bool(value) for name,value in thresholds.items()}
 return m,a,diag,c,counts,thresholds

def task063_summary():
 base=OUT/'gate0_6'
 y=json.loads((base/'yogo_evidence.json').read_text())
 h=json.loads((base/'human_csa_evidence.json').read_text())
 limits=json.loads((base/'task0_6_3_limitations.json').read_text())
 named=[{'protein':p['protein_name_raw'],'direction':p['direction'],'protein_p_value':p.get('p_value'),'log2fc':p.get('log2fc')} for p in y['proteins']]
 return {'Yogo2026':{'sample_metadata':y['sample_metadata'],'protein_direction_review':named,'total_tear_measurements':y['total_tear_measurements'],'low_mass_signals':y['low_mass_signals'],'new_qualifying_rows':y['new_qualifying_rows'],'supplement_assessment':y['supplement_assessment'],'source':y['source']},'Human_CsA':{'doi':h['doi'],'title':h['title'],'inclusion_status':h['inclusion_status'],'exclusion_reason':h['exclusion_reason'],'closed_access_evidence':h['evidence'],'not_curated_reason':h['not_curated_reason'],'limitations':h['limitations']},'Task0_6_3_limits':limits}

def main():
 m,a,diag,c,counts,checks=evaluate();before=before_counts()
 decision='Go' if all(checks.values()) else 'No-Go'
 text=['# Gate 0.6 工程解析与生物学分层验收','日期：2026-12-16（Asia/Shanghai）。未进入Gate1，未进行统计整合或绘图。',f'**Gate 0.6：{decision}**。任一硬门槛失败保持No-Go；四类生物学分层不等于临床可迁移性。',
 '## 工程门槛',json.dumps({'observed':counts,'checks':checks},ensure_ascii=False,indent=2),
 '## Before / After 的计量基础',json.dumps(before,ensure_ascii=False,indent=2),'旧449是跨物种正交同源成功数，绝不是源条目工程解析成功数。Before从历史UniProt主/次登录号证据重构，信息不足时仅报告可证明的下界，不补写成449/593。After仅以canonical_resolution_status与官方source_canonical_uniprot/source_canonical_gene_id及源taxon证据判断，不以存在人类同源条目替代源ID解析。',
 '## 每队列工程解析',md(c),'Before/After对照固定旧593个非Ig源键，即使后续证实部分属于Ig也保留在593对照分母中。科学准入使用证据核验后的当前非Ig口径：总体解析率≥90%、当前非Ig≥10的单队列解析率≥85%、当前非Ig工程断链率≤5%。合法新增Ig可从当前非Ig分母排除，但必须有独立证据；原593与当前分母同时展示，未表征条目不得随意剔除。四tier完整性只检验当前实际非Ig且已规范解析的输入；新增Ig保留IG_MULTILOCUS分类，不强塞入四tier。',
 '## 原144条未成功正交输入的互斥诊断',md(diag.groupby('diagnostic_bucket').size().reset_index(name='count')),'144的键为cohort_id+protein_id_raw+gene_symbol_raw+protein_name_raw+source_species，跨队列的同一蛋白分别计数。API失败保留技术失败，不能被写成生物学阴性。D类需要独立污染证据，keratin名称本身不构成污染证据。',
 '## Yogo与人类CsA定向证据复核',json.dumps(task063_summary(),ensure_ascii=False,indent=2),'Yogo只有3条原有具名UP方向；LYZ与Can f 1本队列方向未知，不把未定名低分子峰赋予基因。总量浓度、估算通量与蛋白特异性效应分别保留。人类CsA研究确实存在；付费与未获得开放蛋白表仅限制本轮纳入，不宣称不存在干预研究。','## 23锚点标签',md(a[[x for x in ['anchor','mapping_status','evidence_tier','biological_tier','human_canonical_uniprot','dog_canonical_uniprot','human_ensembl_ids','dog_ensembl_ids','orthology_evidence'] if x in a]]),
 '## 完整性与历史冻结','外置盘逐文件只读不可可靠强制；本次唯一完整性冻结依据为manifests/gate0_6_sha256.json，覆盖当前data/raw与data/processed全部科学资产，忽略AppleDouble。历史gate0_5_sha256.json保持原状，逐项校验原路径原字节；不以快照替代文件变更，不回写历史清单。',
 '## 验收与停止','验收命令：python -m pytest -v -W error。结果以父进程最终日志为准；本报告不把尚未运行的测试写成通过。保持暂停，等待用户确认，不启动Gate1。']
 manifest=ROOT/'manifests/gate0_6_sha256.json'
 if manifest.exists():text.append('当前冻结文件数：'+str(len(json.loads(manifest.read_text()))))
 (ROOT/'reports/gate0_6_readiness_report.md').write_text('\n\n'.join(text))
 (ROOT/'manifests/gate0_6_decision.json').write_text(json.dumps({'decision':decision,'counts':counts,'checks':checks,'before':before},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
