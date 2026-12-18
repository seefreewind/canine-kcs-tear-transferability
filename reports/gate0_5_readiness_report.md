# Gate 0.5 就绪度审计

日期：2026-12-16（Asia/Shanghai）。未执行 Gate 1 统计检验或绘图。

**科学结论：No-Go**。仅当所有量化门槛同时满足方可 Go。pytest 工程契约与科学准入分别报告。

## 科学门槛计数

{
  "Canine-Baseline": 3,
  "Canine-KCS": 2,
  "Human-ADDE/SS-DED": 4,
  "Human-EDE/MGD": 3
}

保守锚点 ID 桥接未解决数：0；所有非免疫球蛋白映射覆盖率 ≥85%：False。

## 最终就绪队列

| cohort_id | doi_or_accession | layer | disease_subtype | n_cases | n_controls | platform | sampling_method | extracted_protein_count | protein_count | mapping_coverage_percent | independence_group |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Winiarczyk2015_baseline | 10.1371/journal.pone.0144242 | L1_Baseline | Canine-Baseline | 0 | 6 | 1DE-MALDI-TOF-MS/MS | Schirmer strip | 125 | 125 | 61.6 | 10.1371/journal.pone.0144242 |
| Ritchoo2022_baseline | 10.1186/s12917-022-03543-7 | L1_Baseline | Canine-Baseline | 0 | 16 | 2DE-LC-MS/MS | Schirmer strip / capillary / sponge | 14 | 11 | 18.182 | 10.1186/s12917-022-03543-7 |
| Sussadee2021_KCS | 10.14202/vetworld.2021.1711-1717 | L2_Canine_Disease | Canine-KCS | 13 | 15 | 2DE-MS (instrument not specified) | Schirmer strip | 12 | 5 | 60.0 | 10.14202/vetworld.2021.1711-1717 |
| MGD2023_LFQ | 10.3390/ijms242015115 | L3_Human_DED | Human-EDE/MGD | 10 | 11 | LC-MS/MS-LFQ | Schirmer strip | 88 | 88 | 78.873 | 10.3390/ijms242015115 |
| Soria2017_DE | 10.1038/s41598-017-17536-2 | L3_Human_DED | Human-ADDE/SS-DED | 7 | 18 | LC-MS/MS-LFQ | capillary | 17 | 17 | 58.824 | 10.1038/s41598-017-17536-2 |
| Soria2017_MGD | 10.1038/s41598-017-17536-2 | L3_Human_DED | Human-EDE/MGD | 12 | 18 | LC-MS/MS-LFQ | capillary | 3 | 3 | 100.0 | 10.1038/s41598-017-17536-2 |
| Perumal2016_DRYaq | 10.1038/srep29629 | L3_Human_DED | Human-ADDE/SS-DED | 20 | 20 | LC-MS/MS-LFQ + targeted AIMS | Schirmer strip | 11 | 11 | 63.636 | 10.1038/srep29629 |
| Perumal2016_DRYlip | 10.1038/srep29629 | L3_Human_DED | Human-EDE/MGD | 20 | 20 | LC-MS/MS-LFQ + targeted AIMS | Schirmer strip | 5 | 5 | 40.0 | 10.1038/srep29629 |
| Perumal2016_DRYaqlip | 10.1038/srep29629 | L3_Human_DED | Human-Mixed-DED | 20 | 20 | LC-MS/MS-LFQ + targeted AIMS | Schirmer strip | 13 | 13 | 53.846 | 10.1038/srep29629 |
| pSS2017_tears | 10.1186/s13075-017-1228-x | L3_Human_DED | Human-ADDE/SS-DED | 11 | 11 | LC-MS/MS-DDA (Q Exactive) | Schirmer strip | 5 | 5 | 60.0 | 10.1186/s13075-017-1228-x |
| GVHD2020_TableS3 | 10.1186/s12014-020-09307-5 | L3_Human_DED | Human-Mixed-DED | 10 | 6 | LC-MS/MS-LFQ (LTQ Orbitrap Velos) | eye flush | 71 | 71 | 65.152 | 10.1186/s12014-020-09307-5 |
| Yogo2026_KCS_direction | 10.3390/ani16020160 | L2_Canine_Disease | Canine-KCS | 7 | 5 | 2DE-MALDI-TOF-MS | Schirmer strip | 3 | 3 | 100.0 | 10.3390/ani16020160 |
| Sussadee2021_CsA | 10.14202/vetworld.2021.1711-1717 | L2_Canine_Disease | Canine-CsA | 10 | 13 | 2DE-MS (instrument not specified) | Schirmer strip | 2 | 2 | 100.0 | 10.14202/vetworld.2021.1711-1717 |
| Winiarczyk2020_diabetes | 10.3390/ani10122416 | L2_Canine_Disease | Canine-NonKCS-Control | 15 | 13 | 2DE-MALDI-TOF-MS | Schirmer strip | 9 | 9 | 77.778 | 10.3390/ani10122416 |
| Winiarczyk2025_sex_baseline | 10.3390/ani15070904 | L1_Baseline | Canine-Baseline | 0 | 22 | 2DE-MALDI-TOF-MS | Schirmer strip | 8 | 8 | 75.0 | 10.3390/ani15070904 |
| Jung2017_TF_MRM | 10.1038/s41598-017-13817-y | L3_Human_DED | Human-Mixed-DED | 17 | 17 | targeted LC-MRM (Agilent6490) | polyester wick at lower tear meniscus | 3 | 3 | 100.0 | 10.1038/s41598-017-13817-y |
| pSS2019_tears_selected | 10.1186/s13075-019-1961-4 | L3_Human_DED | Human-ADDE/SS-DED | 10 | 10 | LC-MS/MS-DDA (Q Exactive) | Schirmer strip | 238 | 238 | 91.139 | 10.1186/s13075-019-1961-4 |

