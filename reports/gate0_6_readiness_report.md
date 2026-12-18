# Gate 0.6 工程解析与生物学分层验收

日期：2026-12-16（Asia/Shanghai）。未进入Gate1，未进行统计整合或绘图。

**Gate 0.6：No-Go**。任一硬门槛失败保持No-Go；四类生物学分层不等于临床可迁移性。

## 工程门槛

{
  "observed": {
    "non_ig_total": 593,
    "source_resolved_count": 572,
    "source_resolution_percent": 96.45868465430016,
    "engineering_bridge_unresolved": 19,
    "engineering_bridge_percent": 3.204047217537943,
    "anchor_unresolved": 0,
    "true_tier1_plus_tier2_count": 556,
    "true_tier1_plus_tier2_percent": 93.76053962900505,
    "current_engineering_bridge_percent": 3.242320819112628,
    "current_non_ig_total": 586,
    "current_non_ig_resolution_percent": 97.61092150170649,
    "new_ig_from_original_non_ig": 7
  },
  "checks": {
    "pooled_resolution_90": true,
    "per_cohort_resolution_85": true,
    "anchor23_no_bridge": true,
    "engineering_bridge_max5": true,
    "resolved_tier_classified": false,
    "original_inputs_preserved": true,
    "diagnostics144_partition": true
  }
}

## Before / After 的计量基础

{
  "non_ig_total": 593,
  "source_canonical_receipts_reconstructed": 146,
  "source_resolution_reconstructed_percent": 24.620573355817875,
  "metric_scope": "Archived primary/secondary accession evidence only; strict source taxon match and unambiguous canonical group; conservative lower bound, not legacy orthology coverage",
  "legacy_orthology_count": 449,
  "legacy_bridge_unresolved_count": 95,
  "legacy_bridge_unresolved_percent": 16.020236087689714
}

旧449是跨物种正交同源成功数，绝不是源条目工程解析成功数。Before从历史UniProt主/次登录号证据重构，信息不足时仅报告可证明的下界，不补写成449/593。After仅以canonical_resolution_status与官方source_canonical_uniprot/source_canonical_gene_id及源taxon证据判断，不以存在人类同源条目替代源ID解析。

## 每队列工程解析

| cohort_id | protein_count | non_ig_total | adjusted_non_ig_total | current_non_ig_total | source_resolved_count | id_bridge_unresolved_count | ig_count | tier1_count | tier2_count | tier3_count | absence_or_unannotated_count | true_ortholog_count | source_resolution_percent | adjusted_source_resolution_percent | true_ortholog_percent | id_bridge_unresolved_percent |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GVHD2020_TableS3 | 71 | 66 | 61 | 61 | 55 | 6 | 10 | 49 | 5 | 0 | 1 | 54 | 83.333333 | 90.163934 | 81.818182 | 9.090909 |
| Jung2017_TF_MRM | 3 | 3 | 3 | 3 | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 3 | 100.0 | 100.0 | 100.0 | 0.0 |
| MGD2023_LFQ | 88 | 71 | 71 | 71 | 71 | 1 | 17 | 68 | 1 | 0 | 1 | 69 | 100.0 | 100.0 | 97.183099 | 1.408451 |
| Perumal2016_DRYaq | 11 | 11 | 11 | 11 | 10 | 1 | 0 | 8 | 1 | 0 | 1 | 9 | 90.909091 | 90.909091 | 81.818182 | 9.090909 |
| Perumal2016_DRYaqlip | 13 | 13 | 13 | 13 | 12 | 1 | 0 | 9 | 2 | 0 | 1 | 11 | 92.307692 | 92.307692 | 84.615385 | 7.692308 |
| Perumal2016_DRYlip | 5 | 5 | 5 | 5 | 4 | 1 | 0 | 3 | 0 | 0 | 1 | 3 | 80.0 | 80.0 | 60.0 | 20.0 |
| Ritchoo2022_baseline | 11 | 11 | 11 | 11 | 10 | 2 | 0 | 8 | 1 | 0 | 0 | 9 | 90.909091 | 90.909091 | 81.818182 | 18.181818 |
| Soria2017_DE | 17 | 17 | 17 | 17 | 17 | 1 | 0 | 10 | 2 | 0 | 4 | 12 | 100.0 | 100.0 | 70.588235 | 5.882353 |
| Soria2017_MGD | 3 | 3 | 3 | 3 | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 3 | 100.0 | 100.0 | 100.0 | 0.0 |
| Sussadee2021_CsA | 2 | 2 | 2 | 2 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 2 | 100.0 | 100.0 | 100.0 | 0.0 |
| Sussadee2021_KCS | 5 | 5 | 5 | 5 | 5 | 0 | 0 | 3 | 2 | 0 | 0 | 5 | 100.0 | 100.0 | 100.0 | 0.0 |
| Winiarczyk2015_baseline | 125 | 125 | 123 | 123 | 119 | 4 | 2 | 112 | 6 | 1 | 0 | 118 | 95.2 | 96.747967 | 94.4 | 3.2 |
| Winiarczyk2020_diabetes | 9 | 9 | 9 | 9 | 9 | 0 | 0 | 9 | 0 | 0 | 0 | 9 | 100.0 | 100.0 | 100.0 | 0.0 |
| Winiarczyk2025_sex_baseline | 8 | 8 | 8 | 8 | 8 | 0 | 0 | 6 | 2 | 0 | 0 | 8 | 100.0 | 100.0 | 100.0 | 0.0 |
| Yogo2026_KCS_direction | 3 | 2 | 2 | 2 | 2 | 0 | 1 | 2 | 0 | 0 | 0 | 2 | 100.0 | 100.0 | 100.0 | 0.0 |
| pSS2017_tears | 5 | 5 | 5 | 5 | 5 | 0 | 0 | 5 | 0 | 0 | 0 | 5 | 100.0 | 100.0 | 100.0 | 0.0 |
| pSS2019_tears_selected | 238 | 237 | 237 | 237 | 237 | 2 | 1 | 222 | 12 | 0 | 1 | 234 | 100.0 | 100.0 | 98.734177 | 0.843882 |

