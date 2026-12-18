import json,sys,platform
import pandas as pd
from common import *
def main():
 d=pd.read_csv(OUT/'prisma_audit_ledger.csv').fillna('unknown');a=pd.read_csv(OUT/'asset_inventory.csv');o=pd.read_csv(OUT/'anchor_families_audit.tsv',sep='\t')
 errors=(ROOT/'manifests/errors.jsonl').read_text().splitlines() if (ROOT/'manifests/errors.jsonl').exists() else []
 def table(frame):
  return '| '+' | '.join(frame.columns)+' |\n| '+' | '.join(['---']*len(frame.columns))+' |\n'+'\n'.join('| '+' | '.join(str(x).replace('|','/').replace('\n',' ') for x in row)+' |' for row in frame.itertuples(index=False,name=None))
 lines=['# Gate 0 可行性审计','日期：2026-12-13（Asia/Shanghai）。未执行 Gate 1。','',
 '**建议：No-Go，当前不得进入 Gate 1。** 工程契约通过与科学可行性分别判定。未完成队列/比较方向核验的候选表不会被自动升级为 INCLUDE_READY。',
 '## 检索与筛选',f'去重后的数据库/文献记录 {len(d)} 条；不同数据库项目与论文仍独立保留，不能视为独立队列数。失败请求 {len(errors)} 次（包括可重试或端点不可用；见 errors.jsonl）。',table(d.groupby(['source','inclusion_status']).size().reset_index(name='records')),
 '原始检索响应、完整分页查询与查询时间见 api_snapshots、search_log.json、requests.jsonl。Europe PMC 查询含全文命中；标题摘要初筛不能取代全文人工复核。PRIDE 使用 tear/lacrimal/keratoconjunctivitis/dry eye 的并集检索后筛物种；没有将不受支持的布尔语法直接传作关键词。',
 '## 四层库存',table(d.groupby(['layer','inclusion_status']).size().reset_index(name='records')),
 '## 可用表与待核实队列',f'结构可解析候选资产 {len(a)} 份；不等同于已验证疾病比较表。样本量 unknown 表示尚无可靠结构化证据，不能由文件数推断。',table(d[(d.has_processed_table==True)| (d.inclusion_status=='INCLUDE_READY')][['verified_accession_or_doi','layer','sample_size','platform','sampling_method','disease_subtype','normalization_basis','has_processed_table','inclusion_status']]),
 '## 强制种子核验',table(d[d.verified_accession_or_doi.isin(['10.1016/j.jtos.2025.05.004','10.3390/ani16020160','10.14202/vetworld.2021.1711-1717','10.1111/vop.70223','PXD003124','PXD020217','PXD076652'])][['verified_accession_or_doi','title','species','inclusion_status','exclusion_reason']]),
 '## 冻结映射与风险',table(o.groupby(['anchor','verification_status']).size().reset_index(name='rows')),
 '映射范围为指定锚点家族；尚非所有候选蛋白的完整字典。UniProt reviewed 优先；仅 TrEMBL 命中的所有候选保留，不能将候选 accession 当成唯一规范条目。仅 Ensembl source/target gene ID 与 UniProt 交叉引用一致时赋予 ortholog 类型。同名或高相似度不被当作正交证据。全局一致性为 BLOSUM62、gap open -10、extend -0.5 的全局比对；分母含缺口列，不代表表位保守性。Can f 1 与 LCN1、OPRPN/PROL1、免疫球蛋白家族存在未解决映射时保留 unmapped；没有凭功能相似性标注 paralog_functional_substitute。',
 '犬 KCS 独立队列数、人类 ADDE/EDE 平衡、浓度与分泌通量、CsA 前后匹配信息尚需逐篇核验。自动从摘要提取的物种/平台/采样字段是筛查线索；涉及多种方法的文章不能直接当作单一队列。零 ready 时不得报告已具备跨物种疾病比较基础。',
 '## 重跑与验收',f'Python {platform.python_version()}；环境 /Users/zy/.venvs/tear_proteomics。依赖见 requirements_lock.txt。',
 '执行顺序：audit_repositories.py → verify_pubmed_seeds.py → fetch_open_assets.py → build_ortholog_map.py → report_gate0.py → generate_manifest.py → pytest -v。原始响应按 URL/参数哈希缓存；保留缓存可离线复验。原始归档完成后文件只读。',
 '检验实际输出见 manifests/pytest.log；SHA256 覆盖 data/raw 与 data/processed 全部文件。数据契约测试允许显式 unresolved 项，不证明缺失信息已经补齐。',
 '## Gate 0 未闭合项',
 '- 所有纳入候选仍需逐表完成蛋白标识、疾病比较、方向和样本量核验。',
 '- 未解决的锚点家族与仅 TrEMBL 多候选关系阻止将当前表称为完整规范同源字典。',
 '- 需人工处理的实测链接及补充表标签列于 manual_download_needed.md；没有抓到编号时保留 unknown。',
 '- 保持 No-Go，等待用户确认最终纳入队列及补充证据后再评估；不得提前执行 Gate 1。']
 (ROOT/'reports/gate0_feasibility_summary.md').write_text('\n\n'.join(lines))
if __name__=='__main__':main()