源表条目数 extracted_protein_count 与去重蛋白输入数 protein_count 分开列示；多个胶点不能作为独立蛋白或生物学重复。来源鉴定表中的异物种 accession 保留实际 taxid，不静默改写为犬 accession。

## 每队列映射覆盖率

| cohort_id | protein_count | non_ig_total | mapped_count | mapping_coverage_percent |
| --- | --- | --- | --- | --- |
| GVHD2020_TableS3 | 71 | 66 | 43 | 65.152 |
| Jung2017_TF_MRM | 3 | 3 | 3 | 100.0 |
| MGD2023_LFQ | 88 | 71 | 56 | 78.873 |
| Perumal2016_DRYaq | 11 | 11 | 7 | 63.636 |
| Perumal2016_DRYaqlip | 13 | 13 | 7 | 53.846 |
| Perumal2016_DRYlip | 5 | 5 | 2 | 40.0 |
| Ritchoo2022_baseline | 11 | 11 | 2 | 18.182 |
| Soria2017_DE | 17 | 17 | 10 | 58.824 |
| Soria2017_MGD | 3 | 3 | 3 | 100.0 |
| Sussadee2021_CsA | 2 | 2 | 2 | 100.0 |
| Sussadee2021_KCS | 5 | 5 | 3 | 60.0 |
| Winiarczyk2015_baseline | 125 | 125 | 77 | 61.6 |
| Winiarczyk2020_diabetes | 9 | 9 | 7 | 77.778 |
| Winiarczyk2025_sex_baseline | 8 | 8 | 6 | 75.0 |
| Yogo2026_KCS_direction | 3 | 2 | 2 | 100.0 |
| pSS2017_tears | 5 | 5 | 3 | 60.0 |
| pSS2019_tears_selected | 238 | 237 | 216 | 91.139 |

## 锚点状态