Before/After对照固定旧593个非Ig源键，即使后续证实部分属于Ig也保留在593对照分母中。科学准入使用证据核验后的当前非Ig口径：总体解析率≥90%、当前非Ig≥10的单队列解析率≥85%、当前非Ig工程断链率≤5%。合法新增Ig可从当前非Ig分母排除，但必须有独立证据；原593与当前分母同时展示，未表征条目不得随意剔除。四tier完整性只检验当前实际非Ig且已规范解析的输入；新增Ig保留IG_MULTILOCUS分类，不强塞入四tier。

## 原144条未成功正交输入的互斥诊断

| diagnostic_bucket | count |
| --- | --- |
| A | 92 |
| B | 34 |
| C | 11 |
| D | 7 |

144的键为cohort_id+protein_id_raw+gene_symbol_raw+protein_name_raw+source_species，跨队列的同一蛋白分别计数。API失败保留技术失败，不能被写成生物学阴性。D类需要独立污染证据，keratin名称本身不构成污染证据。

## Yogo与人类CsA定向证据复核

{
  "Yogo2026": {
    "sample_metadata": {
      "n_cases": 7,
      "n_controls": 5,
      "biological_unit": "dog",
      "breed": "Beagle",
      "subtype": "Canine-KCS",
      "sampling": "STT strip in ventral conjunctival fornix for 1 min; PBS extraction",
      "platform": "2DE normalized spot volumes (PDQuest7.3.1), ImageJ1.49 validation, MALDI-TOF peptide mass fingerprinting",
      "normalization": "relative normalized spot volume; total protein concentration separately measured by UV280 after TCA precipitation",
      "contrast": "Disease vs. Healthy Control",
      "threshold_note": "Methods >=4-fold spot threshold is not a reported individual protein FC; Mascot p<0.05 is identification significance, not expression p."
    },
    "protein_direction_review": [
      {
        "protein": "Serum albumin",
        "direction": "UP",
        "protein_p_value": null,
        "log2fc": null
      },
      {
        "protein": "Lactotransferrin isoform 1",
        "direction": "UP",
        "protein_p_value": null,
        "log2fc": null
      },
      {
        "protein": "Immunoglobulin gamma heavy chain C",
        "direction": "UP",
        "protein_p_value": null,
        "log2fc": null
      },
      {
        "protein": "Major allergen Can f 1",
        "direction": null,
        "protein_p_value": null,
        "log2fc": null
      },
      {
        "protein": "Lysozyme C, milk isozyme",
        "direction": null,
        "protein_p_value": null,
        "log2fc": null
      }
    ],
    "total_tear_measurements": {
      "concentration_mg_mL": {
        "KCS_mean": 30.7,
        "KCS_sd": 13.5,
        "healthy_mean": 11.5,
        "healthy_sd": 1.8,
        "test": "Mann-Whitney U",
        "p_value": "<0.032",
        "source": "Results 3.1"
      },
      "STT_mm_min": {
        "KCS_mean": 5.4,
        "KCS_sd": 1.8,
        "healthy_mean": 22.9,
        "healthy_sd": 5.6,
        "source": "Results 3.1 and Table 2"
      },
      "estimated_total_flux": {
        "KCS_relative": 0.64,
        "healthy_relative": 1.0,
        "type": "STT-derived relative volume times relative total concentration; estimated proxy, not directly measured secretion",
        "statistical_test": null,
        "source": "Table 2 note explicitly descriptive, no statistical analysis"
      }
    },
    "low_mass_signals": {
      "mz_ranges": [
        [
          4400,
          4700
        ],
        [
          5500,
          5750
        ]
      ],
      "KCS_direction": "reduced or absent",
      "identity": "unidentified; proline-rich-protein-like interpretation only",
      "not_assignable_to": [
        "LYZ",
        "Can f 1",
        "PRR4",
        "OPRPN"
      ],
      "reason": "No peptide/protein assignment supplied for these signals; LYZ theoretical 14472 Da and Can f 1 19248 Da exceed 10000 Da acquisition upper limit."
    },
    "new_qualifying_rows": 0,
    "supplement_assessment": "15-page original 2DE gel images; MinerU failed and documented fallback Markdown used. No named protein quantitative table or additional explicit direction recovered.",
    "source": {
      "path": "data/raw/pmc_papers/PMC12837657_ncbi.xml",
      "sha256": "5472b20e15a409bd416639fc35184492c311d970bde589dd576d6608dead8d93"
    }
  },
  "Human_CsA": {
    "doi": "10.1016/j.jtos.2023.04.015",
    "title": "Proteomic analysis of tears in dry eye disease: A prospective, double-blind multicenter study.",
    "inclusion_status": "EXCLUDE",
    "exclusion_reason": "PAYWALLED_NO_OPEN_TABLE",
    "closed_access_evidence": {
      "EuropePMC": {
        "isOpenAccess": "N",
        "inPMC": "N",
        "inEPMC": "N",
        "hasPDF": "N",
        "hasSuppl": "N",
        "hasData": "N",
        "fullTextUrlList": {
          "fullTextUrl": [
            {
              "availability": "Subscription required",
              "availabilityCode": "S",
              "documentStyle": "doi",
              "site": "DOI",
              "url": "https://doi.org/10.1016/j.jtos.2023.04.015"
            }
          ]
        }
      },
      "OpenAlex": {
        "is_oa": false,
        "oa_status": "closed",
        "oa_url": null,
        "any_repository_has_fulltext": false
      },
      "publisher_Elsevier_API": {
        "HTTP_status": 200,
        "openaccess": "0",
        "openaccessArticle": "false",
        "openArchiveArticle": "false",
        "fulltext_or_tables_returned": false
      },
      "PRIDE": {
        "doi_keyword_results": [],
        "exact_title_keyword_results": []
      },
      "ProteomeXchange": {
        "response_rows": 59348,
        "exact_doi_pmid_title_matches": [],
        "limitation": "Endpoint ignored search parameter and returned public dataset index; checked DOI, PMID and exact title locally. Index absence does not prove no private/unlinked dataset."
      }
    },
    "not_curated_reason": "Public abstract provides direction and arm sizes, but complete protein table, sampling/platform/normalization and per-protein comparison details are not accessible. No protein cohort promoted from abstract alone.",
    "limitations": [
      "Publisher landing page HTTP403 is access failure, not the basis for paywall inference; closed status is supported positively by EuropePMC, OpenAlex and publisher API.",
      "No PXD identified via bounded DOI/title searches and public index. Private, embargoed, poorly linked deposits cannot be excluded.",
      "No assertion that subscription supplementary material does not exist; no open quantitative table verified."
    ]
  },
  "Task0_6_3_limits": {
    "scope": [
      "Yogo2026",
      "Human CsA DOI 10.1016/j.jtos.2023.04.015"
    ],
    "Yogo_no_additional_named_direction": true,
    "protein_vs_total_quantitation_separated": true,
    "Yogo_LYZ_Canf1_direction_unknown": true,
    "nonassigned_low_mass_peaks_excluded": true,
    "human_CsA_open_table_unavailable": true,
    "old_gate0_5_files_modified": false,
    "prisma_rows_changed": 1,
    "source_ledger": {
      "path": "data/processed/prisma_audit_ledger.csv",
      "sha256": "1f751ce8e56e929a1b63c33e33c7d181913fb31ec85181e5276cef16f745d69c"
    },
    "v2_ledger": {
      "path": "data/processed/gate0_6/prisma_audit_ledger_v2.csv",
      "sha256": "0f0eaa566f288786d6c639977a15be89d9d63c81392eb4ee2683a441a10ff878"
    },
    "new_network_cache_directory": "data/raw/gate0_6",
    "Gate1_performed": false
  }
}

