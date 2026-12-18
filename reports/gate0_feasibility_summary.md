# Gate 0 可行性审计

日期：2026-12-13（Asia/Shanghai）。未执行 Gate 1。



**建议：No-Go，当前不得进入 Gate 1。** 工程契约通过与科学可行性分别判定。未完成队列/比较方向核验的候选表不会被自动升级为 INCLUDE_READY。

## 检索与筛选

去重后的数据库/文献记录 2342 条；不同数据库项目与论文仍独立保留，不能视为独立队列数。失败请求 102 次（包括可重试或端点不可用；见 errors.jsonl）。

| source | inclusion_status | records |
| --- | --- | --- |
| EuropePMC | EXCLUDE | 2019 |
| EuropePMC | INCLUDE_NEEDS_MANUAL_SUPP | 197 |
| EuropePMC | INCLUDE_READY | 3 |
| GEO | INCLUDE_NEEDS_MANUAL_SUPP | 23 |
| PRIDE | EXCLUDE | 80 |
| PRIDE | INCLUDE_NEEDS_MANUAL_SUPP | 20 |

原始检索响应、完整分页查询与查询时间见 api_snapshots、search_log.json、requests.jsonl。Europe PMC 查询含全文命中；标题摘要初筛不能取代全文人工复核。PRIDE 使用 tear/lacrimal/keratoconjunctivitis/dry eye 的并集检索后筛物种；没有将不受支持的布尔语法直接传作关键词。

## 四层库存

| layer | inclusion_status | records |
| --- | --- | --- |
| L1_Baseline | EXCLUDE | 109 |
| L1_Baseline | INCLUDE_NEEDS_MANUAL_SUPP | 36 |
| L1_Baseline | INCLUDE_READY | 1 |
| L2_Canine_Disease | EXCLUDE | 7 |
| L2_Canine_Disease | INCLUDE_NEEDS_MANUAL_SUPP | 1 |
| L2_Canine_Disease | INCLUDE_READY | 1 |
| L3_Human_DED | EXCLUDE | 1983 |
| L3_Human_DED | INCLUDE_NEEDS_MANUAL_SUPP | 180 |
| L3_Human_DED | INCLUDE_READY | 1 |
| L4_GEO_Aux | INCLUDE_NEEDS_MANUAL_SUPP | 23 |

## 可用表与待核实队列

结构可解析候选资产 159 份；不等同于已验证疾病比较表。样本量 unknown 表示尚无可靠结构化证据，不能由文件数推断。

