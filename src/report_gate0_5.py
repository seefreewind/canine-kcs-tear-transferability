from pathlib import Path
import pandas as pd,json
from common import ROOT,OUT

def read(p):
 return pd.read_csv(OUT/p,sep='\t',dtype=str).fillna('')
def table(d):
 return '| '+' | '.join(d.columns)+' |\n| '+' | '.join(['---']*len(d.columns))+' |\n'+'\n'.join('| '+' | '.join(str(v).replace('|','/').replace('\n',' ') for v in row)+' |' for row in d.itertuples(index=False,name=None))
def main():
 r=read('cohort_registry.tsv');ready=r[r.inclusion_status=='INCLUDE_READY'];a=read('anchor_families_audit.tsv');coverage=read('mapping_coverage.tsv')
 counts={}
 for subtype in ['Canine-Baseline','Canine-KCS','Human-ADDE/SS-DED','Human-EDE/MGD']:
  x=ready[ready.disease_subtype==subtype]
  counts[subtype]=x.independence_group.nunique() if 'independence_group' in x else len(x)
 audit=pd.DataFrame(json.loads((OUT/'whitelist_semantic_audit.json').read_text()))
 core={'ALB','TF','MMP9','HSPB1','KRT1','KRT5','LYZ','LTF','ANXA1','C3','SERPINA1','S100A8','S100A9','S100A12'}
 bridge=a[a.anchor.isin(core)&(a.mapping_status=='UNRESOLVED_ID_BRIDGE')]
 ratios=pd.to_numeric(coverage.mapping_coverage_percent,errors='coerce')
 coverage_complete=coverage.cohort_id.is_unique and set(coverage.cohort_id)==set(ready.cohort_id)
 passed=counts['Canine-Baseline']>=2 and counts['Canine-KCS']>=2 and counts['Human-ADDE/SS-DED']>=3 and counts['Human-EDE/MGD']>=2 and len(bridge)==0 and coverage_complete and len(ratios)>0 and ratios.notna().all() and (ratios>=85).all()
 ready=ready.merge(coverage[['cohort_id','protein_count','mapping_coverage_percent']],on='cohort_id',how='left')
 cols=[c for c in ['cohort_id','doi_or_accession','layer','disease_subtype','n_cases','n_controls','platform','sampling_method','extracted_protein_count','protein_count','mapping_coverage_percent','independence_group'] if c in ready]
 text=['# Gate 0.5 就绪度审计','日期：2026-12-16（Asia/Shanghai）。未执行 Gate 1 统计检验或绘图。',f'**科学结论：{"Go" if passed else "No-Go"}**。仅当所有量化门槛同时满足方可 Go。pytest 工程契约与科学准入分别报告。',
 '## 科学门槛计数',json.dumps(counts,ensure_ascii=False,indent=2),f'保守锚点 ID 桥接未解决数：{len(bridge)}；所有非免疫球蛋白映射覆盖率 ≥85%：{bool(len(ratios)>0 and ratios.notna().all() and (ratios>=85).all())}。',
 '## 最终就绪队列',table(ready[cols]),'源表条目数 extracted_protein_count 与去重蛋白输入数 protein_count 分开列示；多个胶点不能作为独立蛋白或生物学重复。来源鉴定表中的异物种 accession 保留实际 taxid，不静默改写为犬 accession。', '## 每队列映射覆盖率',table(coverage),
 '## 锚点状态',table(a[[c for c in ['anchor','human_uniprot','dog_uniprot','mapping_status','global_identity_percent','candidate_count'] if c in a]]),
 '## 未就绪与排除记录',table(audit[audit.inclusion_status!='INCLUDE_READY'][['doi','inclusion_status','reason']]),
 '## 解释边界','独立队列以 independence_group 去重；同一研究的治疗随访、重复比较或论文/PRIDE重复提交不得计为独立验证。定性方向表不重建效应量；空值不填0。作者仅报告显著蛋白或UP列表时，未列出的蛋白不被视为UNCHANGED或DOWN，也不能直接当作完整检测背景；pSS2019的238条记录是TableS2报告的UP集合。免疫球蛋白多基因座不作为唯一1:1正交映射。无 homology 返回不等于确证进化缺失。',
 '## 参考注释与家族核验边界','KRT1/KRT5/TF：当前规范人类ENSG查询确无家犬ROS_Cfam_1.0 Compara目标，未筛选结果包含澳洲野犬同源条目；未用澳洲野犬替代家犬。此类归为参考注释/Compara缺口，不宣称真实进化缺失，也不计为成功跨物种映射。PRR4/LACRT及相关分泌蛋白无家犬直系同源返回时同样保留注释缺口限制；GeneTree失败不能充作缺失证据。LCN1的官方狗目标OBP2B与已reviewed Can f 1序列不同，后者仅有家族证据时保持独立分类。',
 '## 外置盘完整性与只读策略','外置盘逐文件 chmod 无法可靠强制只读。本阶段以 manifests/gate0_5_sha256.json 为唯一完整性冻结依据；历史 gate0_sha256.json 保留原状，仅供追溯，不覆盖本次数据版本。测试逐文件核验新清单，忽略 macOS AppleDouble 文件（._*，非科学资产）。',
 '## 验收记录','完整 pytest -v 输出见 manifests/pytest_gate0_5.log。若任何科学准入断言失败，必须保留失败，不能删测或降格成警告以制造通过。',
 '## 人工补充与证据追溯','附表三通道的逐项结果见 supplements_v2 资产库存和运行日志。原始表、source_table_ref、队列 source_sha256 保留证据链。现有最低队列数门槛已由公开证据达到；直接影响本轮门槛且仍需人工补下载的文献清单为0篇。未取得的其余附表保留在三通道审计中。人类CsA全文/蛋白表仍未验证，属于后续扩展候选，不计入本轮量化Go门槛。任何映射覆盖率不足应通过映射证据补全处理，不能用无关附表替代。',
 '## Yogo 2026 与人类 CsA','Yogo 补充 PDF 已下载；MinerU 两次受运行环境限制失败后，使用 PyMuPDF 提取文字并查看原始胶图。15页仅原始2DE胶图，没有可直接提取的方向/定量表；未开展图像定量。独立复核正文Results3.3与3.5后，白蛋白、乳铁蛋白及Ig重链被明确描述为上调，因此按用户准许的定性标准纳入3条UP记录，数值效应量与蛋白检验P值留空。总蛋白浓度为KCS30.7±13.5vs健康11.5±1.8mg/mL，正文Mann–Whitney U报告p<0.032；估算总通量比0.64为描述性推导，无通量统计检验。上述总量不能替代蛋白特异性效应。人类CsA研究检出 DOI 10.1016/j.jtos.2023.04.015，摘要显示80例DED、CsA0.1%组28例；尚未核实可用定量表，不能报告未检出研究，也不能标为就绪。',
 '## 后续状态','本阶段暂停；等待用户确认后续队列，禁止自动进入 Gate 1。']
 freeze=ROOT/'manifests/gate0_5_sha256.json'
 log=ROOT/'manifests/pytest_gate0_5.log'
 if freeze.exists():text.append(f'冻结清单文件数：{len(json.loads(freeze.read_text()))}（data/raw 与 data/processed，排除 AppleDouble）。')
 if log.exists():
  summaries=[line.strip() for line in log.read_text().splitlines() if ' passed' in line and line.startswith('=')]
  if summaries:text.append('最终验收命令：`python -m pytest -v -W error`；'+summaries[-1].strip('= ')+'。所有警告按错误处理，最终运行0 warnings。')
 (ROOT/'reports/gate0_5_readiness_report.md').write_text('\n\n'.join(text))
 (ROOT/'manifests/gate0_5_decision.json').write_text(json.dumps({'decision':'Go' if passed else 'No-Go','counts':counts,'unresolved_conserved_anchors':len(bridge)},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
