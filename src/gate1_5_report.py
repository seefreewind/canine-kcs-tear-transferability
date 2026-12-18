from pathlib import Path
import json,pandas as pd
R=Path(__file__).resolve().parents[1];O=R/'data/processed/gate1_5'
def table(d):
 return '| '+' | '.join(d.columns)+' |\n| '+' | '.join(['---']*len(d.columns))+' |\n'+'\n'.join('| '+' | '.join(str(v).replace('|','/').replace('\n',' ') for v in row)+' |' for row in d.itertuples(index=False,name=None))
def main():
 text=['# Gate 1.5 战略转向与数据补全审计','研究定位：跨物种可迁移性审计、浓度–通量约束与兽医转化瓶颈。CS-BTI和RWR计划已取消。未执行Gate2表位分析或终稿绘图。','## 证据规则','显著UP/DOWN只来自原作者明确判定或原文明确阈值的可复现逐比较重算。已定量但无该比较检验不能变成NS；另保留observation_status。父研究内冲突不强选多数，亚组和时点不重复计独立研究。IOVS源DE总数与逐比较原表重算不符，保留flag并整体父研究剔除敏感性；不编造作者名单。Perumal补全为既有父研究发现表，组池和技术重复限制保留。糖尿病伴DED属于混合/混杂背景，不据此推DED特异效应。','## 新队列与既有父研究补全']
 registry=pd.read_csv(O/'new_cohort_registry.tsv',sep='\t',dtype=str).fillna('');text.append(table(registry))
 for filename in ['candidate_coverage_receipt.json','coverage_receipt.json','rescue_receipt.json','extraction_and_mapping_receipt.json']:
  p=O/filename
  if p.exists():text.extend(['## 候选覆盖证据',p.read_text()])
 for filename in ['human_subtype_consensus.tsv','human_loso_stability.tsv','human_source_discrepancy_exclusion_loso.tsv','canine_kcs_and_anchors_4state_matrix.tsv','concordance_permutation_tests.tsv','core_canine_gap_summary.tsv','human_source_discrepancy_exclusion_sensitivity.tsv']:
  p=O/filename
  if p.exists():
   d=pd.read_csv(p,sep='\t',dtype=str).fillna('')
   if filename=='human_subtype_consensus.tsv':
    if 'directional_core' in d:d=d[d.directional_core.str.lower().eq('true')]
    elif 'n_studies_total_reported' in d:d=d[pd.to_numeric(d.n_studies_total_reported,errors='coerce')>=2]
   text.extend(['## '+filename,table(d)])
 for p in [O/'flux_and_leakage_decoupling.json']:
  if p.exists():text.extend(['## 区室复核',p.read_text()])
 con=pd.read_csv(O/'human_subtype_consensus.tsv',sep='\t')
 matrix=pd.read_csv(O/'canine_kcs_and_anchors_4state_matrix.tsv',sep='\t')
 pure=con[con.scope_analysis.eq('bidirectional_only')]
 core={sub:int((pure.subtype_group.eq(sub)&pure.directional_core.astype(str).str.lower().eq('true')).sum())for sub in ['A','B','C','ALL']}
 robust={sub:int((pure.subtype_group.eq(sub)&pure.high_robustness_core.astype(str).str.lower().eq('true')).sum())for sub in ['A','B','C','ALL']}
 m=matrix[matrix.scope_analysis.eq('bidirectional_only')&matrix.source_sensitivity.eq('primary_include_flagged_source')&matrix.panel_kind.eq('CANINE_KCS')]
 # Registry panel names are checked against the exact seven canine genes.
 if m.empty:m=matrix[matrix.scope_analysis.eq('bidirectional_only')&matrix.source_sensitivity.eq('primary_include_flagged_source')&matrix.panel_kind.str.contains('KCS')]
 observed=set(m.loc[pd.to_numeric(m.actual_human_measured_or_sig_parent_count)>0,'ortholog_key'])&{'LYZ','LTF','HSPB1','S100A12','ALB','KRT1','KRT5'}
 verdict='Go'if core['A']>0 and core['B']>0 and len(observed)>=4 else 'Final Stop'
 sensitivity=pd.read_csv(O/'human_source_discrepancy_exclusion_sensitivity.tsv',sep='\t')
 sp=sensitivity[sensitivity.scope_analysis.eq('bidirectional_only')]
 sensitive_core={sub:int((sp.subtype_group.eq(sub)&sp.directional_core.astype(str).str.lower().eq('true')).sum())for sub in ['A','B','C','ALL']}
 decision={'source_discrepancy_exclusion_core_counts':sensitive_core,'robust_to_disputed_parent_exclusion':sensitive_core['A']>0 and sensitive_core['B']>0,'new_parent_quota_A3_B2_is_target_not_formal_core_gate':True,'verdict':verdict,'pure_bidirectional_core_at_least_2_parents':core,'pure_bidirectional_core_at_least_3_parents':robust,'canine_7_with_SIG_or_NS_human_evidence':sorted(observed),'canine_7_observed_count':len(observed),'criterion':'A and B each nonempty >=2-independent-parent same-direction core; >=4/7 canine genes with human SIG/NS evidence','execution_boundary':'Recommendation only; await user confirmation; no Gate 2 executed'}
 (O/'route_decision.json').write_text(json.dumps(decision,ensure_ascii=False,indent=2)+'\n')
 text.extend(['## 定量路线裁定',json.dumps(decision,ensure_ascii=False,indent=2)])
 text.extend(['## 完整性与停止','全部历史清单及原文件保留原字节。验收日志reports/gate1_5_pytest.log；新冻结清单manifests/gate1_5_sha256.json。所有置换seed20261216、B10000；零重叠的重叠检验保留P=1，方向检验无分母为NA。当前UniProt primary symbol NUCLEOLIN与Ensembl NCL为同一P19338/NCBIGene4691，保留当前UniProt主名及原始NCL别名；不视为不同生物实体。实测并集背景包含有明确QUANTIFIED_NO_CONTRAST_TEST证据的严格直系同源基因；这只证明检测背景，不赋予NS或方向。NS不是missing；经验文献证据缺口不是犬未表达，未查询的同源关系不是结构缺失。','## 路线裁定','判据：ADDE与EDE纯双向发现各有≥2父研究同向复现核心，且7犬KCS蛋白中≥4个在人深度双向队列有真实SIG或NS观测。≥3父研究核心、LOSO及整争议父研究排除结果同时披露；表位/转化风险需后续独立审计，不从基因级正交推蛋白试剂有效性。等待用户确认，不启动Gate2。'])
 (R/'reports/gate1_5_pivot_audit.md').write_text('\n\n'.join(text))
if __name__=='__main__':main()