| verified_accession_or_doi | layer | sample_size | platform | sampling_method | disease_subtype | normalization_basis | has_processed_table | inclusion_status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 10.3390/ani16020160 | L2_Canine_Disease | KCS=7; healthy=5 | 2DE-MALDI-TOF-MS | Schirmer strip | Canine-KCS | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3390/ani15070904 | L1_Baseline | unknown | 2DE-MALDI-TOF-MS | unknown | Healthy-Baseline | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3390/biology15191761 | L1_Baseline | unknown | unknown | unknown | Healthy-Baseline | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.14202/vetworld.2021.1711-1717 | L2_Canine_Disease | 28 unique dogs: healthy=15; KCS=13; CsA followup=10 of KCS | unknown | Schirmer strip | Canine-CsA | relative_abundance | True | INCLUDE_READY |
| 10.1186/s12917-022-03543-7 | L1_Baseline | 16 healthy dogs; pools of four | unknown | Schirmer strip / capillary / sponge | Healthy-Baseline | relative_abundance | True | INCLUDE_READY |
| 10.1089/jop.2019.0020 | L1_Baseline | unknown | unknown | unknown | Healthy-Baseline | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.2478/jvetres-2022-0053 | L1_Baseline | unknown | unknown | Schirmer strip | Healthy-Baseline | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3390/ani10122416 | L1_Baseline | unknown | 2DE-MALDI-TOF-MS | Schirmer strip | Healthy-Baseline | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1371/journal.pone.0144242 | L1_Baseline | unknown | 2DE-MALDI-TOF-MS | unknown | Healthy-Baseline | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1167/iovs.67.10.8 | L3_Human_DED | unknown | unknown | Schirmer strip | ADDE/SS-DED | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1186/s12886-026-04958-8 | L3_Human_DED | unknown | LC-MS/MS-DIA | Schirmer strip | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1093/database/baaf091 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3390/proteomes13030029 | L3_Human_DED | unknown | LC-MS/MS-DIA | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.22336/rjo.2023.42 | L3_Human_DED | unknown | 2DE-MALDI-TOF-MS | unknown | ADDE/SS-DED | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1038/s41531-026-01504-7 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3390/ijms26136449 | L3_Human_DED | unknown | unknown | sponge | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3390/ijms242015115 | L3_Human_DED | MGD=10; controls=11 | LC-MS/MS-LFQ | Schirmer strip | EDE/MGD | relative_abundance | True | INCLUDE_READY |
| 10.1016/j.xpro.2025.104262 | L3_Human_DED | unknown | LC-MS/MS-DIA | Schirmer strip | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1167/iovs.66.9.40 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3389/ebm.2025.10864 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1038/s41598-025-17105-y | L3_Human_DED | unknown | LC-MS/MS-DIA | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1167/iovs.66.14.11 | L3_Human_DED | unknown | LC-MS/MS-DIA | Schirmer strip | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1038/s41598-023-50342-7 | L3_Human_DED | unknown | unknown | unknown | EDE/MGD | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1016/j.jtos.2026.01.007 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1038/s41598-025-17835-z | L3_Human_DED | unknown | unknown | Schirmer strip | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1167/iovs.66.4.44 | L3_Human_DED | unknown | unknown | unknown | ADDE/SS-DED | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3389/fimmu.2024.1386344 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3390/metabo13111125 | L3_Human_DED | unknown | unknown | Schirmer strip | EDE/MGD | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3390/ijms241814091 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.4103/ijo.ijo_2774_22 | L3_Human_DED | unknown | unknown | Schirmer strip | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3390/ijms26052041 | L3_Human_DED | unknown | unknown | Schirmer strip | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3390/ijms232315239 | L3_Human_DED | unknown | LC-MS/MS-TMT | unknown | ADDE/SS-DED | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3390/ijms25074019 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3389/ebm.2025.10866 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3390/molecules28020648 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1007/s12031-025-02368-x | L3_Human_DED | unknown | LC-MS/MS-LFQ | Schirmer strip | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1167/iovs.65.3.2 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1186/s12014-024-09475-8 | L3_Human_DED | unknown | unknown | Schirmer strip | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3390/ijms22010422 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1167/iovs.64.13.13 | L3_Human_DED | unknown | LC-MS/MS-DIA | Schirmer strip | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3390/ijms23042307 | L3_Human_DED | unknown | unknown | Schirmer strip | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1177/13872877251326868 | L3_Human_DED | unknown | LC-MS/MS-LFQ | Schirmer strip | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3390/ijms25116257 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1136/bmjophth-2024-001956 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1038/s41598-023-42104-2 | L3_Human_DED | unknown | unknown | Schirmer strip | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3390/ijms23158647 | L3_Human_DED | unknown | unknown | Schirmer strip | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1167/iovs.63.4.10 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1167/iovs.64.11.14 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3389/fphar.2021.787193 | L3_Human_DED | unknown | unknown | unknown | ADDE/SS-DED | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1167/iovs.61.14.19 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3390/ijms23073714 | L3_Human_DED | unknown | unknown | unknown | ADDE/SS-DED | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1186/s12953-022-00195-1 | L3_Human_DED | unknown | unknown | Schirmer strip | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3390/metabo12010002 | L3_Human_DED | unknown | unknown | Schirmer strip | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3390/ijms25158387 | L3_Human_DED | unknown | unknown | Schirmer strip | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1371/journal.pone.0200702 | L3_Human_DED | unknown | unknown | Schirmer strip | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1186/s12014-020-09307-5 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1038/s41598-017-13817-y | L3_Human_DED | unknown | LC-MS/MS-LFQ | unknown | ADDE/SS-DED | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1016/j.jare.2020.11.001 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3389/fmed.2022.944504 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.7717/peerj.13701 | L3_Human_DED | unknown | LC-MS/MS-LFQ | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.3390/ijms232314653 | L3_Human_DED | unknown | LC-MS/MS-LFQ | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1186/s12014-019-9233-5 | L3_Human_DED | unknown | unknown | capillary | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1186/s12014-020-09303-9 | L3_Human_DED | unknown | unknown | capillary | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1167/tvst.9.13.8 | L3_Human_DED | unknown | LC-MS/MS-TMT | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1186/s12917-021-03088-1 | L3_Human_DED | unknown | unknown | Schirmer strip | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1016/j.heliyon.2023.e16109 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1038/s41598-017-17536-2 | L3_Human_DED | unknown | LC-MS/MS-LFQ | unknown | EDE/MGD | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1038/s41598-022-05229-4 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1167/tvst.10.11.18 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1167/tvst.9.9.3 | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1186/s12348-021-00249-z | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1038/s41598-018-35096-x | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1186/s13075-019-1961-4 | L3_Human_DED | unknown | unknown | unknown | ADDE/SS-DED | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1038/s41598-018-30032-5 | L3_Human_DED | unknown | LC-MS/MS-LFQ | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.7717/peerj.9250 | L3_Human_DED | unknown | LC-MS/MS-DIA | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1007/s00417-018-3984-y | L3_Human_DED | unknown | 2DE-MALDI-TOF-MS | Schirmer strip | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1038/s41598-019-51837-y | L3_Human_DED | unknown | unknown | unknown | unknown | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1038/srep29629 | L3_Human_DED | unknown | unknown | unknown | ADDE/SS-DED | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| 10.1186/s13075-017-1228-x | L3_Human_DED | unknown | unknown | unknown | ADDE/SS-DED | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |
| PXD028922 | L3_Human_DED | unknown | unknown | unknown | ADDE/SS-DED | unknown | True | INCLUDE_NEEDS_MANUAL_SUPP |