Yogo只有3条原有具名UP方向；LYZ与Can f 1本队列方向未知，不把未定名低分子峰赋予基因。总量浓度、估算通量与蛋白特异性效应分别保留。人类CsA研究确实存在；付费与未获得开放蛋白表仅限制本轮纳入，不宣称不存在干预研究。

## 23锚点标签

| anchor | mapping_status | evidence_tier | biological_tier | human_canonical_uniprot | dog_canonical_uniprot | human_ensembl_ids | dog_ensembl_ids | orthology_evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LCN1 | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | P31025 | A0A8I3NBT3 | ENSG00000160349 | ENSCAFG00845009522 | Official gene-level orthology assertion with taxon9615 verification; targets are aligned JSON records |
| Can f 1 | TIER3_PARALOG_OR_FAMILY_ONLY | TIER3_PARALOG_OR_FAMILY_ONLY | TIER3_PARALOG_OR_FAMILY_ONLY | P31025 | O18873 |  |  | Shared InterPro family domains IPR000566,IPR002345,IPR002450,IPR012674; no functional substitution or one-to-one orthology asserted |
| LYZ | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | P61626 | P81709 | ENSG00000090382 | ENSCAFG00845017223 | Official gene-level orthology assertion with taxon9615 verification; targets are aligned JSON records |
| LTF | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | P02788 | A0A8I3NMR3 | ENSG00000012223 | ENSCAFG00845011930 | Official gene-level orthology assertion with taxon9615 verification; targets are aligned JSON records |
| PRR4 | TRUE_ABSENCE_OR_UNANNOTATED_IN_DOG | TRUE_ABSENCE_OR_UNANNOTATED_IN_DOG | TRUE_ABSENCE_OR_UNANNOTATED_IN_DOG | Q16378 |  | ENSG00000111215;ENSG00000263247;ENSG00000282269 |  | Successful Compara and NCBI/HCOP negatives; annotation omission remains possible, not evolutionary loss |
| OPRPN | TRUE_ABSENCE_OR_UNANNOTATED_IN_DOG | TRUE_ABSENCE_OR_UNANNOTATED_IN_DOG | TRUE_ABSENCE_OR_UNANNOTATED_IN_DOG | Q99935 |  | ENSG00000171199 |  | Successful Compara and NCBI/HCOP negatives; annotation omission remains possible, not evolutionary loss |
| PROL1 | TRUE_ABSENCE_OR_UNANNOTATED_IN_DOG | TRUE_ABSENCE_OR_UNANNOTATED_IN_DOG | TRUE_ABSENCE_OR_UNANNOTATED_IN_DOG | Q99935 |  | ENSG00000171199 |  | Successful Compara and NCBI/HCOP negatives; annotation omission remains possible, not evolutionary loss |
| LACRT | TIER2_NCBI_OR_HCOP_ORTHOLOG | TIER2_NCBI_OR_HCOP_ORTHOLOG | TIER2_NCBI_OR_HCOP_ORTHOLOG | Q9GZZ8 |  | ENSG00000135413 |  | Official gene-level orthology assertion with taxon9615 verification; targets are aligned JSON records |
| PIP | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | P12273 | A0A8I3PBW1 | ENSG00000159763 | ENSCAFG00845017820 | Official gene-level orthology assertion with taxon9615 verification; targets are aligned JSON records |
| SCGB2A1 | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | O75556 | A0A8I3NC85 | ENSG00000124939 | ENSCAFG00845010032 | Official gene-level orthology assertion with taxon9615 verification; targets are aligned JSON records |
| S100A8 | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | P05109 | A0A8I3MKE4 | ENSG00000143546 | ENSCAFG00845002217 | Official gene-level orthology assertion with taxon9615 verification; targets are aligned JSON records |
| S100A9 | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | P06702 | A0A8I3MLA2 | ENSG00000163220 | ENSCAFG00845002276 | Official gene-level orthology assertion with taxon9615 verification; targets are aligned JSON records |
| S100A12 | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | P80511 | A0A8I3N1I2 | ENSG00000163221 | ENSCAFG00845002254 | Official gene-level orthology assertion with taxon9615 verification; targets are aligned JSON records |
| MMP9 | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | P14780 | O18733 | ENSG00000100985 | ENSCAFG00845017615 | Official gene-level orthology assertion with taxon9615 verification; targets are aligned JSON records |
| HSPB1 | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | P04792 | P42929 | ENSG00000106211 | ENSCAFG00845004436 | Official gene-level orthology assertion with taxon9615 verification; targets are aligned JSON records |
| KRT1 | TIER2_NCBI_OR_HCOP_ORTHOLOG | TIER2_NCBI_OR_HCOP_ORTHOLOG | TIER2_NCBI_OR_HCOP_ORTHOLOG | P04264 | Q6EIY9 | ENSG00000167768 | ENSCAFG00000007322 | Official gene-level orthology assertion with taxon9615 verification; targets are aligned JSON records |
| KRT5 | TIER2_NCBI_OR_HCOP_ORTHOLOG | TIER2_NCBI_OR_HCOP_ORTHOLOG | TIER2_NCBI_OR_HCOP_ORTHOLOG | P13647 |  | ENSG00000186081 |  | Official gene-level orthology assertion with taxon9615 verification; targets are aligned JSON records |
| ANXA1 | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | P04083 | A0A8I3M9P4 | ENSG00000135046 | ENSCAFG00845000040 | Official gene-level orthology assertion with taxon9615 verification; targets are aligned JSON records |
| ALB | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | P02768 | P49822 | ENSG00000163631 | ENSCAFG00845005754 | Official gene-level orthology assertion with taxon9615 verification; targets are aligned JSON records |
| TF | TIER2_NCBI_OR_HCOP_ORTHOLOG | TIER2_NCBI_OR_HCOP_ORTHOLOG | TIER2_NCBI_OR_HCOP_ORTHOLOG | P02787 |  | ENSG00000091513 | ENSCAFG00000006540 | Official gene-level orthology assertion with taxon9615 verification; targets are aligned JSON records |
| IGHG | IG_MULTILOCUS | IG_MULTILOCUS | IG_MULTILOCUS |  |  |  |  | No single-locus transferable gene asserted |
| C3 | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | P01024 | A0A8I3NQA0 | ENSG00000125730 | ENSCAFG00845010104 | Official gene-level orthology assertion with taxon9615 verification; targets are aligned JSON records |
| SERPINA1 | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | TIER1_ENSEMBL_COMPARA | P01009 | A0A8I3MPS2 | ENSG00000197249 | ENSCAFG00845002999 | Official gene-level orthology assertion with taxon9615 verification; targets are aligned JSON records |

## 完整性与历史冻结

外置盘逐文件只读不可可靠强制；本次唯一完整性冻结依据为manifests/gate0_6_sha256.json，覆盖当前data/raw与data/processed全部科学资产，忽略AppleDouble。历史gate0_5_sha256.json保持原状，逐项校验原路径原字节；不以快照替代文件变更，不回写历史清单。

## 验收与停止

验收命令：python -m pytest -v -W error。结果以父进程最终日志为准；本报告不把尚未运行的测试写成通过。保持暂停，等待用户确认，不启动Gate1。

当前冻结文件数：8465

## 最终验收实测

`pytest -v -W error`：39 passed、1 failed、0 warnings。唯一失败为已解析非Ig的四tier归类完整性；572条中567条完成归类，5条保留UNRESOLVED_ID_BRIDGE。未删除或放宽失败测试。Gate0.6清单8465文件及Gate0.5历史原文件SHA256均校验通过。完整日志：manifests/pytest_gate0_6.log。

原144项按初始工程病因标记A92/B34/C11/D7；A类中残留的正交证据断链不能被解释为已证实无正交或源ID仍未识别，5个已解析未分层案件单独保留在final_unresolved_evidence.json。
