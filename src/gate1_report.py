from pathlib import Path
import pandas as pd,json
ROOT=Path(__file__).resolve().parents[1];O=ROOT/'data/processed/gate1'
def read(n):return pd.read_csv(O/n,sep='\t',dtype=str).fillna('')
def md(d):
 return '| '+' | '.join(d.columns)+' |\n| '+' | '.join(['---']*len(d.columns))+' |\n'+'\n'.join('| '+' | '.join(str(v).replace('|','/').replace('\n',' ') for v in row)+' |' for row in d.itertuples(index=False,name=None))
def main():
 h=read('human_subtype_consensus.tsv');l=read('human_loso_stability.tsv');p=read('concordance_permutation_tests.tsv');delta=read('ADDE_EDE_paired_null_difference.tsv');flux=json.loads((O/'flux_and_leakage_decoupling.json').read_text())
 core=h[(h.directional_core.str.lower()=='true')&h.scope_analysis.eq('all_scopes')]
 text=['# Gate 1 分层整合审计','Gate0.6按用户明确授权Conditional Go进入Gate1；原历史产物与清单均保留。5项UNRESOLVED_ID_BRIDGE豁免仍排除严格配对。','## 结论与边界','Gate1工程可验收；对进入完整Gate2（RWR、CS-BTI与表位分析）的建议为No-Go。犬具名蛋白与人亚型可评估重叠极小，方向证据不足，背景敏感的重叠富集不能代替方向可迁移性或预测模型验证。未启动Gate2。','## 设计与背景',md(pd.read_csv(O/'cohort_design_matrix.csv',dtype=str).fillna('')),'背景仅为所选公开表实测报告并集，不是全泪液检测组。单向和靶向列表的缺失均为未评估/未报告；不当成无差异。Perumal/Soria以父研究合并，共享对照不重复计票。跨平台不合并原始效应量。','## 人类核心集合',md(core),'## LOSO完整结果',md(l),'LOSO中仅两篇研究支持的核心剔除一篇后无法继续满足≥2复现阈值，是设计限制，不能单独解释为生物学反转。双向发现限定敏感性见human_subtype_consensus.tsv。','## 跨物种检验',md(p),'## ADDE−EDE直接差值检验',md(delta),'零重叠的方向率和方向检验为NA；NA不是阴性检验。名义显著的重叠只表明选定背景下的集合富集，不表明同向或临床可迁移。所有预设与敏感性检验共同BH，精确检验保留。','## 逐蛋白与采样', '逐蛋白完整证据见cross_species_gene_matrix.tsv，方法比较见sampling_confounding_audit.tsv；未列入方法比较的蛋白不被判为无采样效应。Ritchoo的胶图不提供个体级强度，不能开展未报告的定量去混杂。','## 区室与浓度–通量',json.dumps(flux,ensure_ascii=False,indent=2),'区室标签是可追溯的UniProt注释规则推断，并非犬泪液组织来源或渗漏的实验验证。单向表无方向对照时Fisher不可检验。STT为线性润湿长度代理而非体积流率；均值乘积不是个体分泌通量平均值。未报告单蛋白fold-change时，只推演临界倍数，不估算其实际绝对通量。','## 源身份修复与透明性','Gate1保留原始ID及旧命中物种。LTF、GCC2通过官方名称、条目与正交证据进行基因级救援；原登录号与论文名称冲突仍留档，未宣称重鉴定肽段。L1 IL33/PHB2冲突未救援、严格排除；多基因共享蛋白不选首个基因。全部617输入的身份审计见source_identifier_name_audit.tsv。','## 验收与暂停','最终命令python -m pytest -v -W error；实际结果见manifests/pytest_gate1.log。Gate1完整性依据manifests/gate1_sha256.json。等待用户Gate2指令。']
 log=ROOT/'manifests/pytest_gate1.log'
 if log.exists():text.append(log.read_text().splitlines()[-1])
 (ROOT/'reports/gate1_integration_audit.md').write_text('\n\n'.join(text))
if __name__=='__main__':main()