## 强制种子核验

| verified_accession_or_doi | title | species | inclusion_status | exclusion_reason |
| --- | --- | --- | --- | --- |
| 10.1111/vop.70223 | Canine Tear Proteomics: A New Frontier in Veterinary Ophthalmology. | Canis lupus familiaris | EXCLUDE | REVIEW_NO_PRIMARY_COHORT |
| 10.3390/ani16020160 | Tear Protein Alteration in Dogs with Keratoconjunctivitis Sicca. | Canis lupus familiaris | INCLUDE_NEEDS_MANUAL_SUPP | SEMANTIC_COHORT_AND_CONTRAST_REVIEW_REQUIRED |
| 10.14202/vetworld.2021.1711-1717 | Changes in tear protein profile in dogs with keratoconjunctivitis sicca following topical treatment using cyclosporine A. | Canis lupus familiaris | INCLUDE_READY | unknown |
| 10.1016/j.jtos.2025.05.004 | Identification of a translatable animal model for dry eye disease using comparative analysis of tear proteins across species. | Canis lupus familiaris | EXCLUDE | COMPUTATIONAL_SEQUENCE_BENCHMARK_NO_DISEASE_COHORT |
| PXD076652 | UNVERIFIED_SEED | unknown | EXCLUDE | SEED_API_UNAVAILABLE |
| PXD020217 | Human Tear using MALDI-TOF-MS for Dry Eye syndrome | {'@type': 'CvParam', 'cvLabel': 'NEWT', 'accession': 'NEWT:9606', 'name': 'Homo sapiens (human)'} | INCLUDE_NEEDS_MANUAL_SUPP | TABLE_NOT_YET_VERIFIED |
| PXD003124 | Dog tear film proteome in-depth analysis | {'@type': 'CvParam', 'cvLabel': 'NEWT', 'accession': 'NEWT:9615', 'name': 'Canis familiaris (dog) (canis lupus familiaris)'} | EXCLUDE | RAW_ONLY_NO_QUANT_TABLE |

## 冻结映射与风险