| anchor | human_uniprot | dog_uniprot | mapping_status | global_identity_percent | candidate_count |
| --- | --- | --- | --- | --- | --- |
| LCN1 | P31025 | A0A8I3NBT3 | COMPARA_VERIFIED_ORTHOLOG | 56.8182 | 1 |
| Can f 1 | P31025 | O18873 | PARALOG_OR_FAMILY_HOMOLOG | 56.8182 | 1 |
| LYZ | P61626 | P81709 | COMPARA_VERIFIED_ORTHOLOG | 71.6216 | 3 |
| LTF | P02788 | A0A8I3NMR3 | COMPARA_VERIFIED_ORTHOLOG | 73.662 | 4 |
| PRR4 | Q16378 |  | TRUE_LINEAGE_ABSENCE_OR_UNANNOTATED_IN_DOG |  | 0 |
| OPRPN | Q99935 |  | TRUE_LINEAGE_ABSENCE_OR_UNANNOTATED_IN_DOG |  | 0 |
| PROL1 | Q99935 |  | TRUE_LINEAGE_ABSENCE_OR_UNANNOTATED_IN_DOG |  | 0 |
| LACRT | Q9GZZ8 |  | TRUE_LINEAGE_ABSENCE_OR_UNANNOTATED_IN_DOG |  | 0 |
| PIP | P12273 | A0A8I3PBW1 | COMPARA_VERIFIED_ORTHOLOG | 50.0 | 2 |
| SCGB2A1 | O75556 | A0A8I3NC85 | COMPARA_VERIFIED_ORTHOLOG | 33.3333 | 6 |
| S100A8 | P05109 | A0A8I3MKE4 | COMPARA_VERIFIED_ORTHOLOG | 40.1163 | 3 |
| S100A9 | P06702 | A0A8I3MLA2 | COMPARA_VERIFIED_ORTHOLOG | 41.3043 | 2 |
| S100A12 | P80511 | A0A8I3N1I2 | COMPARA_VERIFIED_ORTHOLOG | 53.6364 | 2 |
| MMP9 | P14780 | O18733 | COMPARA_VERIFIED_ORTHOLOG | 80.3395 | 3 |
| HSPB1 | P04792 | P42929 | COMPARA_VERIFIED_ORTHOLOG | 85.7143 | 4 |
| KRT1 | P04264 |  | TRUE_LINEAGE_ABSENCE_OR_UNANNOTATED_IN_DOG |  | 0 |
| KRT5 | P13647 |  | TRUE_LINEAGE_ABSENCE_OR_UNANNOTATED_IN_DOG |  | 0 |
| ANXA1 | P04083 | A0A8I3M9P4 | COMPARA_VERIFIED_ORTHOLOG | 91.3295 | 2 |
| ALB | P02768 | P49822 | COMPARA_VERIFIED_ORTHOLOG | 80.1314 | 4 |
| TF | P02787 |  | TRUE_LINEAGE_ABSENCE_OR_UNANNOTATED_IN_DOG |  | 0 |
| IGHG | P01860 |  | IG_VARIABLE_OR_CONSTANT_MULTILOCUS |  | 0 |
| C3 | P01024 | A0A8I3NQA0 | COMPARA_VERIFIED_ORTHOLOG | 72.0399 | 2 |
| SERPINA1 | P01009 | A0A8I3MPS2 | COMPARA_VERIFIED_ORTHOLOG | 74.4019 | 1 |

## 未就绪与排除记录

| doi | inclusion_status | reason |
| --- | --- | --- |
| 10.2478/jvetres-2022-0053 | INCLUDE_NEEDS_MANUAL_SUPP | DIABETIC_RETINOPATHY_RATIO_C_D_ORIENTATION_NOT_YET_VERIFIED |
| 10.1089/jop.2019.0020 | EXCLUDE | PREDNISONE_PHARMACOKINETICS_NOT_PROTEOMICS |
| 10.3390/biology15191761 | INCLUDE_NEEDS_MANUAL_SUPP | CLN2_PRIMARY_DISEASE_BASELINE_TEAR_STRATUM_NOT_YET_VERIFIED |
| 10.1167/iovs.67.10.8 | INCLUDE_NEEDS_MANUAL_SUPP | DIFFERENTIAL_PROTEIN_TABLES_UNAVAILABLE_INLINE_COMMON_PROTEINS_ONLY |
| 10.1167/iovs.66.4.44 | EXCLUDE | MURINE_LACRIMAL_GLAND_NOT_HUMAN_TEAR |
| 10.3390/ijms232315239 | EXCLUDE | DED_SUBTYPE_COMPARISON_NO_HEALTHY_CONTROL |
| 10.3389/fphar.2021.787193 | INCLUDE_NEEDS_MANUAL_SUPP | PROTEOMIC_ANALYZED_SUBSET_N_NOT_YET_VERIFIED_VERSUS_TOTAL_COLLECTION_COUNTS |
| 10.3390/ijms23073714 | INCLUDE_NEEDS_MANUAL_SUPP | INLINE_TEAR_TABLES_HNC_ONLY_PSS_CONTROL_PROTEIN_DIRECTIONS_NOT_YET_EXTRACTED |
| 10.1038/s41598-023-50342-7 | EXCLUDE | MGD_SEVERITY_ONLY_NO_HEALTHY_CONTROL |
| 10.3390/metabo13111125 | EXCLUDE | METABOLOMICS_NOT_PROTEOMICS |
| 10.1186/s12886-026-04958-8 | EXCLUDE | GENETIC_ANIRIDIA_PRIMARY_ENDPOINT_NOT_DED |
| 10.3390/proteomes13030029 | EXCLUDE | NON_DED_DIABETES_COHORT |
| 10.1038/s41598-025-17105-y | EXCLUDE | NON_DED_OCULAR_DISEASE |
| 10.1167/iovs.66.14.11 | EXCLUDE | THYROID_EYE_DISEASE_NOT_DED |
| 10.1167/iovs.64.13.13 | EXCLUDE | HEALTHY_HUMAN_VARIABILITY_ONLY |
| 10.3390/ijms232314653 | EXCLUDE | NON_DED_OCULAR_DISEASE |
| 10.1167/tvst.9.13.8 | INCLUDE_NEEDS_MANUAL_SUPP | ONLY_INDIRECT_A_B_AND_B_C_RATIOS_NO_DIRECT_DISEASE_HEALTHY_RATIO_EXTRACTED |
| 10.1038/s41598-018-30032-5 | EXCLUDE | NON_DED_OCULAR_DISEASE |

