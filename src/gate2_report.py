from pathlib import Path
import json
import pandas as pd
R=Path(__file__).resolve().parents[1];O=R/'data/processed/gate2'
def table(d):
 cols=[c for c in d if c not in ['sequence','human_sequence','dog_sequence'] and not c.endswith('_json')]
 d=d[cols].fillna('')
 return '| '+' | '.join(cols)+' |\n| '+' | '.join(['---']*len(cols))+' |\n'+'\n'.join('| '+' | '.join(str(x).replace('|','/').replace('\n',' ')[:300]for x in row)+' |'for row in d.itertuples(index=False,name=None))
def main():
 text=['# Gate 2 跨物种转化瓶颈与候选表位审计',
 'CS-BTI加权综合评分与STRING/RWR永久取消。本阶段仅完成序列、公开理化标度代理区与实证风险分流；未制作投稿图或起草PVJ正文。',
 '## 解释边界',
 '所有线性区均为确定性计算候选区，未获得商业抗体专有结合表位；序列低屏障不等于试剂盒交叉反应有效，高屏障也不是某品牌必然失效的实验证据。成熟链指去除精确注释N端信号肽后的分泌前体，不包括全部后续蛋白水解。缺Signal注释不等于证实无信号肽。未知值保留NA。pI和分子量是未计糖链等修饰的理论值；候选线性区不能代表三维构象、蛋白复合物或试剂基质效应。',
 '人类核心与分流同时保留Primary_All_Bidirectional和Sensitivity_No_IOVS。跨父研究同向与反向并存时保留冲突，不能以例示蛋白名单替代证据。犬文献未报告不是犬不表达。双库注释空缺不是演化缺失证明。',
 '正式基因1:many配对全部保留；同基因异构体按预设可复核规则选主序列，备选单列。15mer、KT及Parker/Emini计算定义和原始标度见代码及协议；它们不是经过兽医交叉反应实验验证的分类器。',
 '## 数据与结果']
 for n in ['target_candidate_selection.tsv','candidate_sequence_audit.tsv','translational_triage_master.tsv','comparison_vs_2025_paradigm.tsv','veterinary_clinical_assay_guide.tsv']:
  p=O/n
  if p.exists():text+=['### '+n,table(pd.read_csv(p,sep='\t',dtype=str).fillna(''))]
 p=O/'sequence_epitope_conservation_summary.tsv'
 if p.exists():
  d=pd.read_csv(p,sep='\t',dtype=str).fillna('')
  d=d[d.primary_sequence_comparison.str.lower().eq('true')]
  cols=['pair_id','human_accession','dog_accession','full_length_identity_pct','mature_chain_identity_pct','surface_region_identity_pct','surface_vs_global_delta','interpro_domain_jaccard','delta_pI','mw_ratio','mature_chain_status']
  text+=['## 所选主序列指标（缺序列pair另见序列审计表）',table(d[[c for c in cols if c in d]])]
 for n in ['sequence_retrieval_receipt.json','sequence_audit_protocol.json','triage_protocol.json','benchmark_summary.json','clinical_translation_summary.json','triage_rule_receipt.json','canonical_selection_and_alias_correction.json','route_decision.json']:
  p=O/n
  if p.exists():text+=['### '+n,'```json\n'+p.read_text()+'\n```']
 text+=['## 历史冻结与验收','历史Gate0.5/0.6/1/1.5清单及登记文件逐项验收。为保留历史测试原字节，仅通过tests/conftest.py将两个旧目录集合扫描限定于原阶段命名空间；全部旧清单和已登记文件hash断言保持生效，Gate2另做穷尽清单校验。测试日志reports/gate2_pytest.log；新清单manifests/gate2_sha256.json。最终判定与验收结果在冻结时补录。']
 (R/'reports/gate2_translational_audit.md').write_text('\n\n'.join(text)+'\n')
if __name__=='__main__':main()