| anchor | verification_status | rows |
| --- | --- | --- |
| ALB | UNRESOLVED_COMPARA_NOT_LINKED | 1 |
| ANXA1 | COMPARA_VERIFIED | 1 |
| ANXA1 | UNRESOLVED_COMPARA_NOT_LINKED | 1 |
| C3 | COMPARA_VERIFIED | 2 |
| Can f 1 | UNRESOLVED_COMPARA_NOT_LINKED | 1 |
| HSPB1 | UNRESOLVED_COMPARA_NOT_LINKED | 1 |
| IGHG | UNRESOLVED_NO_EXACT_GENE_MATCH | 1 |
| KRT1 | UNRESOLVED_COMPARA_NOT_LINKED | 1 |
| KRT5 | UNRESOLVED_NO_EXACT_GENE_MATCH | 1 |
| LACRT | UNRESOLVED_NO_EXACT_GENE_MATCH | 1 |
| LCN1 | UNRESOLVED_NO_EXACT_GENE_MATCH | 1 |
| LTF | COMPARA_VERIFIED | 4 |
| LYZ | COMPARA_VERIFIED | 1 |
| LYZ | UNRESOLVED_COMPARA_NOT_LINKED | 1 |
| MMP9 | UNRESOLVED_COMPARA_NOT_LINKED | 1 |
| OPRPN | UNRESOLVED_NO_EXACT_GENE_MATCH | 1 |
| PIP | UNRESOLVED_NO_EXACT_GENE_MATCH | 1 |
| PROL1 | UNRESOLVED_NO_EXACT_GENE_MATCH | 1 |
| PRR4 | UNRESOLVED_NO_EXACT_GENE_MATCH | 1 |
| S100A12 | COMPARA_VERIFIED | 2 |
| S100A8 | COMPARA_VERIFIED | 2 |
| S100A8 | UNRESOLVED_COMPARA_NOT_LINKED | 1 |
| S100A9 | COMPARA_VERIFIED | 2 |
| SCGB2A1 | UNRESOLVED_NO_EXACT_GENE_MATCH | 1 |
| SERPINA1 | COMPARA_VERIFIED | 1 |
| TF | UNRESOLVED_NO_EXACT_GENE_MATCH | 1 |

映射范围为指定锚点家族；尚非所有候选蛋白的完整字典。UniProt reviewed 优先；仅 TrEMBL 命中的所有候选保留，不能将候选 accession 当成唯一规范条目。仅 Ensembl source/target gene ID 与 UniProt 交叉引用一致时赋予 ortholog 类型。同名或高相似度不被当作正交证据。全局一致性为 BLOSUM62、gap open -10、extend -0.5 的全局比对；分母含缺口列，不代表表位保守性。Can f 1 与 LCN1、OPRPN/PROL1、免疫球蛋白家族存在未解决映射时保留 unmapped；没有凭功能相似性标注 paralog_functional_substitute。

犬 KCS 独立队列数、人类 ADDE/EDE 平衡、浓度与分泌通量、CsA 前后匹配信息尚需逐篇核验。自动从摘要提取的物种/平台/采样字段是筛查线索；涉及多种方法的文章不能直接当作单一队列。零 ready 时不得报告已具备跨物种疾病比较基础。

## 重跑与验收

Python 3.14.8；环境 /Users/zy/.venvs/tear_proteomics。依赖见 requirements_lock.txt。

执行顺序：audit_repositories.py → verify_pubmed_seeds.py → fetch_open_assets.py → build_ortholog_map.py → report_gate0.py → generate_manifest.py → pytest -v。原始响应按 URL/参数哈希缓存；保留缓存可离线复验。原始归档完成后文件只读。

检验实际输出见 manifests/pytest.log；SHA256 覆盖 data/raw 与 data/processed 全部文件。数据契约测试允许显式 unresolved 项，不证明缺失信息已经补齐。

## Gate 0 未闭合项

- 所有纳入候选仍需逐表完成蛋白标识、疾病比较、方向和样本量核验。

- 未解决的锚点家族与仅 TrEMBL 多候选关系阻止将当前表称为完整规范同源字典。

- 需人工处理的实测链接及补充表标签列于 manual_download_needed.md；没有抓到编号时保留 unknown。

- 保持 No-Go，等待用户确认最终纳入队列及补充证据后再评估；不得提前执行 Gate 1。

## 归档权限
已请求 raw 文件 chmod 0444；当前文件系统仍显示写权限的文件数 455。该卷无法可靠强制逐文件只读时，以 SHA256 冻结审计；禁止把只读要求报告为已满足。