## 解释边界

独立队列以 independence_group 去重；同一研究的治疗随访、重复比较或论文/PRIDE重复提交不得计为独立验证。定性方向表不重建效应量；空值不填0。作者仅报告显著蛋白或UP列表时，未列出的蛋白不被视为UNCHANGED或DOWN，也不能直接当作完整检测背景；pSS2019的238条记录是TableS2报告的UP集合。免疫球蛋白多基因座不作为唯一1:1正交映射。无 homology 返回不等于确证进化缺失。

## 参考注释与家族核验边界

KRT1/KRT5/TF：当前规范人类ENSG查询确无家犬ROS_Cfam_1.0 Compara目标，未筛选结果包含澳洲野犬同源条目；未用澳洲野犬替代家犬。此类归为参考注释/Compara缺口，不宣称真实进化缺失，也不计为成功跨物种映射。PRR4/LACRT及相关分泌蛋白无家犬直系同源返回时同样保留注释缺口限制；GeneTree失败不能充作缺失证据。LCN1的官方狗目标OBP2B与已reviewed Can f 1序列不同，后者仅有家族证据时保持独立分类。

## 外置盘完整性与只读策略

外置盘逐文件 chmod 无法可靠强制只读。本阶段以 manifests/gate0_5_sha256.json 为唯一完整性冻结依据；历史 gate0_sha256.json 保留原状，仅供追溯，不覆盖本次数据版本。测试逐文件核验新清单，忽略 macOS AppleDouble 文件（._*，非科学资产）。

## 验收记录

完整 pytest -v 输出见 manifests/pytest_gate0_5.log。若任何科学准入断言失败，必须保留失败，不能删测或降格成警告以制造通过。

## 人工补充与证据追溯

附表三通道的逐项结果见 supplements_v2 资产库存和运行日志。原始表、source_table_ref、队列 source_sha256 保留证据链。现有最低队列数门槛已由公开证据达到；直接影响本轮门槛且仍需人工补下载的文献清单为0篇。未取得的其余附表保留在三通道审计中。人类CsA全文/蛋白表仍未验证，属于后续扩展候选，不计入本轮量化Go门槛。任何映射覆盖率不足应通过映射证据补全处理，不能用无关附表替代。

## Yogo 2026 与人类 CsA

Yogo 补充 PDF 已下载；MinerU 两次受运行环境限制失败后，使用 PyMuPDF 提取文字并查看原始胶图。15页仅原始2DE胶图，没有可直接提取的方向/定量表；未开展图像定量。独立复核正文Results3.3与3.5后，白蛋白、乳铁蛋白及Ig重链被明确描述为上调，因此按用户准许的定性标准纳入3条UP记录，数值效应量与蛋白检验P值留空。总蛋白浓度为KCS30.7±13.5vs健康11.5±1.8mg/mL，正文Mann–Whitney U报告p<0.032；估算总通量比0.64为描述性推导，无通量统计检验。上述总量不能替代蛋白特异性效应。人类CsA研究检出 DOI 10.1016/j.jtos.2023.04.015，摘要显示80例DED、CsA0.1%组28例；尚未核实可用定量表，不能报告未检出研究，也不能标为就绪。

## 后续状态

本阶段暂停；等待用户确认后续队列，禁止自动进入 Gate 1。

冻结清单文件数：4830（data/raw 与 data/processed，排除 AppleDouble）。

最终验收命令：`python -m pytest -v -W error`；27 passed in 110.98s (0:01:50)。所有警告按错误处理，最终运行0 warnings。