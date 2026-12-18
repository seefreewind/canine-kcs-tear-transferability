# Gate 1 分层整合审计

Gate0.6按用户明确授权Conditional Go进入Gate1；原历史产物与清单均保留。5项UNRESOLVED_ID_BRIDGE豁免仍排除严格配对。

## 结论与边界

Gate1工程可验收；对进入完整Gate2（RWR、CS-BTI与表位分析）的建议为No-Go。犬具名蛋白与人亚型可评估重叠极小，方向证据不足，背景敏感的重叠富集不能代替方向可迁移性或预测模型验证。未启动Gate2。

## 设计与背景

| cohort_id | doi_or_accession | inclusion_status | species | layer | disease_subtype | n_cases | n_controls | sampling_method | platform | normalization_basis | contrast_standardized | source_path | source_sha256 | extracted_protein_count | independence_group | notes | parent_study_id | shared_control_group | related_cohorts_json | shared_control_caveat | reporting_scope | reporting_scope_evidence | subtype_group | source_row_count | unique_source_unit_count | raw_up_count | raw_down_count | raw_baseline_count | background_caveat |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Winiarczyk2015_baseline | 10.1371/journal.pone.0144242 | INCLUDE_READY | Canis lupus familiaris | L1_Baseline | Canine-Baseline | 0 | 6 | Schirmer strip | 1DE-MALDI-TOF-MS/MS | identification_only | Healthy baseline detection | data/raw/pmc_papers/PMC4689550_ncbi.xml | 91bbb8563d507c0a7fc5bdf8ab73d70a26f51a3554fc6e5118b3e24a1cd3ceb6 | 125 | 10.1371/journal.pone.0144242 | Raw source accession species heterogeneous; preserve raw IDs, mapping must check species. No disease comparison. | 10.1371/journal.pone.0144242 | 10.1371/journal.pone.0144242:healthy_controls | ["Winiarczyk2015_baseline"] | Common source study; shared healthy control denominator within disease subgroups where reported; CsA repeats original KCS dogs, not independent healthy controls | baseline | Identification-only detected proteins | Canine-Baseline | 125 | 125 | 0 | 0 | 125 | Observed/reported proteins only; neither recovered tables nor selected subsets establish a complete assay detection universe |
| Ritchoo2022_baseline | 10.1186/s12917-022-03543-7 | INCLUDE_READY | Canis lupus familiaris | L1_Baseline | Canine-Baseline | 0 | 16 | Schirmer strip / capillary / sponge | 2DE-LC-MS/MS | relative_abundance | Healthy baseline detection | data/raw/pmc_papers/PMC9768899_ncbi.xml | bd8b53f83199871bbddd1a7afdcce7e985148a74f5960258e103b86ee36227e1 | 14 | 10.1186/s12917-022-03543-7 | 16 healthy dogs; pools of four. Identification table of selected method-sensitive spots, not full-spectrum background. | 10.1186/s12917-022-03543-7 | 10.1186/s12917-022-03543-7:healthy_controls | ["Ritchoo2022_baseline"] | Common source study; shared healthy control denominator within disease subgroups where reported; CsA repeats original KCS dogs, not independent healthy controls | baseline | Selected method-sensitive healthy tear spots; incomplete detection background | Canine-Baseline | 14 | 11 | 0 | 0 | 14 | Observed/reported proteins only; neither recovered tables nor selected subsets establish a complete assay detection universe |
| Sussadee2021_KCS | 10.14202/vetworld.2021.1711-1717 | INCLUDE_READY | Canis lupus familiaris | L2_Canine_Disease | Canine-KCS | 13 | 15 | Schirmer strip | 2DE-MS (instrument not specified) | relative_abundance | Disease vs. Healthy Control | data/raw/pmc_papers/PMC8304416_ncbi.xml | c827e73bc3ef30c1627ff559f2703818223763163eb219a7a4e2c9c02e917aa9 | 12 | 10.14202/vetworld.2021.1711-1717 | Group-pooled tears; triplicate gels are technical repeats. Spot rows retained, duplicated protein names are distinct numbered source spots. CsA table compares treatment to healthy, NOT Post-CsA vs Pre-CsA; no paired treatment FC reconstructed. | 10.14202/vetworld.2021.1711-1717 | 10.14202/vetworld.2021.1711-1717:healthy_controls | ["Sussadee2021_KCS", "Sussadee2021_CsA"] | Common source study; shared healthy control denominator within disease subgroups where reported; CsA repeats original KCS dogs, not independent healthy controls | discovery_bidirectional | Reported differential 2DE spots include both disease UP and DOWN; spot conflicts retained | Canine-KCS | 12 | 5 | 6 | 6 | 0 | Observed/reported proteins only; neither recovered tables nor selected subsets establish a complete assay detection universe |
| MGD2023_LFQ | 10.3390/ijms242015115 | INCLUDE_READY | Homo sapiens | L3_Human_DED | Human-EDE/MGD | 10 | 11 | Schirmer strip | LC-MS/MS-LFQ | relative_abundance | Disease vs. Healthy Control | data/raw/pmc_papers/PMC10606780_ncbi.xml | 591c9d83599e43819a0bb0cb833879a0c75216246921a522dc67c481428559ad | 88 | 10.3390/ijms242015115 | Selected differential protein list; Table 3 sample counts, methods 4.2/4.3. Ratios are MGD/control, not log2FC. | 10.3390/ijms242015115 | 10.3390/ijms242015115:healthy_controls | ["MGD2023_LFQ"] | Common source study; shared healthy control denominator within disease subgroups where reported; CsA repeats original KCS dogs, not independent healthy controls | discovery_bidirectional | Recovered differential protein table reports both disease UP and DOWN | B | 88 | 88 | 58 | 30 | 0 | Observed/reported proteins only; neither recovered tables nor selected subsets establish a complete assay detection universe |
| Soria2017_DE | 10.1038/s41598-017-17536-2 | INCLUDE_READY | Homo sapiens | L3_Human_DED | Human-ADDE/SS-DED | 7 | 18 | capillary | LC-MS/MS-LFQ | relative_abundance | Disease vs. Healthy Control | data/raw/pmc_papers/PMC5727318_ncbi.xml | 93f94d792ebd0f183efaca78834782075e40350758ad7d5f4aad4fd3121e6cba | 17 | 10.1038/s41598-017-17536-2 | Only explicit disease/control highest-lowest pairs included. FOLD (highest/lowest) omitted from standardized ratio field; q value is omnibus across three groups, not a pairwise contrast p value. ADDE defined by Schirmer ≤5mm; shared controls and independence_group prevent double counting. | 10.1038/s41598-017-17536-2 | 10.1038/s41598-017-17536-2:healthy_controls | ["Soria2017_DE", "Soria2017_MGD"] | Common source study; shared healthy control denominator within disease subgroups where reported; CsA repeats original KCS dogs, not independent healthy controls | discovery_bidirectional | Explicit disease/control highest-lowest pairs include both directions; incomplete selected contrast list | A | 17 | 17 | 6 | 11 | 0 | Observed/reported proteins only; neither recovered tables nor selected subsets establish a complete assay detection universe |
| Soria2017_MGD | 10.1038/s41598-017-17536-2 | INCLUDE_READY | Homo sapiens | L3_Human_DED | Human-EDE/MGD | 12 | 18 | capillary | LC-MS/MS-LFQ | relative_abundance | Disease vs. Healthy Control | data/raw/pmc_papers/PMC5727318_ncbi.xml | 93f94d792ebd0f183efaca78834782075e40350758ad7d5f4aad4fd3121e6cba | 3 | 10.1038/s41598-017-17536-2 | Only explicit disease/control highest-lowest pairs included. FOLD (highest/lowest) omitted from standardized ratio field; q value is omnibus across three groups, not a pairwise contrast p value. ADDE defined by Schirmer ≤5mm; shared controls and independence_group prevent double counting. | 10.1038/s41598-017-17536-2 | 10.1038/s41598-017-17536-2:healthy_controls | ["Soria2017_DE", "Soria2017_MGD"] | Common source study; shared healthy control denominator within disease subgroups where reported; CsA repeats original KCS dogs, not independent healthy controls | discovery_directional | Only three explicit MGD/control UP highest-lowest pairs recovered; no DOWN contrast coverage | B | 3 | 3 | 3 | 0 | 0 | Observed/reported proteins only; neither recovered tables nor selected subsets establish a complete assay detection universe |
| Perumal2016_DRYaq | 10.1038/srep29629 | INCLUDE_READY | Homo sapiens | L3_Human_DED | Human-ADDE/SS-DED | 20 | 20 | Schirmer strip | LC-MS/MS-LFQ + targeted AIMS | relative_abundance | Disease vs. Healthy Control | data/raw/pmc_papers/PMC4951640_ncbi.xml | a7f0584a870527fb2cc77a5f64b18a90f6f50292aee6c94d6c020cbcf1e597c4 | 11 | 10.1038/srep29629 | Table 3: each group 10 male +10 female. Equal 2.5µg/person pooled to50µg, technical triplicates. Only explicitly reported significant directions extracted; non-significance is not recoded UNCHANGED. Source p=0.0000 retained as printed, not exact zero. Targeted verification subset, not full background. | 10.1038/srep29629 | 10.1038/srep29629:healthy_controls | ["Perumal2016_DRYaq", "Perumal2016_DRYlip", "Perumal2016_DRYaqlip"] | Common source study; shared healthy control denominator within disease subgroups where reported; CsA repeats original KCS dogs, not independent healthy controls | targeted | Targeted AIMS verification subset; significant directions only | A | 11 | 11 | 6 | 5 | 0 | Observed/reported proteins only; neither recovered tables nor selected subsets establish a complete assay detection universe |
| Perumal2016_DRYlip | 10.1038/srep29629 | INCLUDE_READY | Homo sapiens | L3_Human_DED | Human-EDE/MGD | 20 | 20 | Schirmer strip | LC-MS/MS-LFQ + targeted AIMS | relative_abundance | Disease vs. Healthy Control | data/raw/pmc_papers/PMC4951640_ncbi.xml | a7f0584a870527fb2cc77a5f64b18a90f6f50292aee6c94d6c020cbcf1e597c4 | 5 | 10.1038/srep29629 | Table 3: each group 10 male +10 female. Equal 2.5µg/person pooled to50µg, technical triplicates. Only explicitly reported significant directions extracted; non-significance is not recoded UNCHANGED. Source p=0.0000 retained as printed, not exact zero. Targeted verification subset, not full background. | 10.1038/srep29629 | 10.1038/srep29629:healthy_controls | ["Perumal2016_DRYaq", "Perumal2016_DRYlip", "Perumal2016_DRYaqlip"] | Common source study; shared healthy control denominator within disease subgroups where reported; CsA repeats original KCS dogs, not independent healthy controls | targeted | Targeted AIMS verification subset; significant directions only | B | 5 | 5 | 2 | 3 | 0 | Observed/reported proteins only; neither recovered tables nor selected subsets establish a complete assay detection universe |
| Perumal2016_DRYaqlip | 10.1038/srep29629 | INCLUDE_READY | Homo sapiens | L3_Human_DED | Human-Mixed-DED | 20 | 20 | Schirmer strip | LC-MS/MS-LFQ + targeted AIMS | relative_abundance | Disease vs. Healthy Control | data/raw/pmc_papers/PMC4951640_ncbi.xml | a7f0584a870527fb2cc77a5f64b18a90f6f50292aee6c94d6c020cbcf1e597c4 | 13 | 10.1038/srep29629 | Table 3: each group 10 male +10 female. Equal 2.5µg/person pooled to50µg, technical triplicates. Only explicitly reported significant directions extracted; non-significance is not recoded UNCHANGED. Source p=0.0000 retained as printed, not exact zero. Targeted verification subset, not full background. | 10.1038/srep29629 | 10.1038/srep29629:healthy_controls | ["Perumal2016_DRYaq", "Perumal2016_DRYlip", "Perumal2016_DRYaqlip"] | Common source study; shared healthy control denominator within disease subgroups where reported; CsA repeats original KCS dogs, not independent healthy controls | targeted | Targeted AIMS verification subset; significant directions only | C | 13 | 13 | 7 | 6 | 0 | Observed/reported proteins only; neither recovered tables nor selected subsets establish a complete assay detection universe |
| pSS2017_tears | 10.1186/s13075-017-1228-x | INCLUDE_READY | Homo sapiens | L3_Human_DED | Human-ADDE/SS-DED | 11 | 11 | Schirmer strip | LC-MS/MS-DDA (Q Exactive) | relative_abundance (MS2 TIC) | Disease vs. Healthy Control | data/raw/pmc_papers/PMC5264463_ncbi.xml | a4286754fef9800258bac9fb23abcc6970924c8d5d3c3cd1abaecabd3d5b6cd6 | 5 | 10.1186/s13075-017-1228-x | Top five tear proteins only; full 197-protein list is Table S3. Methods/results state 11 tear cases +11 tear controls. Do not substitute saliva n20/n32 or EV-pooled n11/n5. | 10.1186/s13075-017-1228-x | 10.1186/s13075-017-1228-x:healthy_controls | ["pSS2017_tears"] | Common source study; shared healthy control denominator within disease subgroups where reported; CsA repeats original KCS dogs, not independent healthy controls | discovery_directional | Only five highest-UP tear proteins curated; full TableS3 unavailable | A | 5 | 5 | 5 | 0 | 0 | Observed/reported proteins only; neither recovered tables nor selected subsets establish a complete assay detection universe |
| GVHD2020_TableS3 | 10.1186/s12014-020-09307-5 | INCLUDE_READY | Homo sapiens | L3_Human_DED | Human-Mixed-DED | 10 | 6 | eye flush | LC-MS/MS-LFQ (LTQ Orbitrap Velos) | relative_abundance (log2 transformed) | Disease vs. Healthy Control | data/raw/supplements_v2/10_1186_s12014_020_09307_5/12014_2020_9307_MOESM3_ESM.xlsx | ddbe649d8c038ed30ee036d23372251881766a382255c316f981dc1645b90c57 | 71 | 10.1186/s12014-020-09307-5 | Severe dry eye related to chronic ocular GVHD; retained in GVHD stratum, not assumed pure ADDE. Directions from published mean log2 abundances; no FC reconstructed. Only source nominal p<0.05 rows; CON__-leading contaminant groups excluded. Distinct controls6; cases10 from methods. | 10.1186/s12014-020-09307-5 | 10.1186/s12014-020-09307-5:healthy_controls | ["GVHD2020_TableS3"] | Common source study; shared healthy control denominator within disease subgroups where reported; CsA repeats original KCS dogs, not independent healthy controls | discovery_bidirectional | Complete recovered nominal-significant source rows include both directions; explicit contaminants excluded | C | 71 | 71 | 42 | 29 | 0 | Observed/reported proteins only; neither recovered tables nor selected subsets establish a complete assay detection universe |
| Yogo2026_KCS_direction | 10.3390/ani16020160 | INCLUDE_READY | Canis lupus familiaris | L2_Canine_Disease | Canine-KCS | 7 | 5 | Schirmer strip | 2DE-MALDI-TOF-MS | relative_abundance (normalized spot volumes) | Disease vs. Healthy Control | data/raw/pmc_papers/PMC12837657_ncbi.xml | 5472b20e15a409bd416639fc35184492c311d970bde589dd576d6608dead8d93 | 3 | 10.3390/ani16020160 | Qualitative direction only from Results3.3 and3.5, linked to Table3 identification IDs. Methods2.3 normalizedspotvolumes; no per-proteinFC or p values reported. Do not apply identification Mascot p<0.05 to differential expression. Canf1/LYZ have no unambiguous named disease direction and are omitted. Whole protein concentration30.7±13.5vs11.5±1.8mg/mL, MWU p<0.032 (Results3.1), not protein-specific; estimated totalflux0.64 is descriptive with no test. | 10.3390/ani16020160 | 10.3390/ani16020160:healthy_controls | ["Yogo2026_KCS_direction"] | Common source study; shared healthy control denominator within disease subgroups where reported; CsA repeats original KCS dogs, not independent healthy controls | discovery_directional | Only three named qualitative UP disease directions unambiguously recoverable | Canine-KCS | 3 | 3 | 3 | 0 | 0 | Observed/reported proteins only; neither recovered tables nor selected subsets establish a complete assay detection universe |
| Sussadee2021_CsA | 10.14202/vetworld.2021.1711-1717 | INCLUDE_READY | Canis lupus familiaris | L2_Canine_Disease | Canine-CsA | 10 | 13 | Schirmer strip | 2DE-MS (instrument not specified) | relative_abundance | Post-CsA vs. Pre-CsA/KCS | data/raw/pmc_papers/PMC8304416_ncbi.xml | c827e73bc3ef30c1627ff559f2703818223763163eb219a7a4e2c9c02e917aa9 | 2 | 10.14202/vetworld.2021.1711-1717 | Methods: G3=10of13G2KCS dogs; 2%CsA twice daily45days. Group-pooled source comparison; no individual paired protein measurements. Results explicitly HSPB1 higher inKCS thanCsA, S100A12 onlyKCS/absentCsA. No globalANOVA p reused as pairwise treatmentp. LYZ and keratins not inferred. Same independence_group as KCS cohort; cannot count as a new independent KCS study. Group/time/technical-pool confounding precludes causal pharmacodynamic effect estimation. | 10.14202/vetworld.2021.1711-1717 |  | ["Sussadee2021_KCS", "Sussadee2021_CsA"] | Common source study; shared healthy control denominator within disease subgroups where reported; CsA repeats original KCS dogs, not independent healthy controls | discovery_directional | Two explicitly named DOWN treatment-associated markers; no complete bidirectional treatment table | Canine-CsA | 2 | 2 | 0 | 2 | 0 | Observed/reported proteins only; neither recovered tables nor selected subsets establish a complete assay detection universe |
| Winiarczyk2020_diabetes | 10.3390/ani10122416 | INCLUDE_READY | Canis lupus familiaris | L2_Canine_Disease | Canine-NonKCS-Control | 15 | 13 | Schirmer strip | 2DE-MALDI-TOF-MS | relative_abundance (normalized spot volume) | Disease vs. Healthy Control | data/raw/pmc_papers/PMC7766195_ncbi.xml | 95e7227cb5744ea4265b1ec70bc51fbcc3afe7e3225ae91fd01a17193a4a9840 | 9 | 10.3390/ani10122416 | NonKCS diabetic dogs; ocular pathology excluded. SourceTable2 explicitly Rt=groupmeans relative spotvolume with healthycontrol denominator. RawcrossspeciesMASCOT IDs and annotationprovenance preserved; do notforce to caninetaxon. Methods erroneous total43dogs conflicts with final15+13; final analyzed samplecounts reproduced from Results. | 10.3390/ani10122416 | 10.3390/ani10122416:healthy_controls | ["Winiarczyk2020_diabetes"] | Common source study; shared healthy control denominator within disease subgroups where reported; CsA repeats original KCS dogs, not independent healthy controls | discovery_bidirectional | Complete reported differential nine-spot diabetes table includes both directions | Canine-NonKCS-Control | 9 | 9 | 1 | 8 | 0 | Observed/reported proteins only; neither recovered tables nor selected subsets establish a complete assay detection universe |
| Winiarczyk2025_sex_baseline | 10.3390/ani15070904 | INCLUDE_READY | Canis lupus familiaris | L1_Baseline | Canine-Baseline | 0 | 22 | Schirmer strip | 2DE-MALDI-TOF-MS | relative_abundance | Healthy baseline detection | data/raw/pmc_papers/PMC11987917_ncbi.xml | c6a879d9fa727fddd7df033f5ba819780a34aff03e646c319f18b3cddea8d41f | 8 | 10.3390/ani15070904 | 22healthy dogs11male11female; healthysexcomparison. Only8selecteddifferentialspots usedasbaselinedetections. No healthy male/female contrast repurposed as disease. | 10.3390/ani15070904 | 10.3390/ani15070904:healthy_controls | ["Winiarczyk2025_sex_baseline"] | Common source study; shared healthy control denominator within disease subgroups where reported; CsA repeats original KCS dogs, not independent healthy controls | baseline | Eight selected healthy sex-associated spots treated only as baseline detections | Canine-Baseline | 8 | 8 | 0 | 0 | 8 | Observed/reported proteins only; neither recovered tables nor selected subsets establish a complete assay detection universe |
| Jung2017_TF_MRM | 10.1038/s41598-017-13817-y | INCLUDE_READY | Homo sapiens | L3_Human_DED | Human-Mixed-DED | 17 | 17 | polyester wick at lower tear meniscus | targeted LC-MRM (Agilent6490) | relative_abundance (beta-galactose peptide normalized) | Disease vs. Healthy Control | data/raw/pmc_papers/PMC5645331_ncbi.xml | 415446705133f75e03f56ebcbc2c0f56ca8ab3159c9c20b7769f51d70a94d435 | 3 | 10.1038/s41598-017-13817-y | MRMassay validation17DEDvs17control fromTable1; no substitute5vs5discoverycounts. Only3UpinTFrows included; allLFacrimalglandfluidrows excluded. Polyesterwick isnotSchirmer/capillary. Relativepeptideareas normalizedtobeta-galactose peptide perMethods. Sourceprintedp0.00retainedasrounded,notexactzero. | 10.1038/s41598-017-13817-y | 10.1038/s41598-017-13817-y:healthy_controls | ["Jung2017_TF_MRM"] | Common source study; shared healthy control denominator within disease subgroups where reported; CsA repeats original KCS dogs, not independent healthy controls | targeted | Three lacrimal tear-fluid MRM validation targets; gland fluid excluded | C | 3 | 3 | 3 | 0 | 0 | Observed/reported proteins only; neither recovered tables nor selected subsets establish a complete assay detection universe |
| pSS2019_tears_selected | 10.1186/s13075-019-1961-4 | INCLUDE_READY | Homo sapiens | L3_Human_DED | Human-ADDE/SS-DED | 10 | 10 | Schirmer strip | LC-MS/MS-DDA (Q Exactive) | relative_abundance (spectral counts) | Disease vs. Healthy Control | data/raw/supplements_v2/10_1186_s13075_019_1961_4/13075_2019_1961_MOESM5_ESM.pdf | a40de703be82b0eea625ff13637837a4b0e488819ac8662d974ae9af00289d9d | 238 | 10.1186/s13075-019-1961-4 | CompleteTableS2 healthycomparison; n10pSS/n10healthy fromfullResults. HeaderGeneName actuallyUniProtentrynames (_HUMAN): rawproteinIDretained,gene_symbolleftblank. ParentMinerUflashfailurethenPyMuPDFfallback MD+structuredtablealignedperpage. AllsourceSCpSS>SCcontrolverified. SourcePinequalitiesretained,noFC/pseudocountcomputed. ExcludeTableS1nonSSsicca comparison. Table4salivafootnotetyporesolvedbyS2tearlabelandfullResults. | 10.1186/s13075-019-1961-4 | 10.1186/s13075-019-1961-4:healthy_controls | ["pSS2019_tears_selected"] | Common source study; shared healthy control denominator within disease subgroups where reported; CsA repeats original KCS dogs, not independent healthy controls | discovery_directional | Complete recovered TableS2 is an UP-only reported list; absence of DOWN is reporting-limited | A | 238 | 238 | 238 | 0 | 0 | Observed/reported proteins only; neither recovered tables nor selected subsets establish a complete assay detection universe |

背景仅为所选公开表实测报告并集，不是全泪液检测组。单向和靶向列表的缺失均为未评估/未报告；不当成无差异。Perumal/Soria以父研究合并，共享对照不重复计票。跨平台不合并原始效应量。

## 人类核心集合

| subtype_group | scope_analysis | ortholog_key | human_gene_symbol | consensus_direction | consensus_status | directional_core | n_up | n_down | n_parent_conflict | n_reported | n_parent | DCI | conflict_penalized_DCI | n_child_cohorts_up | n_child_cohorts_down | n_child_cohorts_conflict | n_child_cohorts_reported | parent_up_ids_json | parent_down_ids_json | parent_conflict_ids_json | child_cohort_ids_json | eligible_parent_study_count | independence_unit | DCI_definition |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | all_scopes | ACO2 | ACO2 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s13075-017-1228-x", "10.1186/s13075-019-1961-4"] | [] | [] | ["pSS2017_tears", "pSS2019_tears_selected"] | 4 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| A | all_scopes | LMO7 | LMO7 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s13075-017-1228-x", "10.1186/s13075-019-1961-4"] | [] | [] | ["pSS2017_tears", "pSS2019_tears_selected"] | 4 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| A | all_scopes | S100A8 | S100A8 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1038/s41598-017-17536-2", "10.1038/srep29629"] | [] | [] | ["Perumal2016_DRYaq", "Soria2017_DE"] | 4 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| A | all_scopes | S100A9 | S100A9 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1038/srep29629", "10.1186/s13075-019-1961-4"] | [] | [] | ["Perumal2016_DRYaq", "pSS2019_tears_selected"] | 4 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| A | all_scopes | SCGB2A1 | SCGB2A1 | DOWN | CONSISTENT_DOWN | True | 0 | 2 | 0 | 2 | 2 | -1 | -1 | 0 | 2 | 0 | 2 | [] | ["10.1038/s41598-017-17536-2", "10.1038/srep29629"] | [] | ["Perumal2016_DRYaq", "Soria2017_DE"] | 4 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| C | all_scopes | DMBT1 | DMBT1 | DOWN | CONSISTENT_DOWN | True | 0 | 2 | 0 | 2 | 2 | -1 | -1 | 0 | 2 | 0 | 2 | [] | ["10.1038/srep29629", "10.1186/s12014-020-09307-5"] | [] | ["GVHD2020_TableS3", "Perumal2016_DRYaqlip"] | 3 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| C | all_scopes | S100A9 | S100A9 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1038/srep29629", "10.1186/s12014-020-09307-5"] | [] | [] | ["GVHD2020_TableS3", "Perumal2016_DRYaqlip"] | 3 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| C | all_scopes | TF | TF | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1038/srep29629", "10.1186/s12014-020-09307-5"] | [] | [] | ["GVHD2020_TableS3", "Perumal2016_DRYaqlip"] | 3 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | ACO2 | ACO2 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s13075-017-1228-x", "10.1186/s13075-019-1961-4"] | [] | [] | ["pSS2017_tears", "pSS2019_tears_selected"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | ANXA1 | ANXA1 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1038/s41598-017-17536-2", "10.1186/s12014-020-09307-5"] | [] | [] | ["GVHD2020_TableS3", "Soria2017_MGD"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | ATP6V1E1 | ATP6V1E1 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s13075-019-1961-4", "10.3390/ijms242015115"] | [] | [] | ["MGD2023_LFQ", "pSS2019_tears_selected"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | C3 | C3 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1038/s41598-017-17536-2", "10.1186/s12014-020-09307-5"] | [] | [] | ["GVHD2020_TableS3", "Soria2017_DE"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | CBR1 | CBR1 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s12014-020-09307-5", "10.3390/ijms242015115"] | [] | [] | ["GVHD2020_TableS3", "MGD2023_LFQ"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | CCT6A | CCT6A | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s13075-019-1961-4", "10.3390/ijms242015115"] | [] | [] | ["MGD2023_LFQ", "pSS2019_tears_selected"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | CCT8 | CCT8 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s13075-019-1961-4", "10.3390/ijms242015115"] | [] | [] | ["MGD2023_LFQ", "pSS2019_tears_selected"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | CFL1 | CFL1 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s12014-020-09307-5", "10.3390/ijms242015115"] | [] | [] | ["GVHD2020_TableS3", "MGD2023_LFQ"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | CORO1B | CORO1B | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s13075-019-1961-4", "10.3390/ijms242015115"] | [] | [] | ["MGD2023_LFQ", "pSS2019_tears_selected"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | DCTN1 | DCTN1 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s13075-019-1961-4", "10.3390/ijms242015115"] | [] | [] | ["MGD2023_LFQ", "pSS2019_tears_selected"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | DMBT1 | DMBT1 | DOWN | CONSISTENT_DOWN | True | 0 | 2 | 0 | 2 | 2 | -1 | -1 | 0 | 3 | 0 | 3 | [] | ["10.1038/srep29629", "10.1186/s12014-020-09307-5"] | [] | ["GVHD2020_TableS3", "Perumal2016_DRYaq", "Perumal2016_DRYaqlip"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | HUWE1 | HUWE1 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s13075-019-1961-4", "10.3390/ijms242015115"] | [] | [] | ["MGD2023_LFQ", "pSS2019_tears_selected"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | LACRT | LACRT | DOWN | CONSISTENT_DOWN | True | 0 | 2 | 0 | 2 | 2 | -1 | -1 | 0 | 2 | 0 | 2 | [] | ["10.1038/s41598-017-17536-2", "10.1038/srep29629"] | [] | ["Perumal2016_DRYaqlip", "Soria2017_DE"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | LCN1 | LCN1 | DOWN | CONSISTENT_DOWN | True | 0 | 2 | 0 | 2 | 2 | -1 | -1 | 0 | 2 | 0 | 2 | [] | ["10.1038/s41598-017-17536-2", "10.1186/s12014-020-09307-5"] | [] | ["GVHD2020_TableS3", "Soria2017_DE"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | LGALS3BP | LGALS3BP | DOWN | CONSISTENT_DOWN | True | 0 | 2 | 0 | 2 | 2 | -1 | -1 | 0 | 2 | 0 | 2 | [] | ["10.1038/s41598-017-17536-2", "10.1186/s12014-020-09307-5"] | [] | ["GVHD2020_TableS3", "Soria2017_DE"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | LMO7 | LMO7 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s13075-017-1228-x", "10.1186/s13075-019-1961-4"] | [] | [] | ["pSS2017_tears", "pSS2019_tears_selected"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | MYH14 | MYH14 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s13075-019-1961-4", "10.3390/ijms242015115"] | [] | [] | ["MGD2023_LFQ", "pSS2019_tears_selected"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | NSF | NSF | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s13075-019-1961-4", "10.3390/ijms242015115"] | [] | [] | ["MGD2023_LFQ", "pSS2019_tears_selected"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | ORM1 | ORM1 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 3 | 0 | 0 | 3 | ["10.1038/s41598-017-17536-2", "10.1038/srep29629"] | [] | [] | ["Perumal2016_DRYaq", "Perumal2016_DRYaqlip", "Soria2017_MGD"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | PIGR | PIGR | DOWN | CONSISTENT_DOWN | True | 0 | 2 | 0 | 2 | 2 | -1 | -1 | 0 | 2 | 0 | 2 | [] | ["10.1186/s12014-020-09307-5", "10.3390/ijms242015115"] | [] | ["GVHD2020_TableS3", "MGD2023_LFQ"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | PIP | PIP | DOWN | CONSISTENT_DOWN | True | 0 | 2 | 0 | 2 | 2 | -1 | -1 | 0 | 2 | 0 | 2 | [] | ["10.1038/s41598-017-17536-2", "10.1186/s12014-020-09307-5"] | [] | ["GVHD2020_TableS3", "Soria2017_DE"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | PSMA1 | PSMA1 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s13075-019-1961-4", "10.3390/ijms242015115"] | [] | [] | ["MGD2023_LFQ", "pSS2019_tears_selected"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | PSMC5 | PSMC5 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s13075-019-1961-4", "10.3390/ijms242015115"] | [] | [] | ["MGD2023_LFQ", "pSS2019_tears_selected"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | PSMD5 | PSMD5 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s13075-019-1961-4", "10.3390/ijms242015115"] | [] | [] | ["MGD2023_LFQ", "pSS2019_tears_selected"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | S100A8 | S100A8 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 4 | 0 | 0 | 4 | ["10.1038/s41598-017-17536-2", "10.1038/srep29629"] | [] | [] | ["Perumal2016_DRYaq", "Perumal2016_DRYaqlip", "Perumal2016_DRYlip", "Soria2017_DE"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | S100A9 | S100A9 | UP | CONSISTENT_UP | True | 3 | 0 | 0 | 3 | 3 | 1 | 1 | 5 | 0 | 0 | 5 | ["10.1038/srep29629", "10.1186/s12014-020-09307-5", "10.1186/s13075-019-1961-4"] | [] | [] | ["GVHD2020_TableS3", "Perumal2016_DRYaq", "Perumal2016_DRYaqlip", "Perumal2016_DRYlip", "pSS2019_tears_selected"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | SCGB2A1 | SCGB2A1 | DOWN | CONSISTENT_DOWN | True | 0 | 2 | 0 | 2 | 2 | -1 | -1 | 0 | 3 | 0 | 3 | [] | ["10.1038/s41598-017-17536-2", "10.1038/srep29629"] | [] | ["Perumal2016_DRYaq", "Perumal2016_DRYaqlip", "Soria2017_DE"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | SHTN1 | SHTN1 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s13075-019-1961-4", "10.3390/ijms242015115"] | [] | [] | ["MGD2023_LFQ", "pSS2019_tears_selected"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | SPRR3 | SPRR3 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s12014-020-09307-5", "10.1186/s13075-019-1961-4"] | [] | [] | ["GVHD2020_TableS3", "pSS2019_tears_selected"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | TF | TF | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 3 | 0 | 0 | 3 | ["10.1038/srep29629", "10.1186/s12014-020-09307-5"] | [] | [] | ["GVHD2020_TableS3", "Perumal2016_DRYaq", "Perumal2016_DRYaqlip"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | UBA6 | UBA6 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s13075-019-1961-4", "10.3390/ijms242015115"] | [] | [] | ["MGD2023_LFQ", "pSS2019_tears_selected"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | UBA7 | UBA7 | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s13075-019-1961-4", "10.3390/ijms242015115"] | [] | [] | ["MGD2023_LFQ", "pSS2019_tears_selected"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | UBE2N | UBE2N | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s13075-019-1961-4", "10.3390/ijms242015115"] | [] | [] | ["MGD2023_LFQ", "pSS2019_tears_selected"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | VCP | VCP | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1038/s41598-017-13817-y", "10.1186/s13075-019-1961-4"] | [] | [] | ["Jung2017_TF_MRM", "pSS2019_tears_selected"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | VWA5A | VWA5A | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s13075-019-1961-4", "10.3390/ijms242015115"] | [] | [] | ["MGD2023_LFQ", "pSS2019_tears_selected"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |
| ALL | all_scopes | YWHAZ | YWHAZ | UP | CONSISTENT_UP | True | 2 | 0 | 0 | 2 | 2 | 1 | 1 | 2 | 0 | 0 | 2 | ["10.1186/s12014-020-09307-5", "10.3390/ijms242015115"] | [] | [] | ["GVHD2020_TableS3", "MGD2023_LFQ"] | 7 | DOI parent study; conflict parent contributes one conflict and no UP/DOWN vote | (n_up-n_down)/(n_up+n_down); parent discordant excluded from signed denominator; zero denominator NA; missing report is not unchanged |

## LOSO完整结果

| scope_analysis | subtype_group | left_out_parent_study_id | full_parent_study_count | remaining_parent_study_count | full_core_count | remaining_core_count | retained_core_count | lost_core_count | gained_core_count | core_jaccard | core_up_jaccard | core_down_jaccard | core_retention_fraction | n_direction_evaluable | direction_flip_count | direction_flip_fraction | n_not_reported_after_loso | direction_flip_genes_json | not_reported_after_loso_genes_json | status_changes_json | stability_caveat | empty_set_rule |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all_scopes | A | 10.1038/s41598-017-17536-2 | 4 | 3 | 5 | 3 | 3 | 2 | 0 | 0.6 | 0.75 | 0 | 0.6 | 244 | 0 | 0 | 10 | [] | ["APOD", "C3", "CP", "LACRT", "LCN1", "LGALS3BP", "ORM2", "PIP", "S100A6", "SCGB1D1"] | [{"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "APOD", "ortholog_key": "APOD"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "C3", "ortholog_key": "C3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CP", "ortholog_key": "CP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LACRT", "ortholog_key": "LACRT"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LCN1", "ortholog_key": "LCN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LGALS3BP", "ortholog_key": "LGALS3BP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ORM2", "ortholog_key": "ORM2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PIP", "ortholog_key": "PIP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "S100A6", "ortholog_key": "S100A6"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "S100A8", "ortholog_key": "S100A8"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SCGB1D1", "ortholog_key": "SCGB1D1"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "SCGB2A1", "ortholog_key": "SCGB2A1"}] | LOSO of reported direction evidence only; missing/uncurated protein is not unchanged | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| all_scopes | A | 10.1038/srep29629 | 4 | 3 | 5 | 2 | 2 | 3 | 0 | 0.4 | 0.5 | 0 | 0.4 | 248 | 0 | 0 | 6 | [] | ["DMBT1", "ENO1", "ORM1", "PEBP1", "TF", "ZG16B"] | [{"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DMBT1", "ortholog_key": "DMBT1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ENO1", "ortholog_key": "ENO1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ORM1", "ortholog_key": "ORM1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PEBP1", "ortholog_key": "PEBP1"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "S100A8", "ortholog_key": "S100A8"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "S100A9", "ortholog_key": "S100A9"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "SCGB2A1", "ortholog_key": "SCGB2A1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TF", "ortholog_key": "TF"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ZG16B", "ortholog_key": "ZG16B"}] | LOSO of reported direction evidence only; missing/uncurated protein is not unchanged | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| all_scopes | A | 10.1186/s13075-017-1228-x | 4 | 3 | 5 | 3 | 3 | 2 | 0 | 0.6 | 0.5 | 1 | 0.6 | 251 | 0 | 0 | 3 | [] | ["APEX1", "CPNE1", "PRDX3"] | [{"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "ACO2", "ortholog_key": "ACO2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "APEX1", "ortholog_key": "APEX1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CPNE1", "ortholog_key": "CPNE1"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "LMO7", "ortholog_key": "LMO7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PRDX3", "ortholog_key": "PRDX3"}] | LOSO of reported direction evidence only; missing/uncurated protein is not unchanged | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| all_scopes | A | 10.1186/s13075-019-1961-4 | 4 | 3 | 5 | 2 | 2 | 3 | 0 | 0.4 | 0.25 | 1 | 0.4 | 24 | 0 | 0 | 230 | [] | ["ACY1", "AHNAK", "AIMP1", "ALDH1L1", "ALDOC", "ANXA6", "ANXA9", "AP1B1", "AP2A2", "ARHGAP1", "ARL3", "ATP5F1A", "ATP6V1E1", "BAX", "BCAS1", "BDH2", "CASP7", "CAST", "CCDC6", "CCT4", "CCT5", "CCT6A", "CCT7", "CCT8", "CIRBP", "CNOT12", "COPA", "COPG1", "CORO1B", "CRABP2", "CTNNA1", "CYFIP1", "DARS1", "DCTN1", "DCTN2", "DDAH2", "DDX1", "DDX17", "DDX19A", "DDX39B", "DDX3X", "DDX6", "DERA", "DHX9", "DIAPH1", "DNM2", "DPYD", "DSG2", "DYNC1H1", "ECH1", "ECHS1", "EFHD2", "EHD1", "EIF2S3", "EIF3A", "EIF3C", "EIF3I", "EIF3L", "EML4", "ENSA", "EPB41L1", "EPPK1", "EPRS1", "EPS8L2", "ETF1", "EVPL", "FAM114A1", "FGA", "FLII", "FLNB", "GALK1", "GCN1", "GFPT1", "GLO1", "GLRX", "GNAO1", "GPD1L", "GPX1", "GSPT1", "HDDC2", "HDHD2", "HDLBP", "HINT1", "HK1", "HNRNPA1", "HNRNPA2B1", "HNRNPA3", "HNRNPF", "HNRNPM", "HNRNPU", "HP1BP3", "HPRT1", "HSP90B1", "HSPA4", "HSPA9", "HUWE1", "IFI16", "ILF2", "ILF3", "IMPA1", "IMPDH2", "IPO7", "IQGAP1", "JUP", "KARS1", "KHSRP", "KIF5B", "KYNU", "LASP1", "LDHB", "LMNA", "LRBA", "LRRC47", "LRRFIP1", "MAT2A", "MAT2B", "MDH2", "ME1", "MPI", "MTHFD1", "MVP", "MX1", "MYH14", "MYO6", "NECTIN4", "NEDD8", "NIBAN2", "NSF", "NT5C", "NT5C3A", "NUCLEOLIN", "NUDT5", "OPLAH", "OSBP", "OTUB1", "OXSR1", "PA2G4", "PAK2", "PARK7", "PDCD4", "PDIA4", "PFDN2", "PGM2", "PIN1", "PLEC", "PLIN3", "PLS1", "PNP", "PPL", "PPP1CB", "PRKDC", "PSMA1", "PSMC1", "PSMC2", "PSMC5", "PSMD11", "PSMD13", "PSMD14", "PSMD2", "PSMD3", "PSMD4", "PSMD5", "PYCARD", "QARS1", "RAB25", "RAB7A", "RARS1", "RCC1", "RPL11", "RPL13", "RPL18", "RPL6", "RPL7", "RPL7A", "RPLP2", "RPS13", "RPS14", "RPS6KA3", "RPS7", "RPS9", "RRBP1", "RTRAF", "RUVBL1", "S100P", "SCEL", "SEC22B", "SEC31A", "SERPINC1", "SERPING1", "SET", "SH2D4A", "SH3BGRL2", "SH3GLB2", "SHTN1", "SLC12A2", "SLK", "SNX2", "SORD", "SPRR3", "SPTAN1", "SPTBN1", "SYNCRIP", "TCP1", "TJP2", "TKFC", "TLN1", "TNFAIP2", "TPD52", "TPD52L2", "TRIM16", "TRIM29", "TRIP10", "TWF1", "UBA6", "UBA7", "UBE2N", "UGP2", "USO1", "VARS1", "VAT1", "VCP", "VPS13C", "VPS35", "VWA5A", "WASF2", "XDH", "XRCC5", "YBX1", "YWHAE", "ZNF185"] | [{"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "ACO2", "ortholog_key": "ACO2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ACY1", "ortholog_key": "ACY1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "AHNAK", "ortholog_key": "AHNAK"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "AIMP1", "ortholog_key": "AIMP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ALDH1L1", "ortholog_key": "ALDH1L1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ALDOC", "ortholog_key": "ALDOC"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ANXA6", "ortholog_key": "ANXA6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ANXA9", "ortholog_key": "ANXA9"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "AP1B1", "ortholog_key": "AP1B1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "AP2A2", "ortholog_key": "AP2A2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ARHGAP1", "ortholog_key": "ARHGAP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ARL3", "ortholog_key": "ARL3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ATP5F1A", "ortholog_key": "ATP5F1A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ATP6V1E1", "ortholog_key": "ATP6V1E1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "BAX", "ortholog_key": "BAX"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "BCAS1", "ortholog_key": "BCAS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "BDH2", "ortholog_key": "BDH2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CASP7", "ortholog_key": "CASP7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CAST", "ortholog_key": "CAST"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CCDC6", "ortholog_key": "CCDC6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CCT4", "ortholog_key": "CCT4"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CCT5", "ortholog_key": "CCT5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CCT6A", "ortholog_key": "CCT6A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CCT7", "ortholog_key": "CCT7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CCT8", "ortholog_key": "CCT8"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CIRBP", "ortholog_key": "CIRBP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CNOT12", "ortholog_key": "CNOT12"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "COPA", "ortholog_key": "COPA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "COPG1", "ortholog_key": "COPG1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CORO1B", "ortholog_key": "CORO1B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CRABP2", "ortholog_key": "CRABP2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CTNNA1", "ortholog_key": "CTNNA1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CYFIP1", "ortholog_key": "CYFIP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DARS1", "ortholog_key": "DARS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DCTN1", "ortholog_key": "DCTN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DCTN2", "ortholog_key": "DCTN2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDAH2", "ortholog_key": "DDAH2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDX1", "ortholog_key": "DDX1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDX17", "ortholog_key": "DDX17"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDX19A", "ortholog_key": "DDX19A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDX39B", "ortholog_key": "DDX39B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDX3X", "ortholog_key": "DDX3X"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDX6", "ortholog_key": "DDX6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DERA", "ortholog_key": "DERA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DHX9", "ortholog_key": "DHX9"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DIAPH1", "ortholog_key": "DIAPH1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DNM2", "ortholog_key": "DNM2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DPYD", "ortholog_key": "DPYD"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DSG2", "ortholog_key": "DSG2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DYNC1H1", "ortholog_key": "DYNC1H1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ECH1", "ortholog_key": "ECH1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ECHS1", "ortholog_key": "ECHS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EFHD2", "ortholog_key": "EFHD2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EHD1", "ortholog_key": "EHD1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EIF2S3", "ortholog_key": "EIF2S3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EIF3A", "ortholog_key": "EIF3A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EIF3C", "ortholog_key": "EIF3C"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EIF3I", "ortholog_key": "EIF3I"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EIF3L", "ortholog_key": "EIF3L"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EML4", "ortholog_key": "EML4"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ENSA", "ortholog_key": "ENSA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EPB41L1", "ortholog_key": "EPB41L1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EPPK1", "ortholog_key": "EPPK1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EPRS1", "ortholog_key": "EPRS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EPS8L2", "ortholog_key": "EPS8L2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ETF1", "ortholog_key": "ETF1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EVPL", "ortholog_key": "EVPL"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "FAM114A1", "ortholog_key": "FAM114A1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "FGA", "ortholog_key": "FGA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "FLII", "ortholog_key": "FLII"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "FLNB", "ortholog_key": "FLNB"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GALK1", "ortholog_key": "GALK1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GCN1", "ortholog_key": "GCN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GFPT1", "ortholog_key": "GFPT1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GLO1", "ortholog_key": "GLO1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GLRX", "ortholog_key": "GLRX"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GNAO1", "ortholog_key": "GNAO1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GPD1L", "ortholog_key": "GPD1L"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GPX1", "ortholog_key": "GPX1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GSPT1", "ortholog_key": "GSPT1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HDDC2", "ortholog_key": "HDDC2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HDHD2", "ortholog_key": "HDHD2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HDLBP", "ortholog_key": "HDLBP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HINT1", "ortholog_key": "HINT1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HK1", "ortholog_key": "HK1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HNRNPA1", "ortholog_key": "HNRNPA1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HNRNPA2B1", "ortholog_key": "HNRNPA2B1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HNRNPA3", "ortholog_key": "HNRNPA3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HNRNPF", "ortholog_key": "HNRNPF"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HNRNPM", "ortholog_key": "HNRNPM"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HNRNPU", "ortholog_key": "HNRNPU"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HP1BP3", "ortholog_key": "HP1BP3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HPRT1", "ortholog_key": "HPRT1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HSP90B1", "ortholog_key": "HSP90B1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HSPA4", "ortholog_key": "HSPA4"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HSPA9", "ortholog_key": "HSPA9"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HUWE1", "ortholog_key": "HUWE1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "IFI16", "ortholog_key": "IFI16"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ILF2", "ortholog_key": "ILF2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ILF3", "ortholog_key": "ILF3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "IMPA1", "ortholog_key": "IMPA1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "IMPDH2", "ortholog_key": "IMPDH2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "IPO7", "ortholog_key": "IPO7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "IQGAP1", "ortholog_key": "IQGAP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "JUP", "ortholog_key": "JUP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "KARS1", "ortholog_key": "KARS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "KHSRP", "ortholog_key": "KHSRP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "KIF5B", "ortholog_key": "KIF5B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "KYNU", "ortholog_key": "KYNU"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LASP1", "ortholog_key": "LASP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LDHB", "ortholog_key": "LDHB"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LMNA", "ortholog_key": "LMNA"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "LMO7", "ortholog_key": "LMO7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LRBA", "ortholog_key": "LRBA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LRRC47", "ortholog_key": "LRRC47"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LRRFIP1", "ortholog_key": "LRRFIP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MAT2A", "ortholog_key": "MAT2A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MAT2B", "ortholog_key": "MAT2B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MDH2", "ortholog_key": "MDH2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ME1", "ortholog_key": "ME1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MPI", "ortholog_key": "MPI"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MTHFD1", "ortholog_key": "MTHFD1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MVP", "ortholog_key": "MVP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MX1", "ortholog_key": "MX1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MYH14", "ortholog_key": "MYH14"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MYO6", "ortholog_key": "MYO6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NECTIN4", "ortholog_key": "NECTIN4"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NEDD8", "ortholog_key": "NEDD8"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NIBAN2", "ortholog_key": "NIBAN2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NSF", "ortholog_key": "NSF"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NT5C", "ortholog_key": "NT5C"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NT5C3A", "ortholog_key": "NT5C3A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NUCLEOLIN", "ortholog_key": "NUCLEOLIN"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NUDT5", "ortholog_key": "NUDT5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "OPLAH", "ortholog_key": "OPLAH"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "OSBP", "ortholog_key": "OSBP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "OTUB1", "ortholog_key": "OTUB1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "OXSR1", "ortholog_key": "OXSR1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PA2G4", "ortholog_key": "PA2G4"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PAK2", "ortholog_key": "PAK2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PARK7", "ortholog_key": "PARK7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PDCD4", "ortholog_key": "PDCD4"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PDIA4", "ortholog_key": "PDIA4"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PFDN2", "ortholog_key": "PFDN2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PGM2", "ortholog_key": "PGM2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PIN1", "ortholog_key": "PIN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PLEC", "ortholog_key": "PLEC"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PLIN3", "ortholog_key": "PLIN3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PLS1", "ortholog_key": "PLS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PNP", "ortholog_key": "PNP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PPL", "ortholog_key": "PPL"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PPP1CB", "ortholog_key": "PPP1CB"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PRKDC", "ortholog_key": "PRKDC"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMA1", "ortholog_key": "PSMA1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMC1", "ortholog_key": "PSMC1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMC2", "ortholog_key": "PSMC2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMC5", "ortholog_key": "PSMC5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMD11", "ortholog_key": "PSMD11"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMD13", "ortholog_key": "PSMD13"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMD14", "ortholog_key": "PSMD14"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMD2", "ortholog_key": "PSMD2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMD3", "ortholog_key": "PSMD3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMD4", "ortholog_key": "PSMD4"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMD5", "ortholog_key": "PSMD5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PYCARD", "ortholog_key": "PYCARD"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "QARS1", "ortholog_key": "QARS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RAB25", "ortholog_key": "RAB25"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RAB7A", "ortholog_key": "RAB7A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RARS1", "ortholog_key": "RARS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RCC1", "ortholog_key": "RCC1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPL11", "ortholog_key": "RPL11"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPL13", "ortholog_key": "RPL13"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPL18", "ortholog_key": "RPL18"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPL6", "ortholog_key": "RPL6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPL7", "ortholog_key": "RPL7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPL7A", "ortholog_key": "RPL7A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPLP2", "ortholog_key": "RPLP2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPS13", "ortholog_key": "RPS13"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPS14", "ortholog_key": "RPS14"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPS6KA3", "ortholog_key": "RPS6KA3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPS7", "ortholog_key": "RPS7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPS9", "ortholog_key": "RPS9"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RRBP1", "ortholog_key": "RRBP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RTRAF", "ortholog_key": "RTRAF"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RUVBL1", "ortholog_key": "RUVBL1"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "S100A9", "ortholog_key": "S100A9"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "S100P", "ortholog_key": "S100P"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SCEL", "ortholog_key": "SCEL"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SEC22B", "ortholog_key": "SEC22B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SEC31A", "ortholog_key": "SEC31A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SERPINC1", "ortholog_key": "SERPINC1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SERPING1", "ortholog_key": "SERPING1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SET", "ortholog_key": "SET"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SH2D4A", "ortholog_key": "SH2D4A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SH3BGRL2", "ortholog_key": "SH3BGRL2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SH3GLB2", "ortholog_key": "SH3GLB2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SHTN1", "ortholog_key": "SHTN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SLC12A2", "ortholog_key": "SLC12A2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SLK", "ortholog_key": "SLK"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SNX2", "ortholog_key": "SNX2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SORD", "ortholog_key": "SORD"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SPRR3", "ortholog_key": "SPRR3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SPTAN1", "ortholog_key": "SPTAN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SPTBN1", "ortholog_key": "SPTBN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SYNCRIP", "ortholog_key": "SYNCRIP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TCP1", "ortholog_key": "TCP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TJP2", "ortholog_key": "TJP2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TKFC", "ortholog_key": "TKFC"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TLN1", "ortholog_key": "TLN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TNFAIP2", "ortholog_key": "TNFAIP2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TPD52", "ortholog_key": "TPD52"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TPD52L2", "ortholog_key": "TPD52L2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TRIM16", "ortholog_key": "TRIM16"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TRIM29", "ortholog_key": "TRIM29"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TRIP10", "ortholog_key": "TRIP10"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TWF1", "ortholog_key": "TWF1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UBA6", "ortholog_key": "UBA6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UBA7", "ortholog_key": "UBA7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UBE2N", "ortholog_key": "UBE2N"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UGP2", "ortholog_key": "UGP2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "USO1", "ortholog_key": "USO1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "VARS1", "ortholog_key": "VARS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "VAT1", "ortholog_key": "VAT1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "VCP", "ortholog_key": "VCP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "VPS13C", "ortholog_key": "VPS13C"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "VPS35", "ortholog_key": "VPS35"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "VWA5A", "ortholog_key": "VWA5A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "WASF2", "ortholog_key": "WASF2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "XDH", "ortholog_key": "XDH"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "XRCC5", "ortholog_key": "XRCC5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "YBX1", "ortholog_key": "YBX1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "YWHAE", "ortholog_key": "YWHAE"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ZNF185", "ortholog_key": "ZNF185"}] | LOSO of reported direction evidence only; missing/uncurated protein is not unchanged | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| all_scopes | B | 10.1038/s41598-017-17536-2 | 3 | 2 | 0 | 0 | 0 | 0 | 0 |  |  |  |  | 72 | 0 | 0 | 3 | [] | ["ANXA1", "CLU", "ORM1"] | [{"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ANXA1", "ortholog_key": "ANXA1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CLU", "ortholog_key": "CLU"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ORM1", "ortholog_key": "ORM1"}] | LOSO of reported direction evidence only; missing/uncurated protein is not unchanged | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| all_scopes | B | 10.1038/srep29629 | 3 | 2 | 0 | 0 | 0 | 0 | 0 |  |  |  |  | 72 | 0 | 0 | 3 | [] | ["S100A8", "S100A9", "ZG16B"] | [{"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "S100A8", "ortholog_key": "S100A8"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "S100A9", "ortholog_key": "S100A9"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ZG16B", "ortholog_key": "ZG16B"}] | LOSO of reported direction evidence only; missing/uncurated protein is not unchanged | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| all_scopes | B | 10.3390/ijms242015115 | 3 | 2 | 0 | 0 | 0 | 0 | 0 |  |  |  |  | 6 | 0 | 0 | 69 | [] | ["AARS1", "ACTR1A", "APOD", "ARPC4", "ATP6V1E1", "CAPNS1", "CBR1", "CCT2", "CCT6A", "CCT8", "CD44", "CFL1", "CNDP2", "CORO1B", "CSE1L", "CTSS", "DCTN1", "DDI2", "DDX10", "DDX19B", "DNPEP", "DSC2", "ERAP1", "FKBP1A", "FUCA1", "GET3", "GIPC1", "GPX3", "GYG1", "HSP90AB1", "HUWE1", "HYOU1", "IPO5", "LDHA", "MYH14", "MYL12B", "NAMPT", "NHERF1", "NPC2", "NSF", "PABPC1", "PCBP2", "PIGR", "PITPNB", "PPP1R7", "PPP2R1A", "PPP3CA", "PRDX2", "PSMA1", "PSMA5", "PSMA7", "PSMB1", "PSMC5", "PSMD1", "PSMD5", "PSME1", "PTPA", "SHTN1", "ST13", "TOM1", "UBA6", "UBA7", "UBE2N", "UBE2V1", "UCHL3", "USP14", "USP47", "VWA5A", "YWHAZ"] | [{"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "AARS1", "ortholog_key": "AARS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ACTR1A", "ortholog_key": "ACTR1A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "APOD", "ortholog_key": "APOD"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ARPC4", "ortholog_key": "ARPC4"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ATP6V1E1", "ortholog_key": "ATP6V1E1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CAPNS1", "ortholog_key": "CAPNS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CBR1", "ortholog_key": "CBR1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CCT2", "ortholog_key": "CCT2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CCT6A", "ortholog_key": "CCT6A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CCT8", "ortholog_key": "CCT8"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CD44", "ortholog_key": "CD44"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CFL1", "ortholog_key": "CFL1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CNDP2", "ortholog_key": "CNDP2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CORO1B", "ortholog_key": "CORO1B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CSE1L", "ortholog_key": "CSE1L"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CTSS", "ortholog_key": "CTSS"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DCTN1", "ortholog_key": "DCTN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDI2", "ortholog_key": "DDI2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDX10", "ortholog_key": "DDX10"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDX19B", "ortholog_key": "DDX19B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DNPEP", "ortholog_key": "DNPEP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DSC2", "ortholog_key": "DSC2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ERAP1", "ortholog_key": "ERAP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "FKBP1A", "ortholog_key": "FKBP1A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "FUCA1", "ortholog_key": "FUCA1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GET3", "ortholog_key": "GET3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GIPC1", "ortholog_key": "GIPC1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GPX3", "ortholog_key": "GPX3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GYG1", "ortholog_key": "GYG1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HSP90AB1", "ortholog_key": "HSP90AB1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HUWE1", "ortholog_key": "HUWE1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HYOU1", "ortholog_key": "HYOU1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "IPO5", "ortholog_key": "IPO5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LDHA", "ortholog_key": "LDHA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MYH14", "ortholog_key": "MYH14"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MYL12B", "ortholog_key": "MYL12B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NAMPT", "ortholog_key": "NAMPT"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NHERF1", "ortholog_key": "NHERF1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NPC2", "ortholog_key": "NPC2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NSF", "ortholog_key": "NSF"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PABPC1", "ortholog_key": "PABPC1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PCBP2", "ortholog_key": "PCBP2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PIGR", "ortholog_key": "PIGR"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PITPNB", "ortholog_key": "PITPNB"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PPP1R7", "ortholog_key": "PPP1R7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PPP2R1A", "ortholog_key": "PPP2R1A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PPP3CA", "ortholog_key": "PPP3CA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PRDX2", "ortholog_key": "PRDX2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMA1", "ortholog_key": "PSMA1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMA5", "ortholog_key": "PSMA5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMA7", "ortholog_key": "PSMA7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMB1", "ortholog_key": "PSMB1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMC5", "ortholog_key": "PSMC5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMD1", "ortholog_key": "PSMD1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMD5", "ortholog_key": "PSMD5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSME1", "ortholog_key": "PSME1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PTPA", "ortholog_key": "PTPA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SHTN1", "ortholog_key": "SHTN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ST13", "ortholog_key": "ST13"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TOM1", "ortholog_key": "TOM1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UBA6", "ortholog_key": "UBA6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UBA7", "ortholog_key": "UBA7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UBE2N", "ortholog_key": "UBE2N"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UBE2V1", "ortholog_key": "UBE2V1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UCHL3", "ortholog_key": "UCHL3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "USP14", "ortholog_key": "USP14"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "USP47", "ortholog_key": "USP47"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "VWA5A", "ortholog_key": "VWA5A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "YWHAZ", "ortholog_key": "YWHAZ"}] | LOSO of reported direction evidence only; missing/uncurated protein is not unchanged | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| all_scopes | C | 10.1038/s41598-017-13817-y | 3 | 2 | 3 | 3 | 3 | 0 | 0 | 1 | 1 | 1 | 1 | 61 | 0 | 0 | 3 | [] | ["GAA", "NQO1", "VCP"] | [{"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GAA", "ortholog_key": "GAA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NQO1", "ortholog_key": "NQO1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "VCP", "ortholog_key": "VCP"}] | LOSO of reported direction evidence only; missing/uncurated protein is not unchanged | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| all_scopes | C | 10.1038/srep29629 | 3 | 2 | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 56 | 0 | 0 | 8 | [] | ["ALDH3A1", "ENO1", "LACRT", "ORM1", "PEBP1", "S100A8", "SCGB2A1", "ZG16B"] | [{"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ALDH3A1", "ortholog_key": "ALDH3A1"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "DMBT1", "ortholog_key": "DMBT1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ENO1", "ortholog_key": "ENO1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LACRT", "ortholog_key": "LACRT"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ORM1", "ortholog_key": "ORM1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PEBP1", "ortholog_key": "PEBP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "S100A8", "ortholog_key": "S100A8"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "S100A9", "ortholog_key": "S100A9"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SCGB2A1", "ortholog_key": "SCGB2A1"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "TF", "ortholog_key": "TF"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ZG16B", "ortholog_key": "ZG16B"}] | LOSO of reported direction evidence only; missing/uncurated protein is not unchanged | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| all_scopes | C | 10.1186/s12014-020-09307-5 | 3 | 2 | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 14 | 0 | 0 | 50 | [] | ["A2M", "ACTN4", "ANXA1", "AZGP1", "B2M", "C3", "C4BPA", "CASP14", "CBR1", "CFB", "CFH", "CFL1", "CLU", "CRISP3", "CST3", "CTSB", "CTSG", "DBNL", "EZR", "FN1", "HNRNPK", "HRG", "HSPA8", "ITIH1", "KNG1", "KRT19", "LCN1", "LGALS3BP", "LRG1", "LTF", "LYZ", "MSLN", "MYL6", "NUCB2", "PHGDH", "PIGR", "PIP", "PLG", "PRDX6", "PSAP", "RNH1", "S100A14", "SLPI", "SPRR3", "TFF1", "TGM2", "TKT", "TXN", "YWHAB", "YWHAZ"] | [{"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "A2M", "ortholog_key": "A2M"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ACTN4", "ortholog_key": "ACTN4"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ANXA1", "ortholog_key": "ANXA1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "AZGP1", "ortholog_key": "AZGP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "B2M", "ortholog_key": "B2M"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "C3", "ortholog_key": "C3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "C4BPA", "ortholog_key": "C4BPA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CASP14", "ortholog_key": "CASP14"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CBR1", "ortholog_key": "CBR1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CFB", "ortholog_key": "CFB"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CFH", "ortholog_key": "CFH"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CFL1", "ortholog_key": "CFL1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CLU", "ortholog_key": "CLU"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CRISP3", "ortholog_key": "CRISP3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CST3", "ortholog_key": "CST3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CTSB", "ortholog_key": "CTSB"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CTSG", "ortholog_key": "CTSG"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DBNL", "ortholog_key": "DBNL"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "DMBT1", "ortholog_key": "DMBT1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EZR", "ortholog_key": "EZR"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "FN1", "ortholog_key": "FN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HNRNPK", "ortholog_key": "HNRNPK"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HRG", "ortholog_key": "HRG"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HSPA8", "ortholog_key": "HSPA8"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ITIH1", "ortholog_key": "ITIH1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "KNG1", "ortholog_key": "KNG1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "KRT19", "ortholog_key": "KRT19"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LCN1", "ortholog_key": "LCN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LGALS3BP", "ortholog_key": "LGALS3BP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LRG1", "ortholog_key": "LRG1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LTF", "ortholog_key": "LTF"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LYZ", "ortholog_key": "LYZ"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MSLN", "ortholog_key": "MSLN"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MYL6", "ortholog_key": "MYL6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NUCB2", "ortholog_key": "NUCB2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PHGDH", "ortholog_key": "PHGDH"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PIGR", "ortholog_key": "PIGR"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PIP", "ortholog_key": "PIP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PLG", "ortholog_key": "PLG"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PRDX6", "ortholog_key": "PRDX6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSAP", "ortholog_key": "PSAP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RNH1", "ortholog_key": "RNH1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "S100A14", "ortholog_key": "S100A14"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "S100A9", "ortholog_key": "S100A9"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SLPI", "ortholog_key": "SLPI"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SPRR3", "ortholog_key": "SPRR3"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "TF", "ortholog_key": "TF"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TFF1", "ortholog_key": "TFF1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TGM2", "ortholog_key": "TGM2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TKT", "ortholog_key": "TKT"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TXN", "ortholog_key": "TXN"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "YWHAB", "ortholog_key": "YWHAB"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "YWHAZ", "ortholog_key": "YWHAZ"}] | LOSO of reported direction evidence only; missing/uncurated protein is not unchanged | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| all_scopes | ALL | 10.1038/s41598-017-13817-y | 7 | 6 | 36 | 35 | 35 | 1 | 0 | 0.9722222222 | 0.9655172414 | 1 | 0.9722222222 | 346 | 0 | 0 | 2 | [] | ["GAA", "NQO1"] | [{"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GAA", "ortholog_key": "GAA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NQO1", "ortholog_key": "NQO1"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "VCP", "ortholog_key": "VCP"}] | LOSO of reported direction evidence only; missing/uncurated protein is not unchanged | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| all_scopes | ALL | 10.1038/s41598-017-17536-2 | 7 | 6 | 36 | 27 | 27 | 9 | 0 | 0.75 | 0.8620689655 | 0.2857142857 | 0.75 | 344 | 0 | 0 | 4 | [] | ["CP", "ORM2", "S100A6", "SCGB1D1"] | [{"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "ANXA1", "ortholog_key": "ANXA1"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DISCORDANT", "before_status": "DISCORDANT", "human_gene_symbol": "APOD", "ortholog_key": "APOD"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "C3", "ortholog_key": "C3"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DISCORDANT", "before_status": "DISCORDANT", "human_gene_symbol": "CLU", "ortholog_key": "CLU"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CP", "ortholog_key": "CP"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "LACRT", "ortholog_key": "LACRT"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "LCN1", "ortholog_key": "LCN1"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "LGALS3BP", "ortholog_key": "LGALS3BP"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "ORM1", "ortholog_key": "ORM1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ORM2", "ortholog_key": "ORM2"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "PIP", "ortholog_key": "PIP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "S100A6", "ortholog_key": "S100A6"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "S100A8", "ortholog_key": "S100A8"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SCGB1D1", "ortholog_key": "SCGB1D1"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "SCGB2A1", "ortholog_key": "SCGB2A1"}] | LOSO of reported direction evidence only; missing/uncurated protein is not unchanged | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| all_scopes | ALL | 10.1038/srep29629 | 7 | 6 | 36 | 30 | 30 | 6 | 0 | 0.8333333333 | 0.8965517241 | 0.5714285714 | 0.8333333333 | 344 | 0 | 0 | 4 | [] | ["ALDH3A1", "ENO1", "PEBP1", "ZG16B"] | [{"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ALDH3A1", "ortholog_key": "ALDH3A1"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "DMBT1", "ortholog_key": "DMBT1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ENO1", "ortholog_key": "ENO1"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "LACRT", "ortholog_key": "LACRT"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "ORM1", "ortholog_key": "ORM1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PEBP1", "ortholog_key": "PEBP1"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "S100A8", "ortholog_key": "S100A8"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "SCGB2A1", "ortholog_key": "SCGB2A1"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "TF", "ortholog_key": "TF"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ZG16B", "ortholog_key": "ZG16B"}] | LOSO of reported direction evidence only; missing/uncurated protein is not unchanged | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| all_scopes | ALL | 10.1186/s12014-020-09307-5 | 7 | 6 | 36 | 24 | 24 | 12 | 0 | 0.6666666667 | 0.7586206897 | 0.2857142857 | 0.6666666667 | 309 | 0 | 0 | 39 | [] | ["A2M", "ACTN4", "AZGP1", "B2M", "C4BPA", "CASP14", "CFB", "CFH", "CRISP3", "CST3", "CTSB", "CTSG", "DBNL", "EZR", "FN1", "HNRNPK", "HRG", "HSPA8", "ITIH1", "KNG1", "KRT19", "LRG1", "LTF", "LYZ", "MSLN", "MYL6", "NUCB2", "PHGDH", "PLG", "PRDX6", "PSAP", "RNH1", "S100A14", "SLPI", "TFF1", "TGM2", "TKT", "TXN", "YWHAB"] | [{"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "A2M", "ortholog_key": "A2M"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ACTN4", "ortholog_key": "ACTN4"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "ANXA1", "ortholog_key": "ANXA1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "AZGP1", "ortholog_key": "AZGP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "B2M", "ortholog_key": "B2M"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "C3", "ortholog_key": "C3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "C4BPA", "ortholog_key": "C4BPA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CASP14", "ortholog_key": "CASP14"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "CBR1", "ortholog_key": "CBR1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CFB", "ortholog_key": "CFB"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CFH", "ortholog_key": "CFH"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "CFL1", "ortholog_key": "CFL1"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DISCORDANT", "before_status": "DISCORDANT", "human_gene_symbol": "CLU", "ortholog_key": "CLU"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CRISP3", "ortholog_key": "CRISP3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CST3", "ortholog_key": "CST3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CTSB", "ortholog_key": "CTSB"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CTSG", "ortholog_key": "CTSG"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DBNL", "ortholog_key": "DBNL"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "DMBT1", "ortholog_key": "DMBT1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EZR", "ortholog_key": "EZR"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "FN1", "ortholog_key": "FN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HNRNPK", "ortholog_key": "HNRNPK"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HRG", "ortholog_key": "HRG"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HSPA8", "ortholog_key": "HSPA8"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ITIH1", "ortholog_key": "ITIH1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "KNG1", "ortholog_key": "KNG1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "KRT19", "ortholog_key": "KRT19"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "LCN1", "ortholog_key": "LCN1"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "LGALS3BP", "ortholog_key": "LGALS3BP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LRG1", "ortholog_key": "LRG1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LTF", "ortholog_key": "LTF"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LYZ", "ortholog_key": "LYZ"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MSLN", "ortholog_key": "MSLN"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MYL6", "ortholog_key": "MYL6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NUCB2", "ortholog_key": "NUCB2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PHGDH", "ortholog_key": "PHGDH"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "PIGR", "ortholog_key": "PIGR"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "PIP", "ortholog_key": "PIP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PLG", "ortholog_key": "PLG"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PRDX6", "ortholog_key": "PRDX6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSAP", "ortholog_key": "PSAP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RNH1", "ortholog_key": "RNH1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "S100A14", "ortholog_key": "S100A14"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SLPI", "ortholog_key": "SLPI"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "SPRR3", "ortholog_key": "SPRR3"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "TF", "ortholog_key": "TF"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TFF1", "ortholog_key": "TFF1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TGM2", "ortholog_key": "TGM2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TKT", "ortholog_key": "TKT"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TXN", "ortholog_key": "TXN"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "YWHAB", "ortholog_key": "YWHAB"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "YWHAZ", "ortholog_key": "YWHAZ"}] | LOSO of reported direction evidence only; missing/uncurated protein is not unchanged | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| all_scopes | ALL | 10.1186/s13075-017-1228-x | 7 | 6 | 36 | 34 | 34 | 2 | 0 | 0.9444444444 | 0.9310344828 | 1 | 0.9444444444 | 345 | 0 | 0 | 3 | [] | ["APEX1", "CPNE1", "PRDX3"] | [{"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "ACO2", "ortholog_key": "ACO2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "APEX1", "ortholog_key": "APEX1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CPNE1", "ortholog_key": "CPNE1"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "LMO7", "ortholog_key": "LMO7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PRDX3", "ortholog_key": "PRDX3"}] | LOSO of reported direction evidence only; missing/uncurated protein is not unchanged | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| all_scopes | ALL | 10.1186/s13075-019-1961-4 | 7 | 6 | 36 | 16 | 16 | 20 | 0 | 0.4444444444 | 0.3103448276 | 1 | 0.4444444444 | 136 | 0 | 0 | 212 | [] | ["ACY1", "AHNAK", "AIMP1", "ALDH1L1", "ALDOC", "ANXA6", "ANXA9", "AP1B1", "AP2A2", "ARHGAP1", "ARL3", "ATP5F1A", "BAX", "BCAS1", "BDH2", "CASP7", "CAST", "CCDC6", "CCT4", "CCT5", "CCT7", "CIRBP", "CNOT12", "COPA", "COPG1", "CRABP2", "CTNNA1", "CYFIP1", "DARS1", "DCTN2", "DDAH2", "DDX1", "DDX17", "DDX19A", "DDX39B", "DDX3X", "DDX6", "DERA", "DHX9", "DIAPH1", "DNM2", "DPYD", "DSG2", "DYNC1H1", "ECH1", "ECHS1", "EFHD2", "EHD1", "EIF2S3", "EIF3A", "EIF3C", "EIF3I", "EIF3L", "EML4", "ENSA", "EPB41L1", "EPPK1", "EPRS1", "EPS8L2", "ETF1", "EVPL", "FAM114A1", "FGA", "FLII", "FLNB", "GALK1", "GCN1", "GFPT1", "GLO1", "GLRX", "GNAO1", "GPD1L", "GPX1", "GSPT1", "HDDC2", "HDHD2", "HDLBP", "HINT1", "HK1", "HNRNPA1", "HNRNPA2B1", "HNRNPA3", "HNRNPF", "HNRNPM", "HNRNPU", "HP1BP3", "HPRT1", "HSP90B1", "HSPA4", "HSPA9", "IFI16", "ILF2", "ILF3", "IMPA1", "IMPDH2", "IPO7", "IQGAP1", "JUP", "KARS1", "KHSRP", "KIF5B", "KYNU", "LASP1", "LDHB", "LMNA", "LRBA", "LRRC47", "LRRFIP1", "MAT2A", "MAT2B", "MDH2", "ME1", "MPI", "MTHFD1", "MVP", "MX1", "MYO6", "NECTIN4", "NEDD8", "NIBAN2", "NT5C", "NT5C3A", "NUCLEOLIN", "NUDT5", "OPLAH", "OSBP", "OTUB1", "OXSR1", "PA2G4", "PAK2", "PARK7", "PDCD4", "PDIA4", "PFDN2", "PGM2", "PIN1", "PLEC", "PLIN3", "PLS1", "PNP", "PPL", "PPP1CB", "PRKDC", "PSMC1", "PSMC2", "PSMD11", "PSMD13", "PSMD14", "PSMD2", "PSMD3", "PSMD4", "PYCARD", "QARS1", "RAB25", "RAB7A", "RARS1", "RCC1", "RPL11", "RPL13", "RPL18", "RPL6", "RPL7", "RPL7A", "RPLP2", "RPS13", "RPS14", "RPS6KA3", "RPS7", "RPS9", "RRBP1", "RTRAF", "RUVBL1", "S100P", "SCEL", "SEC22B", "SEC31A", "SERPINC1", "SERPING1", "SET", "SH2D4A", "SH3BGRL2", "SH3GLB2", "SLC12A2", "SLK", "SNX2", "SORD", "SPTAN1", "SPTBN1", "SYNCRIP", "TCP1", "TJP2", "TKFC", "TLN1", "TNFAIP2", "TPD52", "TPD52L2", "TRIM16", "TRIM29", "TRIP10", "TWF1", "UGP2", "USO1", "VARS1", "VAT1", "VPS13C", "VPS35", "WASF2", "XDH", "XRCC5", "YBX1", "YWHAE", "ZNF185"] | [{"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "ACO2", "ortholog_key": "ACO2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ACY1", "ortholog_key": "ACY1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "AHNAK", "ortholog_key": "AHNAK"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "AIMP1", "ortholog_key": "AIMP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ALDH1L1", "ortholog_key": "ALDH1L1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ALDOC", "ortholog_key": "ALDOC"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ANXA6", "ortholog_key": "ANXA6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ANXA9", "ortholog_key": "ANXA9"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "AP1B1", "ortholog_key": "AP1B1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "AP2A2", "ortholog_key": "AP2A2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ARHGAP1", "ortholog_key": "ARHGAP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ARL3", "ortholog_key": "ARL3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ATP5F1A", "ortholog_key": "ATP5F1A"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "ATP6V1E1", "ortholog_key": "ATP6V1E1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "BAX", "ortholog_key": "BAX"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "BCAS1", "ortholog_key": "BCAS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "BDH2", "ortholog_key": "BDH2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CASP7", "ortholog_key": "CASP7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CAST", "ortholog_key": "CAST"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CCDC6", "ortholog_key": "CCDC6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CCT4", "ortholog_key": "CCT4"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CCT5", "ortholog_key": "CCT5"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "CCT6A", "ortholog_key": "CCT6A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CCT7", "ortholog_key": "CCT7"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "CCT8", "ortholog_key": "CCT8"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CIRBP", "ortholog_key": "CIRBP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CNOT12", "ortholog_key": "CNOT12"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "COPA", "ortholog_key": "COPA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "COPG1", "ortholog_key": "COPG1"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "CORO1B", "ortholog_key": "CORO1B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CRABP2", "ortholog_key": "CRABP2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CTNNA1", "ortholog_key": "CTNNA1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CYFIP1", "ortholog_key": "CYFIP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DARS1", "ortholog_key": "DARS1"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "DCTN1", "ortholog_key": "DCTN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DCTN2", "ortholog_key": "DCTN2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDAH2", "ortholog_key": "DDAH2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDX1", "ortholog_key": "DDX1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDX17", "ortholog_key": "DDX17"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDX19A", "ortholog_key": "DDX19A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDX39B", "ortholog_key": "DDX39B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDX3X", "ortholog_key": "DDX3X"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDX6", "ortholog_key": "DDX6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DERA", "ortholog_key": "DERA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DHX9", "ortholog_key": "DHX9"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DIAPH1", "ortholog_key": "DIAPH1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DNM2", "ortholog_key": "DNM2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DPYD", "ortholog_key": "DPYD"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DSG2", "ortholog_key": "DSG2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DYNC1H1", "ortholog_key": "DYNC1H1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ECH1", "ortholog_key": "ECH1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ECHS1", "ortholog_key": "ECHS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EFHD2", "ortholog_key": "EFHD2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EHD1", "ortholog_key": "EHD1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EIF2S3", "ortholog_key": "EIF2S3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EIF3A", "ortholog_key": "EIF3A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EIF3C", "ortholog_key": "EIF3C"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EIF3I", "ortholog_key": "EIF3I"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EIF3L", "ortholog_key": "EIF3L"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EML4", "ortholog_key": "EML4"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ENSA", "ortholog_key": "ENSA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EPB41L1", "ortholog_key": "EPB41L1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EPPK1", "ortholog_key": "EPPK1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EPRS1", "ortholog_key": "EPRS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EPS8L2", "ortholog_key": "EPS8L2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ETF1", "ortholog_key": "ETF1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EVPL", "ortholog_key": "EVPL"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "FAM114A1", "ortholog_key": "FAM114A1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "FGA", "ortholog_key": "FGA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "FLII", "ortholog_key": "FLII"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "FLNB", "ortholog_key": "FLNB"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GALK1", "ortholog_key": "GALK1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GCN1", "ortholog_key": "GCN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GFPT1", "ortholog_key": "GFPT1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GLO1", "ortholog_key": "GLO1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GLRX", "ortholog_key": "GLRX"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GNAO1", "ortholog_key": "GNAO1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GPD1L", "ortholog_key": "GPD1L"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GPX1", "ortholog_key": "GPX1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GSPT1", "ortholog_key": "GSPT1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HDDC2", "ortholog_key": "HDDC2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HDHD2", "ortholog_key": "HDHD2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HDLBP", "ortholog_key": "HDLBP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HINT1", "ortholog_key": "HINT1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HK1", "ortholog_key": "HK1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HNRNPA1", "ortholog_key": "HNRNPA1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HNRNPA2B1", "ortholog_key": "HNRNPA2B1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HNRNPA3", "ortholog_key": "HNRNPA3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HNRNPF", "ortholog_key": "HNRNPF"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HNRNPM", "ortholog_key": "HNRNPM"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HNRNPU", "ortholog_key": "HNRNPU"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HP1BP3", "ortholog_key": "HP1BP3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HPRT1", "ortholog_key": "HPRT1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HSP90B1", "ortholog_key": "HSP90B1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HSPA4", "ortholog_key": "HSPA4"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HSPA9", "ortholog_key": "HSPA9"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "HUWE1", "ortholog_key": "HUWE1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "IFI16", "ortholog_key": "IFI16"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ILF2", "ortholog_key": "ILF2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ILF3", "ortholog_key": "ILF3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "IMPA1", "ortholog_key": "IMPA1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "IMPDH2", "ortholog_key": "IMPDH2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "IPO7", "ortholog_key": "IPO7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "IQGAP1", "ortholog_key": "IQGAP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "JUP", "ortholog_key": "JUP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "KARS1", "ortholog_key": "KARS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "KHSRP", "ortholog_key": "KHSRP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "KIF5B", "ortholog_key": "KIF5B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "KYNU", "ortholog_key": "KYNU"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LASP1", "ortholog_key": "LASP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LDHB", "ortholog_key": "LDHB"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LMNA", "ortholog_key": "LMNA"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "LMO7", "ortholog_key": "LMO7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LRBA", "ortholog_key": "LRBA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LRRC47", "ortholog_key": "LRRC47"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LRRFIP1", "ortholog_key": "LRRFIP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MAT2A", "ortholog_key": "MAT2A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MAT2B", "ortholog_key": "MAT2B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MDH2", "ortholog_key": "MDH2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ME1", "ortholog_key": "ME1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MPI", "ortholog_key": "MPI"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MTHFD1", "ortholog_key": "MTHFD1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MVP", "ortholog_key": "MVP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MX1", "ortholog_key": "MX1"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "MYH14", "ortholog_key": "MYH14"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MYO6", "ortholog_key": "MYO6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NECTIN4", "ortholog_key": "NECTIN4"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NEDD8", "ortholog_key": "NEDD8"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NIBAN2", "ortholog_key": "NIBAN2"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "NSF", "ortholog_key": "NSF"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NT5C", "ortholog_key": "NT5C"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NT5C3A", "ortholog_key": "NT5C3A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NUCLEOLIN", "ortholog_key": "NUCLEOLIN"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NUDT5", "ortholog_key": "NUDT5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "OPLAH", "ortholog_key": "OPLAH"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "OSBP", "ortholog_key": "OSBP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "OTUB1", "ortholog_key": "OTUB1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "OXSR1", "ortholog_key": "OXSR1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PA2G4", "ortholog_key": "PA2G4"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PAK2", "ortholog_key": "PAK2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PARK7", "ortholog_key": "PARK7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PDCD4", "ortholog_key": "PDCD4"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PDIA4", "ortholog_key": "PDIA4"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PFDN2", "ortholog_key": "PFDN2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PGM2", "ortholog_key": "PGM2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PIN1", "ortholog_key": "PIN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PLEC", "ortholog_key": "PLEC"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PLIN3", "ortholog_key": "PLIN3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PLS1", "ortholog_key": "PLS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PNP", "ortholog_key": "PNP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PPL", "ortholog_key": "PPL"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PPP1CB", "ortholog_key": "PPP1CB"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PRKDC", "ortholog_key": "PRKDC"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "PSMA1", "ortholog_key": "PSMA1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMC1", "ortholog_key": "PSMC1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMC2", "ortholog_key": "PSMC2"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "PSMC5", "ortholog_key": "PSMC5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMD11", "ortholog_key": "PSMD11"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMD13", "ortholog_key": "PSMD13"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMD14", "ortholog_key": "PSMD14"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMD2", "ortholog_key": "PSMD2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMD3", "ortholog_key": "PSMD3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMD4", "ortholog_key": "PSMD4"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "PSMD5", "ortholog_key": "PSMD5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PYCARD", "ortholog_key": "PYCARD"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "QARS1", "ortholog_key": "QARS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RAB25", "ortholog_key": "RAB25"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RAB7A", "ortholog_key": "RAB7A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RARS1", "ortholog_key": "RARS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RCC1", "ortholog_key": "RCC1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPL11", "ortholog_key": "RPL11"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPL13", "ortholog_key": "RPL13"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPL18", "ortholog_key": "RPL18"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPL6", "ortholog_key": "RPL6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPL7", "ortholog_key": "RPL7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPL7A", "ortholog_key": "RPL7A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPLP2", "ortholog_key": "RPLP2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPS13", "ortholog_key": "RPS13"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPS14", "ortholog_key": "RPS14"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPS6KA3", "ortholog_key": "RPS6KA3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPS7", "ortholog_key": "RPS7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RPS9", "ortholog_key": "RPS9"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RRBP1", "ortholog_key": "RRBP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RTRAF", "ortholog_key": "RTRAF"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RUVBL1", "ortholog_key": "RUVBL1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "S100P", "ortholog_key": "S100P"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SCEL", "ortholog_key": "SCEL"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SEC22B", "ortholog_key": "SEC22B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SEC31A", "ortholog_key": "SEC31A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SERPINC1", "ortholog_key": "SERPINC1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SERPING1", "ortholog_key": "SERPING1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SET", "ortholog_key": "SET"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SH2D4A", "ortholog_key": "SH2D4A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SH3BGRL2", "ortholog_key": "SH3BGRL2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SH3GLB2", "ortholog_key": "SH3GLB2"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "SHTN1", "ortholog_key": "SHTN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SLC12A2", "ortholog_key": "SLC12A2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SLK", "ortholog_key": "SLK"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SNX2", "ortholog_key": "SNX2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SORD", "ortholog_key": "SORD"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "SPRR3", "ortholog_key": "SPRR3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SPTAN1", "ortholog_key": "SPTAN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SPTBN1", "ortholog_key": "SPTBN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SYNCRIP", "ortholog_key": "SYNCRIP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TCP1", "ortholog_key": "TCP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TJP2", "ortholog_key": "TJP2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TKFC", "ortholog_key": "TKFC"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TLN1", "ortholog_key": "TLN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TNFAIP2", "ortholog_key": "TNFAIP2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TPD52", "ortholog_key": "TPD52"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TPD52L2", "ortholog_key": "TPD52L2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TRIM16", "ortholog_key": "TRIM16"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TRIM29", "ortholog_key": "TRIM29"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TRIP10", "ortholog_key": "TRIP10"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TWF1", "ortholog_key": "TWF1"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "UBA6", "ortholog_key": "UBA6"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "UBA7", "ortholog_key": "UBA7"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "UBE2N", "ortholog_key": "UBE2N"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UGP2", "ortholog_key": "UGP2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "USO1", "ortholog_key": "USO1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "VARS1", "ortholog_key": "VARS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "VAT1", "ortholog_key": "VAT1"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "VCP", "ortholog_key": "VCP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "VPS13C", "ortholog_key": "VPS13C"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "VPS35", "ortholog_key": "VPS35"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "VWA5A", "ortholog_key": "VWA5A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "WASF2", "ortholog_key": "WASF2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "XDH", "ortholog_key": "XDH"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "XRCC5", "ortholog_key": "XRCC5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "YBX1", "ortholog_key": "YBX1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "YWHAE", "ortholog_key": "YWHAE"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ZNF185", "ortholog_key": "ZNF185"}] | LOSO of reported direction evidence only; missing/uncurated protein is not unchanged | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| all_scopes | ALL | 10.3390/ijms242015115 | 7 | 6 | 36 | 16 | 16 | 20 | 0 | 0.4444444444 | 0.3448275862 | 0.8571428571 | 0.4444444444 | 300 | 0 | 0 | 48 | [] | ["AARS1", "ACTR1A", "ARPC4", "CAPNS1", "CCT2", "CD44", "CNDP2", "CSE1L", "CTSS", "DDI2", "DDX10", "DDX19B", "DNPEP", "DSC2", "ERAP1", "FKBP1A", "FUCA1", "GET3", "GIPC1", "GPX3", "GYG1", "HSP90AB1", "HYOU1", "IPO5", "LDHA", "MYL12B", "NAMPT", "NHERF1", "NPC2", "PABPC1", "PCBP2", "PITPNB", "PPP1R7", "PPP2R1A", "PPP3CA", "PRDX2", "PSMA5", "PSMA7", "PSMB1", "PSMD1", "PSME1", "PTPA", "ST13", "TOM1", "UBE2V1", "UCHL3", "USP14", "USP47"] | [{"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "AARS1", "ortholog_key": "AARS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ACTR1A", "ortholog_key": "ACTR1A"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DISCORDANT", "before_status": "DISCORDANT", "human_gene_symbol": "APOD", "ortholog_key": "APOD"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ARPC4", "ortholog_key": "ARPC4"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "ATP6V1E1", "ortholog_key": "ATP6V1E1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CAPNS1", "ortholog_key": "CAPNS1"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "CBR1", "ortholog_key": "CBR1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CCT2", "ortholog_key": "CCT2"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "CCT6A", "ortholog_key": "CCT6A"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "CCT8", "ortholog_key": "CCT8"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CD44", "ortholog_key": "CD44"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "CFL1", "ortholog_key": "CFL1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CNDP2", "ortholog_key": "CNDP2"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "CORO1B", "ortholog_key": "CORO1B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CSE1L", "ortholog_key": "CSE1L"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CTSS", "ortholog_key": "CTSS"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "DCTN1", "ortholog_key": "DCTN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDI2", "ortholog_key": "DDI2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDX10", "ortholog_key": "DDX10"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDX19B", "ortholog_key": "DDX19B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DNPEP", "ortholog_key": "DNPEP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DSC2", "ortholog_key": "DSC2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ERAP1", "ortholog_key": "ERAP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "FKBP1A", "ortholog_key": "FKBP1A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "FUCA1", "ortholog_key": "FUCA1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GET3", "ortholog_key": "GET3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GIPC1", "ortholog_key": "GIPC1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GPX3", "ortholog_key": "GPX3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GYG1", "ortholog_key": "GYG1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HSP90AB1", "ortholog_key": "HSP90AB1"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "HUWE1", "ortholog_key": "HUWE1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HYOU1", "ortholog_key": "HYOU1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "IPO5", "ortholog_key": "IPO5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LDHA", "ortholog_key": "LDHA"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "MYH14", "ortholog_key": "MYH14"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MYL12B", "ortholog_key": "MYL12B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NAMPT", "ortholog_key": "NAMPT"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NHERF1", "ortholog_key": "NHERF1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NPC2", "ortholog_key": "NPC2"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "NSF", "ortholog_key": "NSF"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PABPC1", "ortholog_key": "PABPC1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PCBP2", "ortholog_key": "PCBP2"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "PIGR", "ortholog_key": "PIGR"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PITPNB", "ortholog_key": "PITPNB"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PPP1R7", "ortholog_key": "PPP1R7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PPP2R1A", "ortholog_key": "PPP2R1A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PPP3CA", "ortholog_key": "PPP3CA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PRDX2", "ortholog_key": "PRDX2"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "PSMA1", "ortholog_key": "PSMA1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMA5", "ortholog_key": "PSMA5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMA7", "ortholog_key": "PSMA7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMB1", "ortholog_key": "PSMB1"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "PSMC5", "ortholog_key": "PSMC5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMD1", "ortholog_key": "PSMD1"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "PSMD5", "ortholog_key": "PSMD5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSME1", "ortholog_key": "PSME1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PTPA", "ortholog_key": "PTPA"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "SHTN1", "ortholog_key": "SHTN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ST13", "ortholog_key": "ST13"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TOM1", "ortholog_key": "TOM1"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "UBA6", "ortholog_key": "UBA6"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "UBA7", "ortholog_key": "UBA7"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "UBE2N", "ortholog_key": "UBE2N"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UBE2V1", "ortholog_key": "UBE2V1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UCHL3", "ortholog_key": "UCHL3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "USP14", "ortholog_key": "USP14"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "USP47", "ortholog_key": "USP47"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "VWA5A", "ortholog_key": "VWA5A"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "YWHAZ", "ortholog_key": "YWHAZ"}] | LOSO of reported direction evidence only; missing/uncurated protein is not unchanged | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| bidirectional_only | A | 10.1038/s41598-017-17536-2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  |  | 0 |  |  | 12 | [] | ["APOD", "C3", "CP", "LACRT", "LCN1", "LGALS3BP", "ORM2", "PIP", "S100A6", "S100A8", "SCGB1D1", "SCGB2A1"] | [{"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "APOD", "ortholog_key": "APOD"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "C3", "ortholog_key": "C3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CP", "ortholog_key": "CP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LACRT", "ortholog_key": "LACRT"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LCN1", "ortholog_key": "LCN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LGALS3BP", "ortholog_key": "LGALS3BP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ORM2", "ortholog_key": "ORM2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PIP", "ortholog_key": "PIP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "S100A6", "ortholog_key": "S100A6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "S100A8", "ortholog_key": "S100A8"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SCGB1D1", "ortholog_key": "SCGB1D1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SCGB2A1", "ortholog_key": "SCGB2A1"}] | Fewer than two remaining independent parent studies; directional core cannot be established | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| bidirectional_only | B | 10.3390/ijms242015115 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  |  | 0 |  |  | 69 | [] | ["AARS1", "ACTR1A", "APOD", "ARPC4", "ATP6V1E1", "CAPNS1", "CBR1", "CCT2", "CCT6A", "CCT8", "CD44", "CFL1", "CNDP2", "CORO1B", "CSE1L", "CTSS", "DCTN1", "DDI2", "DDX10", "DDX19B", "DNPEP", "DSC2", "ERAP1", "FKBP1A", "FUCA1", "GET3", "GIPC1", "GPX3", "GYG1", "HSP90AB1", "HUWE1", "HYOU1", "IPO5", "LDHA", "MYH14", "MYL12B", "NAMPT", "NHERF1", "NPC2", "NSF", "PABPC1", "PCBP2", "PIGR", "PITPNB", "PPP1R7", "PPP2R1A", "PPP3CA", "PRDX2", "PSMA1", "PSMA5", "PSMA7", "PSMB1", "PSMC5", "PSMD1", "PSMD5", "PSME1", "PTPA", "SHTN1", "ST13", "TOM1", "UBA6", "UBA7", "UBE2N", "UBE2V1", "UCHL3", "USP14", "USP47", "VWA5A", "YWHAZ"] | [{"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "AARS1", "ortholog_key": "AARS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ACTR1A", "ortholog_key": "ACTR1A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "APOD", "ortholog_key": "APOD"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ARPC4", "ortholog_key": "ARPC4"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ATP6V1E1", "ortholog_key": "ATP6V1E1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CAPNS1", "ortholog_key": "CAPNS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CBR1", "ortholog_key": "CBR1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CCT2", "ortholog_key": "CCT2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CCT6A", "ortholog_key": "CCT6A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CCT8", "ortholog_key": "CCT8"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CD44", "ortholog_key": "CD44"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CFL1", "ortholog_key": "CFL1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CNDP2", "ortholog_key": "CNDP2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CORO1B", "ortholog_key": "CORO1B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CSE1L", "ortholog_key": "CSE1L"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CTSS", "ortholog_key": "CTSS"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DCTN1", "ortholog_key": "DCTN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDI2", "ortholog_key": "DDI2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDX10", "ortholog_key": "DDX10"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDX19B", "ortholog_key": "DDX19B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DNPEP", "ortholog_key": "DNPEP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DSC2", "ortholog_key": "DSC2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ERAP1", "ortholog_key": "ERAP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "FKBP1A", "ortholog_key": "FKBP1A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "FUCA1", "ortholog_key": "FUCA1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GET3", "ortholog_key": "GET3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GIPC1", "ortholog_key": "GIPC1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GPX3", "ortholog_key": "GPX3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GYG1", "ortholog_key": "GYG1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HSP90AB1", "ortholog_key": "HSP90AB1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HUWE1", "ortholog_key": "HUWE1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HYOU1", "ortholog_key": "HYOU1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "IPO5", "ortholog_key": "IPO5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LDHA", "ortholog_key": "LDHA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MYH14", "ortholog_key": "MYH14"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MYL12B", "ortholog_key": "MYL12B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NAMPT", "ortholog_key": "NAMPT"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NHERF1", "ortholog_key": "NHERF1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NPC2", "ortholog_key": "NPC2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NSF", "ortholog_key": "NSF"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PABPC1", "ortholog_key": "PABPC1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PCBP2", "ortholog_key": "PCBP2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PIGR", "ortholog_key": "PIGR"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PITPNB", "ortholog_key": "PITPNB"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PPP1R7", "ortholog_key": "PPP1R7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PPP2R1A", "ortholog_key": "PPP2R1A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PPP3CA", "ortholog_key": "PPP3CA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PRDX2", "ortholog_key": "PRDX2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMA1", "ortholog_key": "PSMA1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMA5", "ortholog_key": "PSMA5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMA7", "ortholog_key": "PSMA7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMB1", "ortholog_key": "PSMB1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMC5", "ortholog_key": "PSMC5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMD1", "ortholog_key": "PSMD1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMD5", "ortholog_key": "PSMD5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSME1", "ortholog_key": "PSME1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PTPA", "ortholog_key": "PTPA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SHTN1", "ortholog_key": "SHTN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ST13", "ortholog_key": "ST13"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TOM1", "ortholog_key": "TOM1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UBA6", "ortholog_key": "UBA6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UBA7", "ortholog_key": "UBA7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UBE2N", "ortholog_key": "UBE2N"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UBE2V1", "ortholog_key": "UBE2V1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UCHL3", "ortholog_key": "UCHL3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "USP14", "ortholog_key": "USP14"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "USP47", "ortholog_key": "USP47"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "VWA5A", "ortholog_key": "VWA5A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "YWHAZ", "ortholog_key": "YWHAZ"}] | Fewer than two remaining independent parent studies; directional core cannot be established | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| bidirectional_only | C | 10.1186/s12014-020-09307-5 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |  |  | 0 |  |  | 53 | [] | ["A2M", "ACTN4", "ANXA1", "AZGP1", "B2M", "C3", "C4BPA", "CASP14", "CBR1", "CFB", "CFH", "CFL1", "CLU", "CRISP3", "CST3", "CTSB", "CTSG", "DBNL", "DMBT1", "EZR", "FN1", "HNRNPK", "HRG", "HSPA8", "ITIH1", "KNG1", "KRT19", "LCN1", "LGALS3BP", "LRG1", "LTF", "LYZ", "MSLN", "MYL6", "NUCB2", "PHGDH", "PIGR", "PIP", "PLG", "PRDX6", "PSAP", "RNH1", "S100A14", "S100A9", "SLPI", "SPRR3", "TF", "TFF1", "TGM2", "TKT", "TXN", "YWHAB", "YWHAZ"] | [{"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "A2M", "ortholog_key": "A2M"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ACTN4", "ortholog_key": "ACTN4"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ANXA1", "ortholog_key": "ANXA1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "AZGP1", "ortholog_key": "AZGP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "B2M", "ortholog_key": "B2M"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "C3", "ortholog_key": "C3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "C4BPA", "ortholog_key": "C4BPA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CASP14", "ortholog_key": "CASP14"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CBR1", "ortholog_key": "CBR1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CFB", "ortholog_key": "CFB"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CFH", "ortholog_key": "CFH"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CFL1", "ortholog_key": "CFL1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CLU", "ortholog_key": "CLU"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CRISP3", "ortholog_key": "CRISP3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CST3", "ortholog_key": "CST3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CTSB", "ortholog_key": "CTSB"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CTSG", "ortholog_key": "CTSG"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DBNL", "ortholog_key": "DBNL"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DMBT1", "ortholog_key": "DMBT1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EZR", "ortholog_key": "EZR"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "FN1", "ortholog_key": "FN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HNRNPK", "ortholog_key": "HNRNPK"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HRG", "ortholog_key": "HRG"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HSPA8", "ortholog_key": "HSPA8"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ITIH1", "ortholog_key": "ITIH1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "KNG1", "ortholog_key": "KNG1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "KRT19", "ortholog_key": "KRT19"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LCN1", "ortholog_key": "LCN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LGALS3BP", "ortholog_key": "LGALS3BP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LRG1", "ortholog_key": "LRG1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LTF", "ortholog_key": "LTF"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LYZ", "ortholog_key": "LYZ"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MSLN", "ortholog_key": "MSLN"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MYL6", "ortholog_key": "MYL6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NUCB2", "ortholog_key": "NUCB2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PHGDH", "ortholog_key": "PHGDH"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PIGR", "ortholog_key": "PIGR"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PIP", "ortholog_key": "PIP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PLG", "ortholog_key": "PLG"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PRDX6", "ortholog_key": "PRDX6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSAP", "ortholog_key": "PSAP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RNH1", "ortholog_key": "RNH1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "S100A14", "ortholog_key": "S100A14"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "S100A9", "ortholog_key": "S100A9"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SLPI", "ortholog_key": "SLPI"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SPRR3", "ortholog_key": "SPRR3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TF", "ortholog_key": "TF"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TFF1", "ortholog_key": "TFF1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TGM2", "ortholog_key": "TGM2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TKT", "ortholog_key": "TKT"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TXN", "ortholog_key": "TXN"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "YWHAB", "ortholog_key": "YWHAB"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "YWHAZ", "ortholog_key": "YWHAZ"}] | Fewer than two remaining independent parent studies; directional core cannot be established | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| bidirectional_only | ALL | 10.1038/s41598-017-17536-2 | 3 | 2 | 8 | 4 | 4 | 4 | 0 | 0.5 | 0.75 | 0.25 | 0.5 | 117 | 0 | 0 | 7 | [] | ["CP", "LACRT", "ORM2", "S100A6", "S100A8", "SCGB1D1", "SCGB2A1"] | [{"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DISCORDANT", "before_status": "DISCORDANT", "human_gene_symbol": "APOD", "ortholog_key": "APOD"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "C3", "ortholog_key": "C3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CP", "ortholog_key": "CP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LACRT", "ortholog_key": "LACRT"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "LCN1", "ortholog_key": "LCN1"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "LGALS3BP", "ortholog_key": "LGALS3BP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ORM2", "ortholog_key": "ORM2"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "PIP", "ortholog_key": "PIP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "S100A6", "ortholog_key": "S100A6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "S100A8", "ortholog_key": "S100A8"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SCGB1D1", "ortholog_key": "SCGB1D1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SCGB2A1", "ortholog_key": "SCGB2A1"}] | LOSO of reported direction evidence only; missing/uncurated protein is not unchanged | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| bidirectional_only | ALL | 10.1186/s12014-020-09307-5 | 3 | 2 | 8 | 0 | 0 | 8 | 0 | 0 | 0 | 0 | 0 | 79 | 0 | 0 | 45 | [] | ["A2M", "ACTN4", "ANXA1", "AZGP1", "B2M", "C4BPA", "CASP14", "CFB", "CFH", "CLU", "CRISP3", "CST3", "CTSB", "CTSG", "DBNL", "DMBT1", "EZR", "FN1", "HNRNPK", "HRG", "HSPA8", "ITIH1", "KNG1", "KRT19", "LRG1", "LTF", "LYZ", "MSLN", "MYL6", "NUCB2", "PHGDH", "PLG", "PRDX6", "PSAP", "RNH1", "S100A14", "S100A9", "SLPI", "SPRR3", "TF", "TFF1", "TGM2", "TKT", "TXN", "YWHAB"] | [{"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "A2M", "ortholog_key": "A2M"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ACTN4", "ortholog_key": "ACTN4"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ANXA1", "ortholog_key": "ANXA1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "AZGP1", "ortholog_key": "AZGP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "B2M", "ortholog_key": "B2M"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "C3", "ortholog_key": "C3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "C4BPA", "ortholog_key": "C4BPA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CASP14", "ortholog_key": "CASP14"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "CBR1", "ortholog_key": "CBR1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CFB", "ortholog_key": "CFB"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CFH", "ortholog_key": "CFH"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "CFL1", "ortholog_key": "CFL1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CLU", "ortholog_key": "CLU"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CRISP3", "ortholog_key": "CRISP3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CST3", "ortholog_key": "CST3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CTSB", "ortholog_key": "CTSB"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CTSG", "ortholog_key": "CTSG"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DBNL", "ortholog_key": "DBNL"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DMBT1", "ortholog_key": "DMBT1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "EZR", "ortholog_key": "EZR"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "FN1", "ortholog_key": "FN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HNRNPK", "ortholog_key": "HNRNPK"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HRG", "ortholog_key": "HRG"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HSPA8", "ortholog_key": "HSPA8"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ITIH1", "ortholog_key": "ITIH1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "KNG1", "ortholog_key": "KNG1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "KRT19", "ortholog_key": "KRT19"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "LCN1", "ortholog_key": "LCN1"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "LGALS3BP", "ortholog_key": "LGALS3BP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LRG1", "ortholog_key": "LRG1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LTF", "ortholog_key": "LTF"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LYZ", "ortholog_key": "LYZ"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MSLN", "ortholog_key": "MSLN"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MYL6", "ortholog_key": "MYL6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NUCB2", "ortholog_key": "NUCB2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PHGDH", "ortholog_key": "PHGDH"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "PIGR", "ortholog_key": "PIGR"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "PIP", "ortholog_key": "PIP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PLG", "ortholog_key": "PLG"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PRDX6", "ortholog_key": "PRDX6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSAP", "ortholog_key": "PSAP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "RNH1", "ortholog_key": "RNH1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "S100A14", "ortholog_key": "S100A14"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "S100A9", "ortholog_key": "S100A9"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SLPI", "ortholog_key": "SLPI"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SPRR3", "ortholog_key": "SPRR3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TF", "ortholog_key": "TF"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TFF1", "ortholog_key": "TFF1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TGM2", "ortholog_key": "TGM2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TKT", "ortholog_key": "TKT"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TXN", "ortholog_key": "TXN"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "YWHAB", "ortholog_key": "YWHAB"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "YWHAZ", "ortholog_key": "YWHAZ"}] | LOSO of reported direction evidence only; missing/uncurated protein is not unchanged | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |
| bidirectional_only | ALL | 10.3390/ijms242015115 | 3 | 2 | 8 | 4 | 4 | 4 | 0 | 0.5 | 0.25 | 0.75 | 0.5 | 60 | 0 | 0 | 64 | [] | ["AARS1", "ACTR1A", "ARPC4", "ATP6V1E1", "CAPNS1", "CCT2", "CCT6A", "CCT8", "CD44", "CNDP2", "CORO1B", "CSE1L", "CTSS", "DCTN1", "DDI2", "DDX10", "DDX19B", "DNPEP", "DSC2", "ERAP1", "FKBP1A", "FUCA1", "GET3", "GIPC1", "GPX3", "GYG1", "HSP90AB1", "HUWE1", "HYOU1", "IPO5", "LDHA", "MYH14", "MYL12B", "NAMPT", "NHERF1", "NPC2", "NSF", "PABPC1", "PCBP2", "PITPNB", "PPP1R7", "PPP2R1A", "PPP3CA", "PRDX2", "PSMA1", "PSMA5", "PSMA7", "PSMB1", "PSMC5", "PSMD1", "PSMD5", "PSME1", "PTPA", "SHTN1", "ST13", "TOM1", "UBA6", "UBA7", "UBE2N", "UBE2V1", "UCHL3", "USP14", "USP47", "VWA5A"] | [{"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "AARS1", "ortholog_key": "AARS1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ACTR1A", "ortholog_key": "ACTR1A"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DISCORDANT", "before_status": "DISCORDANT", "human_gene_symbol": "APOD", "ortholog_key": "APOD"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ARPC4", "ortholog_key": "ARPC4"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ATP6V1E1", "ortholog_key": "ATP6V1E1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CAPNS1", "ortholog_key": "CAPNS1"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "CBR1", "ortholog_key": "CBR1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CCT2", "ortholog_key": "CCT2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CCT6A", "ortholog_key": "CCT6A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CCT8", "ortholog_key": "CCT8"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CD44", "ortholog_key": "CD44"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "CFL1", "ortholog_key": "CFL1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CNDP2", "ortholog_key": "CNDP2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CORO1B", "ortholog_key": "CORO1B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CSE1L", "ortholog_key": "CSE1L"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "CTSS", "ortholog_key": "CTSS"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DCTN1", "ortholog_key": "DCTN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDI2", "ortholog_key": "DDI2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDX10", "ortholog_key": "DDX10"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DDX19B", "ortholog_key": "DDX19B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DNPEP", "ortholog_key": "DNPEP"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "DSC2", "ortholog_key": "DSC2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ERAP1", "ortholog_key": "ERAP1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "FKBP1A", "ortholog_key": "FKBP1A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "FUCA1", "ortholog_key": "FUCA1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GET3", "ortholog_key": "GET3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GIPC1", "ortholog_key": "GIPC1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GPX3", "ortholog_key": "GPX3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "GYG1", "ortholog_key": "GYG1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HSP90AB1", "ortholog_key": "HSP90AB1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HUWE1", "ortholog_key": "HUWE1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "HYOU1", "ortholog_key": "HYOU1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "IPO5", "ortholog_key": "IPO5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "LDHA", "ortholog_key": "LDHA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MYH14", "ortholog_key": "MYH14"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "MYL12B", "ortholog_key": "MYL12B"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NAMPT", "ortholog_key": "NAMPT"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NHERF1", "ortholog_key": "NHERF1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "DOWN", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NPC2", "ortholog_key": "NPC2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "NSF", "ortholog_key": "NSF"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PABPC1", "ortholog_key": "PABPC1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PCBP2", "ortholog_key": "PCBP2"}, {"after_direction": "DOWN", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "DOWN", "before_status": "CONSISTENT_DOWN", "human_gene_symbol": "PIGR", "ortholog_key": "PIGR"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PITPNB", "ortholog_key": "PITPNB"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PPP1R7", "ortholog_key": "PPP1R7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PPP2R1A", "ortholog_key": "PPP2R1A"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PPP3CA", "ortholog_key": "PPP3CA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PRDX2", "ortholog_key": "PRDX2"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMA1", "ortholog_key": "PSMA1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMA5", "ortholog_key": "PSMA5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMA7", "ortholog_key": "PSMA7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMB1", "ortholog_key": "PSMB1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMC5", "ortholog_key": "PSMC5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMD1", "ortholog_key": "PSMD1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSMD5", "ortholog_key": "PSMD5"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PSME1", "ortholog_key": "PSME1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "PTPA", "ortholog_key": "PTPA"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "SHTN1", "ortholog_key": "SHTN1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "ST13", "ortholog_key": "ST13"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "TOM1", "ortholog_key": "TOM1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UBA6", "ortholog_key": "UBA6"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UBA7", "ortholog_key": "UBA7"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UBE2N", "ortholog_key": "UBE2N"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UBE2V1", "ortholog_key": "UBE2V1"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "UCHL3", "ortholog_key": "UCHL3"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "USP14", "ortholog_key": "USP14"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "USP47", "ortholog_key": "USP47"}, {"after_direction": "NOT_REPORTED", "after_status": "NOT_REPORTED", "before_direction": "UP", "before_status": "SINGLE_STUDY_ONLY", "human_gene_symbol": "VWA5A", "ortholog_key": "VWA5A"}, {"after_direction": "UP", "after_status": "SINGLE_STUDY_ONLY", "before_direction": "UP", "before_status": "CONSISTENT_UP", "human_gene_symbol": "YWHAZ", "ortholog_key": "YWHAZ"}] | LOSO of reported direction evidence only; missing/uncurated protein is not unchanged | Both core sets empty => Jaccard NA; no evaluable direction pair => flip count/fraction NA; lost reports counted separately |

LOSO中仅两篇研究支持的核心剔除一篇后无法继续满足≥2复现阈值，是设计限制，不能单独解释为生物学反转。双向发现限定敏感性见human_subtype_consensus.tsv。

## 跨物种检验

| scope_analysis | background | canine_group | target_group | analysis_role | universe_gene_count | canine_gene_count | target_gene_count | overlap_n | concordant_n | opposite_n | sign_concordance | null_valid_sign_replicates | permutation_B | seed | p_overlap_empirical | p_sign_empirical | p_overlap_hypergeom | p_sign_binomial | status | shared_gene_keys | nominal_min_n_all_concordant | min_exact_two_sided_p | nominal_max_power_upper_bound | design_power_p080 | fdr_overlap_empirical | fdr_sign_empirical | fdr_overlap_hypergeom | fdr_sign_binomial | fdr_family_size |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all_scopes | U_L1_baseline | Canine-KCS | A | primary | 131 | 4 | 2 | 0 | 0 | 0 |  | 594 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | U_L1_baseline | Canine-KCS | B | primary | 131 | 4 | 0 | 0 | 0 | 0 |  | 0 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | U_L1_baseline | Canine-KCS | C | primary | 131 | 4 | 5 | 2 | 1 | 1 | 0.5 | 1459 | 10000 | 20261216 | 0.00869913008699 | 0.345890410959 | 0.00682917628262 | 1 | TESTABLE | LTF;LYZ | 6 | 0.5 | 0 | 0 | 0.211478852115 | 1 | 0.211478852115 | 1 | 188 |
| all_scopes | U_L1_baseline | Canine-KCS | Canine-Diabetes | negative_control | 131 | 4 | 1 | 0 | 0 | 0 |  | 294 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | U_L1_baseline | Canine-CsA | A | exploratory | 131 | 0 | 2 | 0 | 0 | 0 |  | 0 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | U_L1_baseline | Canine-CsA | B | exploratory | 131 | 0 | 0 | 0 | 0 | 0 |  | 0 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | U_L1_baseline | Canine-CsA | C | exploratory | 131 | 0 | 5 | 0 | 0 | 0 |  | 0 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | U_L1_baseline | Canine-NonKCS-Control | A | exploratory | 131 | 1 | 2 | 0 | 0 | 0 |  | 146 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | U_L1_baseline | Canine-NonKCS-Control | B | exploratory | 131 | 1 | 0 | 0 | 0 | 0 |  | 0 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | U_L1_baseline | Canine-NonKCS-Control | C | exploratory | 131 | 1 | 5 | 0 | 0 | 0 |  | 400 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | Canine-KCS | A | primary | 127 | 4 | 2 | 0 | 0 | 0 |  | 634 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | Canine-KCS | B | primary | 127 | 4 | 0 | 0 | 0 | 0 |  | 0 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | Canine-KCS | C | primary | 127 | 4 | 5 | 2 | 1 | 1 | 0.5 | 1491 | 10000 | 20261216 | 0.00899910008999 | 0.359249329759 | 0.0072605440449 | 1 | TESTABLE | LTF;LYZ | 6 | 0.5 | 0 | 0 | 0.211478852115 | 1 | 0.211478852115 | 1 | 188 |
| all_scopes | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | Canine-KCS | Canine-Diabetes | negative_control | 127 | 4 | 1 | 0 | 0 | 0 |  | 295 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | Canine-CsA | A | exploratory | 127 | 0 | 2 | 0 | 0 | 0 |  | 0 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | Canine-CsA | B | exploratory | 127 | 0 | 0 | 0 | 0 | 0 |  | 0 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | Canine-CsA | C | exploratory | 127 | 0 | 5 | 0 | 0 | 0 |  | 0 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | Canine-NonKCS-Control | A | exploratory | 127 | 1 | 2 | 0 | 0 | 0 |  | 168 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | Canine-NonKCS-Control | B | exploratory | 127 | 1 | 0 | 0 | 0 | 0 |  | 0 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | Canine-NonKCS-Control | C | exploratory | 127 | 1 | 5 | 0 | 0 | 0 |  | 394 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | U_union | Canine-KCS | A | primary | 485 | 7 | 254 | 0 | 0 | 0 |  | 9935 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | U_union | Canine-KCS | B | primary | 485 | 7 | 75 | 0 | 0 | 0 |  | 6956 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | U_union | Canine-KCS | C | primary | 485 | 7 | 64 | 2 | 1 | 1 | 0.5 | 6205 | 10000 | 20261216 | 0.227377262274 | 0.678536899774 | 0.232888001088 | 1 | TESTABLE | LTF;LYZ | 6 | 0.5 | 0 | 0 | 1 | 1 | 1 | 1 | 188 |
| all_scopes | U_union | Canine-KCS | Canine-Diabetes | negative_control | 485 | 7 | 9 | 0 | 0 | 0 |  | 1247 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | U_union | Canine-CsA | A | exploratory | 485 | 2 | 254 | 0 | 0 | 0 |  | 7708 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | U_union | Canine-CsA | B | exploratory | 485 | 2 | 75 | 0 | 0 | 0 |  | 2816 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | U_union | Canine-CsA | C | exploratory | 485 | 2 | 64 | 0 | 0 | 0 |  | 2491 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | U_union | Canine-NonKCS-Control | A | exploratory | 485 | 9 | 254 | 1 | 0 | 1 | 0 | 9984 | 10000 | 20261216 | 0.998400159984 | 1 | 0.998839271978 | 1 | TESTABLE | LMNA | 6 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 188 |
| all_scopes | U_union | Canine-NonKCS-Control | B | exploratory | 485 | 9 | 75 | 0 | 0 | 0 |  | 7751 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | U_union | Canine-NonKCS-Control | C | exploratory | 485 | 9 | 64 | 0 | 0 | 0 |  | 7244 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | observed_strict_ortholog_union_identity_sensitivity | Canine-KCS | A | primary | 481 | 7 | 254 | 0 | 0 | 0 |  | 9960 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | observed_strict_ortholog_union_identity_sensitivity | Canine-KCS | B | primary | 481 | 7 | 75 | 0 | 0 | 0 |  | 6922 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | observed_strict_ortholog_union_identity_sensitivity | Canine-KCS | C | primary | 481 | 7 | 64 | 2 | 1 | 1 | 0.5 | 6398 | 10000 | 20261216 | 0.242375762424 | 0.662290982966 | 0.235901073044 | 1 | TESTABLE | LTF;LYZ | 6 | 0.5 | 0 | 0 | 1 | 1 | 1 | 1 | 188 |
| all_scopes | observed_strict_ortholog_union_identity_sensitivity | Canine-KCS | Canine-Diabetes | negative_control | 481 | 7 | 9 | 0 | 0 | 0 |  | 1183 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | observed_strict_ortholog_union_identity_sensitivity | Canine-CsA | A | exploratory | 481 | 2 | 254 | 0 | 0 | 0 |  | 7819 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | observed_strict_ortholog_union_identity_sensitivity | Canine-CsA | B | exploratory | 481 | 2 | 75 | 0 | 0 | 0 |  | 2983 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | observed_strict_ortholog_union_identity_sensitivity | Canine-CsA | C | exploratory | 481 | 2 | 64 | 0 | 0 | 0 |  | 2539 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | observed_strict_ortholog_union_identity_sensitivity | Canine-NonKCS-Control | A | exploratory | 481 | 9 | 254 | 1 | 0 | 1 | 0 | 9986 | 10000 | 20261216 | 0.998600139986 | 1 | 0.998933714282 | 1 | TESTABLE | LMNA | 6 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 188 |
| all_scopes | observed_strict_ortholog_union_identity_sensitivity | Canine-NonKCS-Control | B | exploratory | 481 | 9 | 75 | 0 | 0 | 0 |  | 7850 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| all_scopes | observed_strict_ortholog_union_identity_sensitivity | Canine-NonKCS-Control | C | exploratory | 481 | 9 | 64 | 0 | 0 | 0 |  | 7294 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | U_L1_baseline | Canine-KCS | A | primary | 131 | 4 | 1 | 0 | 0 | 0 |  | 313 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | U_L1_baseline | Canine-KCS | B | primary | 131 | 4 | 0 | 0 | 0 | 0 |  | 0 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | U_L1_baseline | Canine-KCS | C | primary | 131 | 4 | 4 | 2 | 1 | 1 | 0.5 | 1208 | 10000 | 20261216 | 0.00529947005299 | 0.246484698098 | 0.0041406922121 | 1 | TESTABLE | LTF;LYZ | 6 | 0.5 | 0 | 0 | 0.211478852115 | 1 | 0.211478852115 | 1 | 188 |
| bidirectional_only | U_L1_baseline | Canine-KCS | Canine-Diabetes | negative_control | 131 | 4 | 1 | 0 | 0 | 0 |  | 294 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | U_L1_baseline | Canine-CsA | A | exploratory | 131 | 0 | 1 | 0 | 0 | 0 |  | 0 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | U_L1_baseline | Canine-CsA | B | exploratory | 131 | 0 | 0 | 0 | 0 | 0 |  | 0 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | U_L1_baseline | Canine-CsA | C | exploratory | 131 | 0 | 4 | 0 | 0 | 0 |  | 0 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | U_L1_baseline | Canine-NonKCS-Control | A | exploratory | 131 | 1 | 1 | 0 | 0 | 0 |  | 75 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | U_L1_baseline | Canine-NonKCS-Control | B | exploratory | 131 | 1 | 0 | 0 | 0 | 0 |  | 0 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | U_L1_baseline | Canine-NonKCS-Control | C | exploratory | 131 | 1 | 4 | 0 | 0 | 0 |  | 331 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | Canine-KCS | A | primary | 127 | 4 | 1 | 0 | 0 | 0 |  | 336 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | Canine-KCS | B | primary | 127 | 4 | 0 | 0 | 0 | 0 |  | 0 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | Canine-KCS | C | primary | 127 | 4 | 4 | 2 | 1 | 1 | 0.5 | 1227 | 10000 | 20261216 | 0.00509949005099 | 0.259771986971 | 0.0044037398551 | 1 | TESTABLE | LTF;LYZ | 6 | 0.5 | 0 | 0 | 0.211478852115 | 1 | 0.211478852115 | 1 | 188 |
| bidirectional_only | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | Canine-KCS | Canine-Diabetes | negative_control | 127 | 4 | 1 | 0 | 0 | 0 |  | 295 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | Canine-CsA | A | exploratory | 127 | 0 | 1 | 0 | 0 | 0 |  | 0 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | Canine-CsA | B | exploratory | 127 | 0 | 0 | 0 | 0 | 0 |  | 0 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | Canine-CsA | C | exploratory | 127 | 0 | 4 | 0 | 0 | 0 |  | 0 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | Canine-NonKCS-Control | A | exploratory | 127 | 1 | 1 | 0 | 0 | 0 |  | 84 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | Canine-NonKCS-Control | B | exploratory | 127 | 1 | 0 | 0 | 0 | 0 |  | 0 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | Canine-NonKCS-Control | C | exploratory | 127 | 1 | 4 | 0 | 0 | 0 |  | 317 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | U_union | Canine-KCS | A | primary | 485 | 7 | 12 | 0 | 0 | 0 |  | 1571 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | U_union | Canine-KCS | B | primary | 485 | 7 | 69 | 0 | 0 | 0 |  | 6675 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | U_union | Canine-KCS | C | primary | 485 | 7 | 53 | 2 | 1 | 1 | 0.5 | 5485 | 10000 | 20261216 | 0.168383161684 | 0.656398104265 | 0.172222469121 | 1 | TESTABLE | LTF;LYZ | 6 | 0.5 | 0 | 0 | 1 | 1 | 1 | 1 | 188 |
| bidirectional_only | U_union | Canine-KCS | Canine-Diabetes | negative_control | 485 | 7 | 9 | 0 | 0 | 0 |  | 1247 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | U_union | Canine-CsA | A | exploratory | 485 | 2 | 12 | 0 | 0 | 0 |  | 496 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | U_union | Canine-CsA | B | exploratory | 485 | 2 | 69 | 0 | 0 | 0 |  | 2608 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | U_union | Canine-CsA | C | exploratory | 485 | 2 | 53 | 0 | 0 | 0 |  | 2043 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | U_union | Canine-NonKCS-Control | A | exploratory | 485 | 9 | 12 | 0 | 0 | 0 |  | 2069 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | U_union | Canine-NonKCS-Control | B | exploratory | 485 | 9 | 69 | 0 | 0 | 0 |  | 7444 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | U_union | Canine-NonKCS-Control | C | exploratory | 485 | 9 | 53 | 0 | 0 | 0 |  | 6523 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | observed_strict_ortholog_union_identity_sensitivity | Canine-KCS | A | primary | 481 | 7 | 12 | 0 | 0 | 0 |  | 1629 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | observed_strict_ortholog_union_identity_sensitivity | Canine-KCS | B | primary | 481 | 7 | 69 | 0 | 0 | 0 |  | 6612 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | observed_strict_ortholog_union_identity_sensitivity | Canine-KCS | C | primary | 481 | 7 | 53 | 2 | 1 | 1 | 0.5 | 5697 | 10000 | 20261216 | 0.180881911809 | 0.643559143559 | 0.174568726226 | 1 | TESTABLE | LTF;LYZ | 6 | 0.5 | 0 | 0 | 1 | 1 | 1 | 1 | 188 |
| bidirectional_only | observed_strict_ortholog_union_identity_sensitivity | Canine-KCS | Canine-Diabetes | negative_control | 481 | 7 | 9 | 0 | 0 | 0 |  | 1183 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | observed_strict_ortholog_union_identity_sensitivity | Canine-CsA | A | exploratory | 481 | 2 | 12 | 0 | 0 | 0 |  | 537 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | observed_strict_ortholog_union_identity_sensitivity | Canine-CsA | B | exploratory | 481 | 2 | 69 | 0 | 0 | 0 |  | 2752 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | observed_strict_ortholog_union_identity_sensitivity | Canine-CsA | C | exploratory | 481 | 2 | 53 | 0 | 0 | 0 |  | 2141 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | observed_strict_ortholog_union_identity_sensitivity | Canine-NonKCS-Control | A | exploratory | 481 | 9 | 12 | 0 | 0 | 0 |  | 2005 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | observed_strict_ortholog_union_identity_sensitivity | Canine-NonKCS-Control | B | exploratory | 481 | 9 | 69 | 0 | 0 | 0 |  | 7533 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |
| bidirectional_only | observed_strict_ortholog_union_identity_sensitivity | Canine-NonKCS-Control | C | exploratory | 481 | 9 | 53 | 0 | 0 | 0 |  | 6604 | 10000 | 20261216 | 1 |  | 1 |  | OVERLAP_TESTABLE_SIGN_UNDEFINED_ZERO_OVERLAP |  | 6 |  |  |  | 1 |  | 1 |  | 188 |

## ADDE−EDE直接差值检验

| scope_analysis | background | contrast | sign_delta_A_minus_B | overlap_delta_A_minus_B | A_overlap_n | B_overlap_n | p_sign_delta_empirical | p_overlap_delta_empirical | null_valid_paired_sign_replicates | permutation_B | seed | status | fdr_sign_delta_empirical | fdr_overlap_delta_empirical | fdr_family_size |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all_scopes | U_L1_baseline | KCS_to_A_minus_KCS_to_B |  | 0 | 0 | 0 |  | 1 | 0 | 10000 | 20261216 | OVERLAP_DELTA_TESTABLE_SIGN_DELTA_UNDEFINED |  | 1 | 188 |
| all_scopes | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | KCS_to_A_minus_KCS_to_B |  | 0 | 0 | 0 |  | 1 | 0 | 10000 | 20261216 | OVERLAP_DELTA_TESTABLE_SIGN_DELTA_UNDEFINED |  | 1 | 188 |
| all_scopes | U_union | KCS_to_A_minus_KCS_to_B |  | 0 | 0 | 0 |  | 0.953504649535 | 6900 | 10000 | 20261216 | OVERLAP_DELTA_TESTABLE_SIGN_DELTA_UNDEFINED |  | 1 | 188 |
| all_scopes | observed_strict_ortholog_union_identity_sensitivity | KCS_to_A_minus_KCS_to_B |  | 0 | 0 | 0 |  | 0.956204379562 | 6885 | 10000 | 20261216 | OVERLAP_DELTA_TESTABLE_SIGN_DELTA_UNDEFINED |  | 1 | 188 |
| bidirectional_only | U_L1_baseline | KCS_to_A_minus_KCS_to_B |  | 0 | 0 | 0 |  | 1 | 0 | 10000 | 20261216 | OVERLAP_DELTA_TESTABLE_SIGN_DELTA_UNDEFINED |  | 1 | 188 |
| bidirectional_only | L1_baseline_observed_strict_ortholog_union_identity_sensitivity | KCS_to_A_minus_KCS_to_B |  | 0 | 0 | 0 |  | 1 | 0 | 10000 | 20261216 | OVERLAP_DELTA_TESTABLE_SIGN_DELTA_UNDEFINED |  | 1 | 188 |
| bidirectional_only | U_union | KCS_to_A_minus_KCS_to_B |  | 0 | 0 | 0 |  | 0.398560143986 | 1023 | 10000 | 20261216 | OVERLAP_DELTA_TESTABLE_SIGN_DELTA_UNDEFINED |  | 1 | 188 |
| bidirectional_only | observed_strict_ortholog_union_identity_sensitivity | KCS_to_A_minus_KCS_to_B |  | 0 | 0 | 0 |  | 0.404359564044 | 1026 | 10000 | 20261216 | OVERLAP_DELTA_TESTABLE_SIGN_DELTA_UNDEFINED |  | 1 | 188 |

零重叠的方向率和方向检验为NA；NA不是阴性检验。名义显著的重叠只表明选定背景下的集合富集，不表明同向或临床可迁移。所有预设与敏感性检验共同BH，精确检验保留。

## 逐蛋白与采样

逐蛋白完整证据见cross_species_gene_matrix.tsv，方法比较见sampling_confounding_audit.tsv；未列入方法比较的蛋白不被判为无采样效应。Ritchoo的胶图不提供个体级强度，不能开展未报告的定量去混杂。

## 区室与浓度–通量

{
  "task": "Gate1.4 Compartment / concentration-flow proxy decoupling",
  "annotation_rules": {
    "version": "1.0",
    "allowed_fields": [
      "SUBCELLULAR LOCATION",
      "TISSUE SPECIFICITY",
      "KEYWORD"
    ],
    "regex": {
      "Plasma": "\\b(?:blood\\s+plasma|serum|plasma(?!\\s+(?:membrane|cell|cells|membranes)\\b))\\b",
      "Lacrimal": "\\b(?:lacrimal|lachrymal|lachrimal|tear|tears|tear[- ]film)\\b",
      "Ocular": "\\b(?:ocular|cornea|corneal|conjunctiva|conjunctival|meibomian|eye|eyes|retina|retinal|lens|lenses)\\b"
    },
    "case_insensitive": true,
    "gene_symbol_hardcoding": false,
    "priority_for_single_display": [
      "Lacrimal",
      "Ocular",
      "Plasma",
      "Other"
    ],
    "statistics_membership": "Full multi-label set; display priority does not alter counts. Plasma and Lacrimal memberships can overlap.",
    "Other_definition": "No explicit rule match or missing cached entry; not evidence of absent secretion.",
    "Lacrimal_definition": "Explicit lacrimal/lachrymal or tear-fluid association; presence in tears alone is not exclusive lacrimal-gland production.",
    "Plasma_definition": "Explicit plasma/serum association, which may include disease-associated detection; not proof of serum leakage.",
    "cross_species_limit": "Human ortholog associations are annotation transfer only, never measured canine expression or proven tissue origin.",
    "source_for_strict": "human_canonical_uniprot; Tier1/Tier2 gene-level orthology including one:many/cardinality-unspecified, relations retained",
    "source_for_nonstrict_L2": "Native canonical protein/raw single accession only; descriptive layer excluded from strict statistical comparisons"
  },
  "input_counts": {
    "selected_annotation_rows": 420,
    "strict_rows": 419,
    "L2_total_rows": 19,
    "L2_nonstrict_descriptive_rows": 1,
    "human_strict_rows": 401,
    "multi_label_rows": 5
  },
  "group_summaries": [
    {
      "group_type": "cohort",
      "group_id": "GVHD2020_TableS3",
      "source_cohort_ids": [
        "GVHD2020_TableS3"
      ],
      "strict_reported_gene_n": 53,
      "unambiguous_direction_gene_n": 53,
      "direction_conflicted_gene_keys": [],
      "n_up": 33,
      "n_down": 20,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [
        "FN1",
        "LGALS3BP",
        "LTF"
      ],
      "non_one2one_gene_keys": [
        "AZGP1",
        "C4BPA",
        "CFH",
        "CFL1",
        "CST3",
        "DMBT1",
        "ITIH1",
        "KRT19",
        "LGALS3BP",
        "PHGDH",
        "PLG",
        "TF",
        "TXN"
      ],
      "eligible_gene_keys": [
        "A2M",
        "ACTN4",
        "ANXA1",
        "AZGP1",
        "B2M",
        "C3",
        "C4BPA",
        "CASP14",
        "CBR1",
        "CFB",
        "CFH",
        "CFL1",
        "CLU",
        "CRISP3",
        "CST3",
        "CTSB",
        "CTSG",
        "DBNL",
        "DMBT1",
        "EZR",
        "FN1",
        "HNRNPK",
        "HRG",
        "HSPA8",
        "ITIH1",
        "KNG1",
        "KRT19",
        "LCN1",
        "LGALS3BP",
        "LRG1",
        "LTF",
        "LYZ",
        "MSLN",
        "MYL6",
        "NUCB2",
        "PHGDH",
        "PIGR",
        "PIP",
        "PLG",
        "PRDX6",
        "PSAP",
        "RNH1",
        "S100A14",
        "S100A9",
        "SLPI",
        "SPRR3",
        "TF",
        "TFF1",
        "TGM2",
        "TKT",
        "TXN",
        "YWHAB",
        "YWHAZ"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 33,
          "focal_label_n": 11,
          "focal_ratio": 0.3333333333333333,
          "opposite_n": 20,
          "opposite_label_n": 7,
          "table_2x2": [
            [
              11,
              22
            ],
            [
              7,
              13
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": 0.9285714285714286,
          "p_value": 0.6660358485290122,
          "q_value": 0.8775946632494377,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "0.9285714285714286"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 20,
          "focal_label_n": 4,
          "focal_ratio": 0.2,
          "opposite_n": 33,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              4,
              16
            ],
            [
              0,
              33
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": 0.016545718432510886,
          "q_value": 0.07721335268505079,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "inf"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation."
    },
    {
      "group_type": "cohort",
      "group_id": "Jung2017_TF_MRM",
      "source_cohort_ids": [
        "Jung2017_TF_MRM"
      ],
      "strict_reported_gene_n": 3,
      "unambiguous_direction_gene_n": 3,
      "direction_conflicted_gene_keys": [],
      "n_up": 3,
      "n_down": 0,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [],
      "non_one2one_gene_keys": [],
      "eligible_gene_keys": [
        "GAA",
        "NQO1",
        "VCP"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 3,
          "focal_label_n": 0,
          "focal_ratio": 0.0,
          "opposite_n": 0,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              0,
              3
            ],
            [
              0,
              0
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": null,
          "q_value": null,
          "test_status": "NA_ONE_DIRECTION_OR_EMPTY_TABLE"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 0,
          "focal_label_n": 0,
          "focal_ratio": null,
          "opposite_n": 3,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              0,
              0
            ],
            [
              0,
              3
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": null,
          "q_value": null,
          "test_status": "NA_ONE_DIRECTION_OR_EMPTY_TABLE"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation."
    },
    {
      "group_type": "cohort",
      "group_id": "MGD2023_LFQ",
      "source_cohort_ids": [
        "MGD2023_LFQ"
      ],
      "strict_reported_gene_n": 69,
      "unambiguous_direction_gene_n": 69,
      "direction_conflicted_gene_keys": [],
      "n_up": 58,
      "n_down": 11,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [],
      "non_one2one_gene_keys": [
        "ATP6V1E1",
        "CFL1",
        "DDI2",
        "FKBP1A",
        "HSP90AB1",
        "LDHA",
        "MYL12B",
        "NPC2",
        "PSMA1",
        "PSMB1",
        "PSMD5",
        "PSME1"
      ],
      "eligible_gene_keys": [
        "AARS1",
        "ACTR1A",
        "APOD",
        "ARPC4",
        "ATP6V1E1",
        "CAPNS1",
        "CBR1",
        "CCT2",
        "CCT6A",
        "CCT8",
        "CD44",
        "CFL1",
        "CNDP2",
        "CORO1B",
        "CSE1L",
        "CTSS",
        "DCTN1",
        "DDI2",
        "DDX10",
        "DDX19B",
        "DNPEP",
        "DSC2",
        "ERAP1",
        "FKBP1A",
        "FUCA1",
        "GET3",
        "GIPC1",
        "GPX3",
        "GYG1",
        "HSP90AB1",
        "HUWE1",
        "HYOU1",
        "IPO5",
        "LDHA",
        "MYH14",
        "MYL12B",
        "NAMPT",
        "NHERF1",
        "NPC2",
        "NSF",
        "PABPC1",
        "PCBP2",
        "PIGR",
        "PITPNB",
        "PPP1R7",
        "PPP2R1A",
        "PPP3CA",
        "PRDX2",
        "PSMA1",
        "PSMA5",
        "PSMA7",
        "PSMB1",
        "PSMC5",
        "PSMD1",
        "PSMD5",
        "PSME1",
        "PTPA",
        "SHTN1",
        "ST13",
        "TOM1",
        "UBA6",
        "UBA7",
        "UBE2N",
        "UBE2V1",
        "UCHL3",
        "USP14",
        "USP47",
        "VWA5A",
        "YWHAZ"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 58,
          "focal_label_n": 1,
          "focal_ratio": 0.017241379310344827,
          "opposite_n": 11,
          "opposite_label_n": 1,
          "table_2x2": [
            [
              1,
              57
            ],
            [
              1,
              10
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": 0.17543859649122806,
          "p_value": 0.9765558397271952,
          "q_value": 1.0,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "0.17543859649122806"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 11,
          "focal_label_n": 1,
          "focal_ratio": 0.09090909090909091,
          "opposite_n": 58,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              1,
              10
            ],
            [
              0,
              58
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": 0.15942028985507245,
          "q_value": 0.2986666666666667,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "inf"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation."
    },
    {
      "group_type": "cohort",
      "group_id": "Perumal2016_DRYaq",
      "source_cohort_ids": [
        "Perumal2016_DRYaq"
      ],
      "strict_reported_gene_n": 9,
      "unambiguous_direction_gene_n": 9,
      "direction_conflicted_gene_keys": [],
      "n_up": 6,
      "n_down": 3,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [],
      "non_one2one_gene_keys": [
        "DMBT1",
        "ENO1",
        "ORM1",
        "SCGB2A1",
        "TF"
      ],
      "eligible_gene_keys": [
        "DMBT1",
        "ENO1",
        "ORM1",
        "PEBP1",
        "S100A8",
        "S100A9",
        "SCGB2A1",
        "TF",
        "ZG16B"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 6,
          "focal_label_n": 4,
          "focal_ratio": 0.6666666666666666,
          "opposite_n": 3,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              4,
              2
            ],
            [
              0,
              3
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": 0.11904761904761903,
          "q_value": 0.2828282828282829,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "inf"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 3,
          "focal_label_n": 0,
          "focal_ratio": 0.0,
          "opposite_n": 6,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              0,
              3
            ],
            [
              0,
              6
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": null,
          "q_value": null,
          "test_status": "NA_NO_COMPARTMENT_VARIATION"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation."
    },
    {
      "group_type": "cohort",
      "group_id": "Perumal2016_DRYaqlip",
      "source_cohort_ids": [
        "Perumal2016_DRYaqlip"
      ],
      "strict_reported_gene_n": 11,
      "unambiguous_direction_gene_n": 11,
      "direction_conflicted_gene_keys": [],
      "n_up": 7,
      "n_down": 4,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [],
      "non_one2one_gene_keys": [
        "DMBT1",
        "ENO1",
        "LACRT",
        "ORM1",
        "SCGB2A1",
        "TF"
      ],
      "eligible_gene_keys": [
        "ALDH3A1",
        "DMBT1",
        "ENO1",
        "LACRT",
        "ORM1",
        "PEBP1",
        "S100A8",
        "S100A9",
        "SCGB2A1",
        "TF",
        "ZG16B"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 7,
          "focal_label_n": 4,
          "focal_ratio": 0.5714285714285714,
          "opposite_n": 4,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              4,
              3
            ],
            [
              0,
              4
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": 0.10606060606060606,
          "q_value": 0.2828282828282829,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "inf"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 4,
          "focal_label_n": 1,
          "focal_ratio": 0.25,
          "opposite_n": 7,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              1,
              3
            ],
            [
              0,
              7
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": 0.3636363636363636,
          "q_value": 0.5989304812834223,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "inf"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation."
    },
    {
      "group_type": "cohort",
      "group_id": "Perumal2016_DRYlip",
      "source_cohort_ids": [
        "Perumal2016_DRYlip"
      ],
      "strict_reported_gene_n": 3,
      "unambiguous_direction_gene_n": 3,
      "direction_conflicted_gene_keys": [],
      "n_up": 2,
      "n_down": 1,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [],
      "non_one2one_gene_keys": [],
      "eligible_gene_keys": [
        "S100A8",
        "S100A9",
        "ZG16B"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 2,
          "focal_label_n": 2,
          "focal_ratio": 1.0,
          "opposite_n": 1,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              2,
              0
            ],
            [
              0,
              1
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": 0.3333333333333333,
          "q_value": 0.5833333333333333,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "inf"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 1,
          "focal_label_n": 0,
          "focal_ratio": 0.0,
          "opposite_n": 2,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              0,
              1
            ],
            [
              0,
              2
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": null,
          "q_value": null,
          "test_status": "NA_NO_COMPARTMENT_VARIATION"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation."
    },
    {
      "group_type": "cohort",
      "group_id": "Soria2017_DE",
      "source_cohort_ids": [
        "Soria2017_DE"
      ],
      "strict_reported_gene_n": 12,
      "unambiguous_direction_gene_n": 12,
      "direction_conflicted_gene_keys": [],
      "n_up": 6,
      "n_down": 6,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [
        "LGALS3BP"
      ],
      "non_one2one_gene_keys": [
        "LACRT",
        "LGALS3BP",
        "ORM2",
        "SCGB1D1",
        "SCGB2A1"
      ],
      "eligible_gene_keys": [
        "APOD",
        "C3",
        "CP",
        "LACRT",
        "LCN1",
        "LGALS3BP",
        "ORM2",
        "PIP",
        "S100A6",
        "S100A8",
        "SCGB1D1",
        "SCGB2A1"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 6,
          "focal_label_n": 4,
          "focal_ratio": 0.6666666666666666,
          "opposite_n": 6,
          "opposite_label_n": 1,
          "table_2x2": [
            [
              4,
              2
            ],
            [
              1,
              5
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": 10.0,
          "p_value": 0.12121212121212123,
          "q_value": 0.2828282828282829,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "10.0"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 6,
          "focal_label_n": 5,
          "focal_ratio": 0.8333333333333334,
          "opposite_n": 6,
          "opposite_label_n": 1,
          "table_2x2": [
            [
              5,
              1
            ],
            [
              1,
              5
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": 25.0,
          "p_value": 0.04004329004329004,
          "q_value": 0.14015151515151514,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "25.0"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation."
    },
    {
      "group_type": "cohort",
      "group_id": "Soria2017_MGD",
      "source_cohort_ids": [
        "Soria2017_MGD"
      ],
      "strict_reported_gene_n": 3,
      "unambiguous_direction_gene_n": 3,
      "direction_conflicted_gene_keys": [],
      "n_up": 3,
      "n_down": 0,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [],
      "non_one2one_gene_keys": [
        "ORM1"
      ],
      "eligible_gene_keys": [
        "ANXA1",
        "CLU",
        "ORM1"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 3,
          "focal_label_n": 3,
          "focal_ratio": 1.0,
          "opposite_n": 0,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              3,
              0
            ],
            [
              0,
              0
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": null,
          "q_value": null,
          "test_status": "NA_ONE_DIRECTION_OR_EMPTY_TABLE"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 0,
          "focal_label_n": 0,
          "focal_ratio": null,
          "opposite_n": 3,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              0,
              0
            ],
            [
              0,
              3
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": null,
          "q_value": null,
          "test_status": "NA_ONE_DIRECTION_OR_EMPTY_TABLE"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation."
    },
    {
      "group_type": "cohort",
      "group_id": "Sussadee2021_CsA",
      "source_cohort_ids": [
        "Sussadee2021_CsA"
      ],
      "strict_reported_gene_n": 2,
      "unambiguous_direction_gene_n": 2,
      "direction_conflicted_gene_keys": [],
      "n_up": 0,
      "n_down": 2,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [],
      "non_one2one_gene_keys": [],
      "eligible_gene_keys": [
        "HSPB1",
        "S100A12"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 0,
          "focal_label_n": 0,
          "focal_ratio": null,
          "opposite_n": 2,
          "opposite_label_n": 2,
          "table_2x2": [
            [
              0,
              0
            ],
            [
              2,
              0
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": null,
          "q_value": null,
          "test_status": "NA_ONE_DIRECTION_OR_EMPTY_TABLE"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 2,
          "focal_label_n": 0,
          "focal_ratio": 0.0,
          "opposite_n": 0,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              0,
              2
            ],
            [
              0,
              0
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": null,
          "q_value": null,
          "test_status": "NA_ONE_DIRECTION_OR_EMPTY_TABLE"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation."
    },
    {
      "group_type": "cohort",
      "group_id": "Sussadee2021_KCS",
      "source_cohort_ids": [
        "Sussadee2021_KCS"
      ],
      "strict_reported_gene_n": 5,
      "unambiguous_direction_gene_n": 5,
      "direction_conflicted_gene_keys": [],
      "n_up": 4,
      "n_down": 1,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [],
      "non_one2one_gene_keys": [
        "KRT1",
        "KRT5"
      ],
      "eligible_gene_keys": [
        "HSPB1",
        "KRT1",
        "KRT5",
        "LYZ",
        "S100A12"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 4,
          "focal_label_n": 2,
          "focal_ratio": 0.5,
          "opposite_n": 1,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              2,
              2
            ],
            [
              0,
              1
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": 0.5999999999999999,
          "q_value": 0.8775946632494377,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "inf"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 1,
          "focal_label_n": 0,
          "focal_ratio": 0.0,
          "opposite_n": 4,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              0,
              1
            ],
            [
              0,
              4
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": null,
          "q_value": null,
          "test_status": "NA_NO_COMPARTMENT_VARIATION"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation."
    },
    {
      "group_type": "cohort",
      "group_id": "Winiarczyk2020_diabetes",
      "source_cohort_ids": [
        "Winiarczyk2020_diabetes"
      ],
      "strict_reported_gene_n": 9,
      "unambiguous_direction_gene_n": 9,
      "direction_conflicted_gene_keys": [],
      "n_up": 1,
      "n_down": 8,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [],
      "non_one2one_gene_keys": [
        "SERPINB3"
      ],
      "eligible_gene_keys": [
        "FLOT1",
        "GCC2",
        "LMNA",
        "PARP12",
        "PI4K2A",
        "PMCH",
        "SERPINB3",
        "SRCIN1",
        "TTC36"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 1,
          "focal_label_n": 0,
          "focal_ratio": 0.0,
          "opposite_n": 8,
          "opposite_label_n": 1,
          "table_2x2": [
            [
              0,
              1
            ],
            [
              1,
              7
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": 0.0,
          "p_value": 1.0,
          "q_value": 1.0,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "0.0"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 8,
          "focal_label_n": 0,
          "focal_ratio": 0.0,
          "opposite_n": 1,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              0,
              8
            ],
            [
              0,
              1
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": null,
          "q_value": null,
          "test_status": "NA_NO_COMPARTMENT_VARIATION"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation."
    },
    {
      "group_type": "cohort",
      "group_id": "Yogo2026_KCS_direction",
      "source_cohort_ids": [
        "Yogo2026_KCS_direction"
      ],
      "strict_reported_gene_n": 2,
      "unambiguous_direction_gene_n": 2,
      "direction_conflicted_gene_keys": [],
      "n_up": 2,
      "n_down": 0,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [
        "LTF"
      ],
      "non_one2one_gene_keys": [],
      "eligible_gene_keys": [
        "ALB",
        "LTF"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 2,
          "focal_label_n": 2,
          "focal_ratio": 1.0,
          "opposite_n": 0,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              2,
              0
            ],
            [
              0,
              0
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": null,
          "q_value": null,
          "test_status": "NA_ONE_DIRECTION_OR_EMPTY_TABLE"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 0,
          "focal_label_n": 0,
          "focal_ratio": null,
          "opposite_n": 2,
          "opposite_label_n": 1,
          "table_2x2": [
            [
              0,
              0
            ],
            [
              1,
              1
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": null,
          "q_value": null,
          "test_status": "NA_ONE_DIRECTION_OR_EMPTY_TABLE"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation."
    },
    {
      "group_type": "cohort",
      "group_id": "pSS2017_tears",
      "source_cohort_ids": [
        "pSS2017_tears"
      ],
      "strict_reported_gene_n": 5,
      "unambiguous_direction_gene_n": 5,
      "direction_conflicted_gene_keys": [],
      "n_up": 5,
      "n_down": 0,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [],
      "non_one2one_gene_keys": [
        "PRDX3"
      ],
      "eligible_gene_keys": [
        "ACO2",
        "APEX1",
        "CPNE1",
        "LMO7",
        "PRDX3"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 5,
          "focal_label_n": 0,
          "focal_ratio": 0.0,
          "opposite_n": 0,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              0,
              5
            ],
            [
              0,
              0
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": null,
          "q_value": null,
          "test_status": "NA_ONE_DIRECTION_OR_EMPTY_TABLE"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 0,
          "focal_label_n": 0,
          "focal_ratio": null,
          "opposite_n": 5,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              0,
              0
            ],
            [
              0,
              5
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": null,
          "q_value": null,
          "test_status": "NA_ONE_DIRECTION_OR_EMPTY_TABLE"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation."
    },
    {
      "group_type": "cohort",
      "group_id": "pSS2019_tears_selected",
      "source_cohort_ids": [
        "pSS2019_tears_selected"
      ],
      "strict_reported_gene_n": 233,
      "unambiguous_direction_gene_n": 233,
      "direction_conflicted_gene_keys": [],
      "n_up": 233,
      "n_down": 0,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [],
      "non_one2one_gene_keys": [
        "AIMP1",
        "ATP5F1A",
        "ATP6V1E1",
        "CCT7",
        "DCTN2",
        "DDX19A",
        "DDX6",
        "ECH1",
        "EFHD2",
        "EIF2S3",
        "EIF3C",
        "EIF3L",
        "EPPK1",
        "EVPL",
        "FGA",
        "GNAO1",
        "HINT1",
        "HNRNPA1",
        "HNRNPA3",
        "HPRT1",
        "IFI16",
        "LDHB",
        "MDH2",
        "MTHFD1",
        "MX1",
        "PSMA1",
        "PSMC1",
        "PSMD4",
        "PSMD5",
        "RPL18",
        "RPS14",
        "YBX1"
      ],
      "eligible_gene_keys": [
        "ACO2",
        "ACY1",
        "AHNAK",
        "AIMP1",
        "ALDH1L1",
        "ALDOC",
        "ANXA6",
        "ANXA9",
        "AP1B1",
        "AP2A2",
        "ARHGAP1",
        "ARL3",
        "ATP5F1A",
        "ATP6V1E1",
        "BAX",
        "BCAS1",
        "BDH2",
        "CASP7",
        "CAST",
        "CCDC6",
        "CCT4",
        "CCT5",
        "CCT6A",
        "CCT7",
        "CCT8",
        "CIRBP",
        "CNOT12",
        "COPA",
        "COPG1",
        "CORO1B",
        "CRABP2",
        "CTNNA1",
        "CYFIP1",
        "DARS1",
        "DCTN1",
        "DCTN2",
        "DDAH2",
        "DDX1",
        "DDX17",
        "DDX19A",
        "DDX39B",
        "DDX3X",
        "DDX6",
        "DERA",
        "DHX9",
        "DIAPH1",
        "DNM2",
        "DPYD",
        "DSG2",
        "DYNC1H1",
        "ECH1",
        "ECHS1",
        "EFHD2",
        "EHD1",
        "EIF2S3",
        "EIF3A",
        "EIF3C",
        "EIF3I",
        "EIF3L",
        "EML4",
        "ENSA",
        "EPB41L1",
        "EPPK1",
        "EPRS1",
        "EPS8L2",
        "ETF1",
        "EVPL",
        "FAM114A1",
        "FGA",
        "FLII",
        "FLNB",
        "GALK1",
        "GCN1",
        "GFPT1",
        "GLO1",
        "GLRX",
        "GNAO1",
        "GPD1L",
        "GPX1",
        "GSPT1",
        "HDDC2",
        "HDHD2",
        "HDLBP",
        "HINT1",
        "HK1",
        "HNRNPA1",
        "HNRNPA2B1",
        "HNRNPA3",
        "HNRNPF",
        "HNRNPM",
        "HNRNPU",
        "HP1BP3",
        "HPRT1",
        "HSP90B1",
        "HSPA4",
        "HSPA9",
        "HUWE1",
        "IFI16",
        "ILF2",
        "ILF3",
        "IMPA1",
        "IMPDH2",
        "IPO7",
        "IQGAP1",
        "JUP",
        "KARS1",
        "KHSRP",
        "KIF5B",
        "KYNU",
        "LASP1",
        "LDHB",
        "LMNA",
        "LMO7",
        "LRBA",
        "LRRC47",
        "LRRFIP1",
        "MAT2A",
        "MAT2B",
        "MDH2",
        "ME1",
        "MPI",
        "MTHFD1",
        "MVP",
        "MX1",
        "MYH14",
        "MYO6",
        "NECTIN4",
        "NEDD8",
        "NIBAN2",
        "NSF",
        "NT5C",
        "NT5C3A",
        "NUCLEOLIN",
        "NUDT5",
        "OPLAH",
        "OSBP",
        "OTUB1",
        "OXSR1",
        "PA2G4",
        "PAK2",
        "PARK7",
        "PDCD4",
        "PDIA4",
        "PFDN2",
        "PGM2",
        "PIN1",
        "PLEC",
        "PLIN3",
        "PLS1",
        "PNP",
        "PPL",
        "PPP1CB",
        "PRKDC",
        "PSMA1",
        "PSMC1",
        "PSMC2",
        "PSMC5",
        "PSMD11",
        "PSMD13",
        "PSMD14",
        "PSMD2",
        "PSMD3",
        "PSMD4",
        "PSMD5",
        "PYCARD",
        "QARS1",
        "RAB25",
        "RAB7A",
        "RARS1",
        "RCC1",
        "RPL11",
        "RPL13",
        "RPL18",
        "RPL6",
        "RPL7",
        "RPL7A",
        "RPLP2",
        "RPS13",
        "RPS14",
        "RPS6KA3",
        "RPS7",
        "RPS9",
        "RRBP1",
        "RTRAF",
        "RUVBL1",
        "S100A9",
        "S100P",
        "SCEL",
        "SEC22B",
        "SEC31A",
        "SERPINC1",
        "SERPING1",
        "SET",
        "SH2D4A",
        "SH3BGRL2",
        "SH3GLB2",
        "SHTN1",
        "SLC12A2",
        "SLK",
        "SNX2",
        "SORD",
        "SPRR3",
        "SPTAN1",
        "SPTBN1",
        "SYNCRIP",
        "TCP1",
        "TJP2",
        "TKFC",
        "TLN1",
        "TNFAIP2",
        "TPD52",
        "TPD52L2",
        "TRIM16",
        "TRIM29",
        "TRIP10",
        "TWF1",
        "UBA6",
        "UBA7",
        "UBE2N",
        "UGP2",
        "USO1",
        "VARS1",
        "VAT1",
        "VCP",
        "VPS13C",
        "VPS35",
        "VWA5A",
        "WASF2",
        "XDH",
        "XRCC5",
        "YBX1",
        "YWHAE",
        "ZNF185"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 233,
          "focal_label_n": 4,
          "focal_ratio": 0.017167381974248927,
          "opposite_n": 0,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              4,
              229
            ],
            [
              0,
              0
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": null,
          "q_value": null,
          "test_status": "NA_ONE_DIRECTION_OR_EMPTY_TABLE"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 0,
          "focal_label_n": 0,
          "focal_ratio": null,
          "opposite_n": 233,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              0,
              0
            ],
            [
              0,
              233
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": null,
          "q_value": null,
          "test_status": "NA_ONE_DIRECTION_OR_EMPTY_TABLE"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation."
    },
    {
      "group_type": "human_subtype",
      "group_id": "A:all_scopes",
      "source_cohort_ids": [
        "Perumal2016_DRYaq",
        "Soria2017_DE",
        "pSS2017_tears",
        "pSS2019_tears_selected"
      ],
      "strict_reported_gene_n": 254,
      "unambiguous_direction_gene_n": 254,
      "direction_conflicted_gene_keys": [],
      "n_up": 246,
      "n_down": 8,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [
        "LGALS3BP"
      ],
      "non_one2one_gene_keys": [
        "AIMP1",
        "ATP5F1A",
        "ATP6V1E1",
        "CCT7",
        "DCTN2",
        "DDX19A",
        "DDX6",
        "DMBT1",
        "ECH1",
        "EFHD2",
        "EIF2S3",
        "EIF3C",
        "EIF3L",
        "ENO1",
        "EPPK1",
        "EVPL",
        "FGA",
        "GNAO1",
        "HINT1",
        "HNRNPA1",
        "HNRNPA3",
        "HPRT1",
        "IFI16",
        "LACRT",
        "LDHB",
        "LGALS3BP",
        "MDH2",
        "MTHFD1",
        "MX1",
        "ORM1",
        "ORM2",
        "PRDX3",
        "PSMA1",
        "PSMC1",
        "PSMD4",
        "PSMD5",
        "RPL18",
        "RPS14",
        "SCGB1D1",
        "SCGB2A1",
        "TF",
        "YBX1"
      ],
      "eligible_gene_keys": [
        "ACO2",
        "ACY1",
        "AHNAK",
        "AIMP1",
        "ALDH1L1",
        "ALDOC",
        "ANXA6",
        "ANXA9",
        "AP1B1",
        "AP2A2",
        "APEX1",
        "APOD",
        "ARHGAP1",
        "ARL3",
        "ATP5F1A",
        "ATP6V1E1",
        "BAX",
        "BCAS1",
        "BDH2",
        "C3",
        "CASP7",
        "CAST",
        "CCDC6",
        "CCT4",
        "CCT5",
        "CCT6A",
        "CCT7",
        "CCT8",
        "CIRBP",
        "CNOT12",
        "COPA",
        "COPG1",
        "CORO1B",
        "CP",
        "CPNE1",
        "CRABP2",
        "CTNNA1",
        "CYFIP1",
        "DARS1",
        "DCTN1",
        "DCTN2",
        "DDAH2",
        "DDX1",
        "DDX17",
        "DDX19A",
        "DDX39B",
        "DDX3X",
        "DDX6",
        "DERA",
        "DHX9",
        "DIAPH1",
        "DMBT1",
        "DNM2",
        "DPYD",
        "DSG2",
        "DYNC1H1",
        "ECH1",
        "ECHS1",
        "EFHD2",
        "EHD1",
        "EIF2S3",
        "EIF3A",
        "EIF3C",
        "EIF3I",
        "EIF3L",
        "EML4",
        "ENO1",
        "ENSA",
        "EPB41L1",
        "EPPK1",
        "EPRS1",
        "EPS8L2",
        "ETF1",
        "EVPL",
        "FAM114A1",
        "FGA",
        "FLII",
        "FLNB",
        "GALK1",
        "GCN1",
        "GFPT1",
        "GLO1",
        "GLRX",
        "GNAO1",
        "GPD1L",
        "GPX1",
        "GSPT1",
        "HDDC2",
        "HDHD2",
        "HDLBP",
        "HINT1",
        "HK1",
        "HNRNPA1",
        "HNRNPA2B1",
        "HNRNPA3",
        "HNRNPF",
        "HNRNPM",
        "HNRNPU",
        "HP1BP3",
        "HPRT1",
        "HSP90B1",
        "HSPA4",
        "HSPA9",
        "HUWE1",
        "IFI16",
        "ILF2",
        "ILF3",
        "IMPA1",
        "IMPDH2",
        "IPO7",
        "IQGAP1",
        "JUP",
        "KARS1",
        "KHSRP",
        "KIF5B",
        "KYNU",
        "LACRT",
        "LASP1",
        "LCN1",
        "LDHB",
        "LGALS3BP",
        "LMNA",
        "LMO7",
        "LRBA",
        "LRRC47",
        "LRRFIP1",
        "MAT2A",
        "MAT2B",
        "MDH2",
        "ME1",
        "MPI",
        "MTHFD1",
        "MVP",
        "MX1",
        "MYH14",
        "MYO6",
        "NECTIN4",
        "NEDD8",
        "NIBAN2",
        "NSF",
        "NT5C",
        "NT5C3A",
        "NUCLEOLIN",
        "NUDT5",
        "OPLAH",
        "ORM1",
        "ORM2",
        "OSBP",
        "OTUB1",
        "OXSR1",
        "PA2G4",
        "PAK2",
        "PARK7",
        "PDCD4",
        "PDIA4",
        "PEBP1",
        "PFDN2",
        "PGM2",
        "PIN1",
        "PIP",
        "PLEC",
        "PLIN3",
        "PLS1",
        "PNP",
        "PPL",
        "PPP1CB",
        "PRDX3",
        "PRKDC",
        "PSMA1",
        "PSMC1",
        "PSMC2",
        "PSMC5",
        "PSMD11",
        "PSMD13",
        "PSMD14",
        "PSMD2",
        "PSMD3",
        "PSMD4",
        "PSMD5",
        "PYCARD",
        "QARS1",
        "RAB25",
        "RAB7A",
        "RARS1",
        "RCC1",
        "RPL11",
        "RPL13",
        "RPL18",
        "RPL6",
        "RPL7",
        "RPL7A",
        "RPLP2",
        "RPS13",
        "RPS14",
        "RPS6KA3",
        "RPS7",
        "RPS9",
        "RRBP1",
        "RTRAF",
        "RUVBL1",
        "S100A6",
        "S100A8",
        "S100A9",
        "S100P",
        "SCEL",
        "SCGB1D1",
        "SCGB2A1",
        "SEC22B",
        "SEC31A",
        "SERPINC1",
        "SERPING1",
        "SET",
        "SH2D4A",
        "SH3BGRL2",
        "SH3GLB2",
        "SHTN1",
        "SLC12A2",
        "SLK",
        "SNX2",
        "SORD",
        "SPRR3",
        "SPTAN1",
        "SPTBN1",
        "SYNCRIP",
        "TCP1",
        "TF",
        "TJP2",
        "TKFC",
        "TLN1",
        "TNFAIP2",
        "TPD52",
        "TPD52L2",
        "TRIM16",
        "TRIM29",
        "TRIP10",
        "TWF1",
        "UBA6",
        "UBA7",
        "UBE2N",
        "UGP2",
        "USO1",
        "VARS1",
        "VAT1",
        "VCP",
        "VPS13C",
        "VPS35",
        "VWA5A",
        "WASF2",
        "XDH",
        "XRCC5",
        "YBX1",
        "YWHAE",
        "ZG16B",
        "ZNF185"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 246,
          "focal_label_n": 10,
          "focal_ratio": 0.04065040650406504,
          "opposite_n": 8,
          "opposite_label_n": 1,
          "table_2x2": [
            [
              10,
              236
            ],
            [
              1,
              7
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": 0.2966101694915254,
          "p_value": 0.9585210353257309,
          "q_value": 1.0,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "0.2966101694915254"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 8,
          "focal_label_n": 5,
          "focal_ratio": 0.625,
          "opposite_n": 246,
          "opposite_label_n": 1,
          "table_2x2": [
            [
              5,
              3
            ],
            [
              1,
              245
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": 408.3333333333333,
          "p_value": 3.9279829249108274e-08,
          "q_value": 1.0998352189750316e-06,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "408.3333333333333"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation.",
      "subtype_group": "A",
      "scope_analysis": "all_scopes"
    },
    {
      "group_type": "human_subtype",
      "group_id": "A:bidirectional_only",
      "source_cohort_ids": [
        "Soria2017_DE"
      ],
      "strict_reported_gene_n": 12,
      "unambiguous_direction_gene_n": 12,
      "direction_conflicted_gene_keys": [],
      "n_up": 6,
      "n_down": 6,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [
        "LGALS3BP"
      ],
      "non_one2one_gene_keys": [
        "LACRT",
        "LGALS3BP",
        "ORM2",
        "SCGB1D1",
        "SCGB2A1"
      ],
      "eligible_gene_keys": [
        "APOD",
        "C3",
        "CP",
        "LACRT",
        "LCN1",
        "LGALS3BP",
        "ORM2",
        "PIP",
        "S100A6",
        "S100A8",
        "SCGB1D1",
        "SCGB2A1"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 6,
          "focal_label_n": 4,
          "focal_ratio": 0.6666666666666666,
          "opposite_n": 6,
          "opposite_label_n": 1,
          "table_2x2": [
            [
              4,
              2
            ],
            [
              1,
              5
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": 10.0,
          "p_value": 0.12121212121212123,
          "q_value": 0.2828282828282829,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "10.0"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 6,
          "focal_label_n": 5,
          "focal_ratio": 0.8333333333333334,
          "opposite_n": 6,
          "opposite_label_n": 1,
          "table_2x2": [
            [
              5,
              1
            ],
            [
              1,
              5
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": 25.0,
          "p_value": 0.04004329004329004,
          "q_value": 0.14015151515151514,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "25.0"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation.",
      "subtype_group": "A",
      "scope_analysis": "bidirectional_only"
    },
    {
      "group_type": "human_subtype",
      "group_id": "B:all_scopes",
      "source_cohort_ids": [
        "MGD2023_LFQ",
        "Perumal2016_DRYlip",
        "Soria2017_MGD"
      ],
      "strict_reported_gene_n": 75,
      "unambiguous_direction_gene_n": 75,
      "direction_conflicted_gene_keys": [],
      "n_up": 63,
      "n_down": 12,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [],
      "non_one2one_gene_keys": [
        "ATP6V1E1",
        "CFL1",
        "DDI2",
        "FKBP1A",
        "HSP90AB1",
        "LDHA",
        "MYL12B",
        "NPC2",
        "ORM1",
        "PSMA1",
        "PSMB1",
        "PSMD5",
        "PSME1"
      ],
      "eligible_gene_keys": [
        "AARS1",
        "ACTR1A",
        "ANXA1",
        "APOD",
        "ARPC4",
        "ATP6V1E1",
        "CAPNS1",
        "CBR1",
        "CCT2",
        "CCT6A",
        "CCT8",
        "CD44",
        "CFL1",
        "CLU",
        "CNDP2",
        "CORO1B",
        "CSE1L",
        "CTSS",
        "DCTN1",
        "DDI2",
        "DDX10",
        "DDX19B",
        "DNPEP",
        "DSC2",
        "ERAP1",
        "FKBP1A",
        "FUCA1",
        "GET3",
        "GIPC1",
        "GPX3",
        "GYG1",
        "HSP90AB1",
        "HUWE1",
        "HYOU1",
        "IPO5",
        "LDHA",
        "MYH14",
        "MYL12B",
        "NAMPT",
        "NHERF1",
        "NPC2",
        "NSF",
        "ORM1",
        "PABPC1",
        "PCBP2",
        "PIGR",
        "PITPNB",
        "PPP1R7",
        "PPP2R1A",
        "PPP3CA",
        "PRDX2",
        "PSMA1",
        "PSMA5",
        "PSMA7",
        "PSMB1",
        "PSMC5",
        "PSMD1",
        "PSMD5",
        "PSME1",
        "PTPA",
        "S100A8",
        "S100A9",
        "SHTN1",
        "ST13",
        "TOM1",
        "UBA6",
        "UBA7",
        "UBE2N",
        "UBE2V1",
        "UCHL3",
        "USP14",
        "USP47",
        "VWA5A",
        "YWHAZ",
        "ZG16B"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 63,
          "focal_label_n": 6,
          "focal_ratio": 0.09523809523809523,
          "opposite_n": 12,
          "opposite_label_n": 1,
          "table_2x2": [
            [
              6,
              57
            ],
            [
              1,
              11
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": 1.1578947368421053,
          "p_value": 0.6895386639817009,
          "q_value": 0.8775946632494377,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "1.1578947368421053"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 12,
          "focal_label_n": 1,
          "focal_ratio": 0.08333333333333333,
          "opposite_n": 63,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              1,
              11
            ],
            [
              0,
              63
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": 0.16,
          "q_value": 0.2986666666666667,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "inf"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation.",
      "subtype_group": "B",
      "scope_analysis": "all_scopes"
    },
    {
      "group_type": "human_subtype",
      "group_id": "B:bidirectional_only",
      "source_cohort_ids": [
        "MGD2023_LFQ"
      ],
      "strict_reported_gene_n": 69,
      "unambiguous_direction_gene_n": 69,
      "direction_conflicted_gene_keys": [],
      "n_up": 58,
      "n_down": 11,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [],
      "non_one2one_gene_keys": [
        "ATP6V1E1",
        "CFL1",
        "DDI2",
        "FKBP1A",
        "HSP90AB1",
        "LDHA",
        "MYL12B",
        "NPC2",
        "PSMA1",
        "PSMB1",
        "PSMD5",
        "PSME1"
      ],
      "eligible_gene_keys": [
        "AARS1",
        "ACTR1A",
        "APOD",
        "ARPC4",
        "ATP6V1E1",
        "CAPNS1",
        "CBR1",
        "CCT2",
        "CCT6A",
        "CCT8",
        "CD44",
        "CFL1",
        "CNDP2",
        "CORO1B",
        "CSE1L",
        "CTSS",
        "DCTN1",
        "DDI2",
        "DDX10",
        "DDX19B",
        "DNPEP",
        "DSC2",
        "ERAP1",
        "FKBP1A",
        "FUCA1",
        "GET3",
        "GIPC1",
        "GPX3",
        "GYG1",
        "HSP90AB1",
        "HUWE1",
        "HYOU1",
        "IPO5",
        "LDHA",
        "MYH14",
        "MYL12B",
        "NAMPT",
        "NHERF1",
        "NPC2",
        "NSF",
        "PABPC1",
        "PCBP2",
        "PIGR",
        "PITPNB",
        "PPP1R7",
        "PPP2R1A",
        "PPP3CA",
        "PRDX2",
        "PSMA1",
        "PSMA5",
        "PSMA7",
        "PSMB1",
        "PSMC5",
        "PSMD1",
        "PSMD5",
        "PSME1",
        "PTPA",
        "SHTN1",
        "ST13",
        "TOM1",
        "UBA6",
        "UBA7",
        "UBE2N",
        "UBE2V1",
        "UCHL3",
        "USP14",
        "USP47",
        "VWA5A",
        "YWHAZ"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 58,
          "focal_label_n": 1,
          "focal_ratio": 0.017241379310344827,
          "opposite_n": 11,
          "opposite_label_n": 1,
          "table_2x2": [
            [
              1,
              57
            ],
            [
              1,
              10
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": 0.17543859649122806,
          "p_value": 0.9765558397271952,
          "q_value": 1.0,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "0.17543859649122806"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 11,
          "focal_label_n": 1,
          "focal_ratio": 0.09090909090909091,
          "opposite_n": 58,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              1,
              10
            ],
            [
              0,
              58
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": 0.15942028985507245,
          "q_value": 0.2986666666666667,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "inf"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation.",
      "subtype_group": "B",
      "scope_analysis": "bidirectional_only"
    },
    {
      "group_type": "human_subtype",
      "group_id": "C:all_scopes",
      "source_cohort_ids": [
        "GVHD2020_TableS3",
        "Jung2017_TF_MRM",
        "Perumal2016_DRYaqlip"
      ],
      "strict_reported_gene_n": 64,
      "unambiguous_direction_gene_n": 64,
      "direction_conflicted_gene_keys": [],
      "n_up": 41,
      "n_down": 23,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [
        "FN1",
        "LGALS3BP",
        "LTF"
      ],
      "non_one2one_gene_keys": [
        "AZGP1",
        "C4BPA",
        "CFH",
        "CFL1",
        "CST3",
        "DMBT1",
        "ENO1",
        "ITIH1",
        "KRT19",
        "LACRT",
        "LGALS3BP",
        "ORM1",
        "PHGDH",
        "PLG",
        "SCGB2A1",
        "TF",
        "TXN"
      ],
      "eligible_gene_keys": [
        "A2M",
        "ACTN4",
        "ALDH3A1",
        "ANXA1",
        "AZGP1",
        "B2M",
        "C3",
        "C4BPA",
        "CASP14",
        "CBR1",
        "CFB",
        "CFH",
        "CFL1",
        "CLU",
        "CRISP3",
        "CST3",
        "CTSB",
        "CTSG",
        "DBNL",
        "DMBT1",
        "ENO1",
        "EZR",
        "FN1",
        "GAA",
        "HNRNPK",
        "HRG",
        "HSPA8",
        "ITIH1",
        "KNG1",
        "KRT19",
        "LACRT",
        "LCN1",
        "LGALS3BP",
        "LRG1",
        "LTF",
        "LYZ",
        "MSLN",
        "MYL6",
        "NQO1",
        "NUCB2",
        "ORM1",
        "PEBP1",
        "PHGDH",
        "PIGR",
        "PIP",
        "PLG",
        "PRDX6",
        "PSAP",
        "RNH1",
        "S100A14",
        "S100A8",
        "S100A9",
        "SCGB2A1",
        "SLPI",
        "SPRR3",
        "TF",
        "TFF1",
        "TGM2",
        "TKT",
        "TXN",
        "VCP",
        "YWHAB",
        "YWHAZ",
        "ZG16B"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 41,
          "focal_label_n": 13,
          "focal_ratio": 0.3170731707317073,
          "opposite_n": 23,
          "opposite_label_n": 7,
          "table_2x2": [
            [
              13,
              28
            ],
            [
              7,
              16
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": 1.0612244897959184,
          "p_value": 0.5733894180427193,
          "q_value": 0.8775946632494377,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "1.0612244897959184"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 23,
          "focal_label_n": 5,
          "focal_ratio": 0.21739130434782608,
          "opposite_n": 41,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              5,
              18
            ],
            [
              0,
              41
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": 0.004413266055584934,
          "q_value": 0.030892862389094538,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "inf"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation.",
      "subtype_group": "C",
      "scope_analysis": "all_scopes"
    },
    {
      "group_type": "human_subtype",
      "group_id": "C:bidirectional_only",
      "source_cohort_ids": [
        "GVHD2020_TableS3"
      ],
      "strict_reported_gene_n": 53,
      "unambiguous_direction_gene_n": 53,
      "direction_conflicted_gene_keys": [],
      "n_up": 33,
      "n_down": 20,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [
        "FN1",
        "LGALS3BP",
        "LTF"
      ],
      "non_one2one_gene_keys": [
        "AZGP1",
        "C4BPA",
        "CFH",
        "CFL1",
        "CST3",
        "DMBT1",
        "ITIH1",
        "KRT19",
        "LGALS3BP",
        "PHGDH",
        "PLG",
        "TF",
        "TXN"
      ],
      "eligible_gene_keys": [
        "A2M",
        "ACTN4",
        "ANXA1",
        "AZGP1",
        "B2M",
        "C3",
        "C4BPA",
        "CASP14",
        "CBR1",
        "CFB",
        "CFH",
        "CFL1",
        "CLU",
        "CRISP3",
        "CST3",
        "CTSB",
        "CTSG",
        "DBNL",
        "DMBT1",
        "EZR",
        "FN1",
        "HNRNPK",
        "HRG",
        "HSPA8",
        "ITIH1",
        "KNG1",
        "KRT19",
        "LCN1",
        "LGALS3BP",
        "LRG1",
        "LTF",
        "LYZ",
        "MSLN",
        "MYL6",
        "NUCB2",
        "PHGDH",
        "PIGR",
        "PIP",
        "PLG",
        "PRDX6",
        "PSAP",
        "RNH1",
        "S100A14",
        "S100A9",
        "SLPI",
        "SPRR3",
        "TF",
        "TFF1",
        "TGM2",
        "TKT",
        "TXN",
        "YWHAB",
        "YWHAZ"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 33,
          "focal_label_n": 11,
          "focal_ratio": 0.3333333333333333,
          "opposite_n": 20,
          "opposite_label_n": 7,
          "table_2x2": [
            [
              11,
              22
            ],
            [
              7,
              13
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": 0.9285714285714286,
          "p_value": 0.6660358485290122,
          "q_value": 0.8775946632494377,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "0.9285714285714286"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 20,
          "focal_label_n": 4,
          "focal_ratio": 0.2,
          "opposite_n": 33,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              4,
              16
            ],
            [
              0,
              33
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": 0.016545718432510886,
          "q_value": 0.07721335268505079,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "inf"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation.",
      "subtype_group": "C",
      "scope_analysis": "bidirectional_only"
    },
    {
      "group_type": "human_subtype",
      "group_id": "ALL:all_scopes",
      "source_cohort_ids": [
        "GVHD2020_TableS3",
        "Jung2017_TF_MRM",
        "MGD2023_LFQ",
        "Perumal2016_DRYaq",
        "Perumal2016_DRYaqlip",
        "Perumal2016_DRYlip",
        "Soria2017_DE",
        "Soria2017_MGD",
        "pSS2017_tears",
        "pSS2019_tears_selected"
      ],
      "strict_reported_gene_n": 350,
      "unambiguous_direction_gene_n": 348,
      "direction_conflicted_gene_keys": [
        "APOD",
        "CLU"
      ],
      "n_up": 316,
      "n_down": 32,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [
        "FN1",
        "LGALS3BP",
        "LTF"
      ],
      "non_one2one_gene_keys": [
        "AIMP1",
        "ATP5F1A",
        "ATP6V1E1",
        "AZGP1",
        "C4BPA",
        "CCT7",
        "CFH",
        "CFL1",
        "CST3",
        "DCTN2",
        "DDI2",
        "DDX19A",
        "DDX6",
        "DMBT1",
        "ECH1",
        "EFHD2",
        "EIF2S3",
        "EIF3C",
        "EIF3L",
        "ENO1",
        "EPPK1",
        "EVPL",
        "FGA",
        "FKBP1A",
        "GNAO1",
        "HINT1",
        "HNRNPA1",
        "HNRNPA3",
        "HPRT1",
        "HSP90AB1",
        "IFI16",
        "ITIH1",
        "KRT19",
        "LACRT",
        "LDHA",
        "LDHB",
        "LGALS3BP",
        "MDH2",
        "MTHFD1",
        "MX1",
        "MYL12B",
        "NPC2",
        "ORM1",
        "ORM2",
        "PHGDH",
        "PLG",
        "PRDX3",
        "PSMA1",
        "PSMB1",
        "PSMC1",
        "PSMD4",
        "PSMD5",
        "PSME1",
        "RPL18",
        "RPS14",
        "SCGB1D1",
        "SCGB2A1",
        "TF",
        "TXN",
        "YBX1"
      ],
      "eligible_gene_keys": [
        "A2M",
        "AARS1",
        "ACO2",
        "ACTN4",
        "ACTR1A",
        "ACY1",
        "AHNAK",
        "AIMP1",
        "ALDH1L1",
        "ALDH3A1",
        "ALDOC",
        "ANXA1",
        "ANXA6",
        "ANXA9",
        "AP1B1",
        "AP2A2",
        "APEX1",
        "ARHGAP1",
        "ARL3",
        "ARPC4",
        "ATP5F1A",
        "ATP6V1E1",
        "AZGP1",
        "B2M",
        "BAX",
        "BCAS1",
        "BDH2",
        "C3",
        "C4BPA",
        "CAPNS1",
        "CASP14",
        "CASP7",
        "CAST",
        "CBR1",
        "CCDC6",
        "CCT2",
        "CCT4",
        "CCT5",
        "CCT6A",
        "CCT7",
        "CCT8",
        "CD44",
        "CFB",
        "CFH",
        "CFL1",
        "CIRBP",
        "CNDP2",
        "CNOT12",
        "COPA",
        "COPG1",
        "CORO1B",
        "CP",
        "CPNE1",
        "CRABP2",
        "CRISP3",
        "CSE1L",
        "CST3",
        "CTNNA1",
        "CTSB",
        "CTSG",
        "CTSS",
        "CYFIP1",
        "DARS1",
        "DBNL",
        "DCTN1",
        "DCTN2",
        "DDAH2",
        "DDI2",
        "DDX1",
        "DDX10",
        "DDX17",
        "DDX19A",
        "DDX19B",
        "DDX39B",
        "DDX3X",
        "DDX6",
        "DERA",
        "DHX9",
        "DIAPH1",
        "DMBT1",
        "DNM2",
        "DNPEP",
        "DPYD",
        "DSC2",
        "DSG2",
        "DYNC1H1",
        "ECH1",
        "ECHS1",
        "EFHD2",
        "EHD1",
        "EIF2S3",
        "EIF3A",
        "EIF3C",
        "EIF3I",
        "EIF3L",
        "EML4",
        "ENO1",
        "ENSA",
        "EPB41L1",
        "EPPK1",
        "EPRS1",
        "EPS8L2",
        "ERAP1",
        "ETF1",
        "EVPL",
        "EZR",
        "FAM114A1",
        "FGA",
        "FKBP1A",
        "FLII",
        "FLNB",
        "FN1",
        "FUCA1",
        "GAA",
        "GALK1",
        "GCN1",
        "GET3",
        "GFPT1",
        "GIPC1",
        "GLO1",
        "GLRX",
        "GNAO1",
        "GPD1L",
        "GPX1",
        "GPX3",
        "GSPT1",
        "GYG1",
        "HDDC2",
        "HDHD2",
        "HDLBP",
        "HINT1",
        "HK1",
        "HNRNPA1",
        "HNRNPA2B1",
        "HNRNPA3",
        "HNRNPF",
        "HNRNPK",
        "HNRNPM",
        "HNRNPU",
        "HP1BP3",
        "HPRT1",
        "HRG",
        "HSP90AB1",
        "HSP90B1",
        "HSPA4",
        "HSPA8",
        "HSPA9",
        "HUWE1",
        "HYOU1",
        "IFI16",
        "ILF2",
        "ILF3",
        "IMPA1",
        "IMPDH2",
        "IPO5",
        "IPO7",
        "IQGAP1",
        "ITIH1",
        "JUP",
        "KARS1",
        "KHSRP",
        "KIF5B",
        "KNG1",
        "KRT19",
        "KYNU",
        "LACRT",
        "LASP1",
        "LCN1",
        "LDHA",
        "LDHB",
        "LGALS3BP",
        "LMNA",
        "LMO7",
        "LRBA",
        "LRG1",
        "LRRC47",
        "LRRFIP1",
        "LTF",
        "LYZ",
        "MAT2A",
        "MAT2B",
        "MDH2",
        "ME1",
        "MPI",
        "MSLN",
        "MTHFD1",
        "MVP",
        "MX1",
        "MYH14",
        "MYL12B",
        "MYL6",
        "MYO6",
        "NAMPT",
        "NECTIN4",
        "NEDD8",
        "NHERF1",
        "NIBAN2",
        "NPC2",
        "NQO1",
        "NSF",
        "NT5C",
        "NT5C3A",
        "NUCB2",
        "NUCLEOLIN",
        "NUDT5",
        "OPLAH",
        "ORM1",
        "ORM2",
        "OSBP",
        "OTUB1",
        "OXSR1",
        "PA2G4",
        "PABPC1",
        "PAK2",
        "PARK7",
        "PCBP2",
        "PDCD4",
        "PDIA4",
        "PEBP1",
        "PFDN2",
        "PGM2",
        "PHGDH",
        "PIGR",
        "PIN1",
        "PIP",
        "PITPNB",
        "PLEC",
        "PLG",
        "PLIN3",
        "PLS1",
        "PNP",
        "PPL",
        "PPP1CB",
        "PPP1R7",
        "PPP2R1A",
        "PPP3CA",
        "PRDX2",
        "PRDX3",
        "PRDX6",
        "PRKDC",
        "PSAP",
        "PSMA1",
        "PSMA5",
        "PSMA7",
        "PSMB1",
        "PSMC1",
        "PSMC2",
        "PSMC5",
        "PSMD1",
        "PSMD11",
        "PSMD13",
        "PSMD14",
        "PSMD2",
        "PSMD3",
        "PSMD4",
        "PSMD5",
        "PSME1",
        "PTPA",
        "PYCARD",
        "QARS1",
        "RAB25",
        "RAB7A",
        "RARS1",
        "RCC1",
        "RNH1",
        "RPL11",
        "RPL13",
        "RPL18",
        "RPL6",
        "RPL7",
        "RPL7A",
        "RPLP2",
        "RPS13",
        "RPS14",
        "RPS6KA3",
        "RPS7",
        "RPS9",
        "RRBP1",
        "RTRAF",
        "RUVBL1",
        "S100A14",
        "S100A6",
        "S100A8",
        "S100A9",
        "S100P",
        "SCEL",
        "SCGB1D1",
        "SCGB2A1",
        "SEC22B",
        "SEC31A",
        "SERPINC1",
        "SERPING1",
        "SET",
        "SH2D4A",
        "SH3BGRL2",
        "SH3GLB2",
        "SHTN1",
        "SLC12A2",
        "SLK",
        "SLPI",
        "SNX2",
        "SORD",
        "SPRR3",
        "SPTAN1",
        "SPTBN1",
        "ST13",
        "SYNCRIP",
        "TCP1",
        "TF",
        "TFF1",
        "TGM2",
        "TJP2",
        "TKFC",
        "TKT",
        "TLN1",
        "TNFAIP2",
        "TOM1",
        "TPD52",
        "TPD52L2",
        "TRIM16",
        "TRIM29",
        "TRIP10",
        "TWF1",
        "TXN",
        "UBA6",
        "UBA7",
        "UBE2N",
        "UBE2V1",
        "UCHL3",
        "UGP2",
        "USO1",
        "USP14",
        "USP47",
        "VARS1",
        "VAT1",
        "VCP",
        "VPS13C",
        "VPS35",
        "VWA5A",
        "WASF2",
        "XDH",
        "XRCC5",
        "YBX1",
        "YWHAB",
        "YWHAE",
        "YWHAZ",
        "ZG16B",
        "ZNF185"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 316,
          "focal_label_n": 19,
          "focal_ratio": 0.060126582278481014,
          "opposite_n": 32,
          "opposite_label_n": 7,
          "table_2x2": [
            [
              19,
              297
            ],
            [
              7,
              25
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": 0.22847522847522847,
          "p_value": 0.9989779989112301,
          "q_value": 1.0,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "0.22847522847522847"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 32,
          "focal_label_n": 6,
          "focal_ratio": 0.1875,
          "opposite_n": 316,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              6,
              26
            ],
            [
              0,
              316
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": 3.836155870205454e-07,
          "q_value": 5.370618218287635e-06,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "inf"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation.",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes"
    },
    {
      "group_type": "human_subtype",
      "group_id": "ALL:bidirectional_only",
      "source_cohort_ids": [
        "GVHD2020_TableS3",
        "MGD2023_LFQ",
        "Soria2017_DE"
      ],
      "strict_reported_gene_n": 125,
      "unambiguous_direction_gene_n": 124,
      "direction_conflicted_gene_keys": [
        "APOD"
      ],
      "n_up": 92,
      "n_down": 32,
      "annotation_missing_gene_keys": [],
      "multi_label_gene_keys": [
        "FN1",
        "LGALS3BP",
        "LTF"
      ],
      "non_one2one_gene_keys": [
        "ATP6V1E1",
        "AZGP1",
        "C4BPA",
        "CFH",
        "CFL1",
        "CST3",
        "DDI2",
        "DMBT1",
        "FKBP1A",
        "HSP90AB1",
        "ITIH1",
        "KRT19",
        "LACRT",
        "LDHA",
        "LGALS3BP",
        "MYL12B",
        "NPC2",
        "ORM2",
        "PHGDH",
        "PLG",
        "PSMA1",
        "PSMB1",
        "PSMD5",
        "PSME1",
        "SCGB1D1",
        "SCGB2A1",
        "TF",
        "TXN"
      ],
      "eligible_gene_keys": [
        "A2M",
        "AARS1",
        "ACTN4",
        "ACTR1A",
        "ANXA1",
        "ARPC4",
        "ATP6V1E1",
        "AZGP1",
        "B2M",
        "C3",
        "C4BPA",
        "CAPNS1",
        "CASP14",
        "CBR1",
        "CCT2",
        "CCT6A",
        "CCT8",
        "CD44",
        "CFB",
        "CFH",
        "CFL1",
        "CLU",
        "CNDP2",
        "CORO1B",
        "CP",
        "CRISP3",
        "CSE1L",
        "CST3",
        "CTSB",
        "CTSG",
        "CTSS",
        "DBNL",
        "DCTN1",
        "DDI2",
        "DDX10",
        "DDX19B",
        "DMBT1",
        "DNPEP",
        "DSC2",
        "ERAP1",
        "EZR",
        "FKBP1A",
        "FN1",
        "FUCA1",
        "GET3",
        "GIPC1",
        "GPX3",
        "GYG1",
        "HNRNPK",
        "HRG",
        "HSP90AB1",
        "HSPA8",
        "HUWE1",
        "HYOU1",
        "IPO5",
        "ITIH1",
        "KNG1",
        "KRT19",
        "LACRT",
        "LCN1",
        "LDHA",
        "LGALS3BP",
        "LRG1",
        "LTF",
        "LYZ",
        "MSLN",
        "MYH14",
        "MYL12B",
        "MYL6",
        "NAMPT",
        "NHERF1",
        "NPC2",
        "NSF",
        "NUCB2",
        "ORM2",
        "PABPC1",
        "PCBP2",
        "PHGDH",
        "PIGR",
        "PIP",
        "PITPNB",
        "PLG",
        "PPP1R7",
        "PPP2R1A",
        "PPP3CA",
        "PRDX2",
        "PRDX6",
        "PSAP",
        "PSMA1",
        "PSMA5",
        "PSMA7",
        "PSMB1",
        "PSMC5",
        "PSMD1",
        "PSMD5",
        "PSME1",
        "PTPA",
        "RNH1",
        "S100A14",
        "S100A6",
        "S100A8",
        "S100A9",
        "SCGB1D1",
        "SCGB2A1",
        "SHTN1",
        "SLPI",
        "SPRR3",
        "ST13",
        "TF",
        "TFF1",
        "TGM2",
        "TKT",
        "TOM1",
        "TXN",
        "UBA6",
        "UBA7",
        "UBE2N",
        "UBE2V1",
        "UCHL3",
        "USP14",
        "USP47",
        "VWA5A",
        "YWHAB",
        "YWHAZ"
      ],
      "tests": [
        {
          "target_compartment": "Plasma",
          "focal_direction": "UP",
          "opposite_direction": "DOWN",
          "focal_n": 92,
          "focal_label_n": 15,
          "focal_ratio": 0.16304347826086957,
          "opposite_n": 32,
          "opposite_label_n": 8,
          "table_2x2": [
            [
              15,
              77
            ],
            [
              8,
              24
            ]
          ],
          "row_order": [
            "UP",
            "DOWN"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": 0.5844155844155844,
          "p_value": 0.9095007227717862,
          "q_value": 1.0,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "0.5844155844155844"
        },
        {
          "target_compartment": "Lacrimal",
          "focal_direction": "DOWN",
          "opposite_direction": "UP",
          "focal_n": 32,
          "focal_label_n": 6,
          "focal_ratio": 0.1875,
          "opposite_n": 92,
          "opposite_label_n": 0,
          "table_2x2": [
            [
              6,
              26
            ],
            [
              0,
              92
            ]
          ],
          "row_order": [
            "DOWN",
            "UP"
          ],
          "column_order": [
            "has_target_annotation",
            "no_target_annotation"
          ],
          "alternative": "greater",
          "odds_ratio": null,
          "p_value": 0.00020293292503125143,
          "q_value": 0.0018940406336250132,
          "test_status": "TESTED_REPORTED_DIRECTION_BACKGROUND",
          "odds_ratio_display": "inf"
        }
      ],
      "background": "Only this group’s reported unambiguous strict-ortholog directions; no unreported proteins added. Per-cohort genes deduplicated. Subtype aggregate genes deduplicated and any cross-cohort UP/DOWN conflicts excluded; cohorts may share controls.",
      "interpretation": "Exploratory annotation enrichment among selected reported proteins; neither complete assayed universe nor independent tissue-origin validation.",
      "subtype_group": "ALL",
      "scope_analysis": "bidirectional_only"
    }
  ],
  "human_core_annotations": [
    {
      "ortholog_key": "ACO2",
      "subtype_group": "A",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "LMO7",
      "subtype_group": "A",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "S100A8",
      "subtype_group": "A",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Plasma"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "S100A9",
      "subtype_group": "A",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Plasma"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "SCGB2A1",
      "subtype_group": "A",
      "scope_analysis": "all_scopes",
      "consensus_direction": "DOWN",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "DMBT1",
      "subtype_group": "C",
      "scope_analysis": "all_scopes",
      "consensus_direction": "DOWN",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "S100A9",
      "subtype_group": "C",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Plasma"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "TF",
      "subtype_group": "C",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Plasma"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "ACO2",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "ANXA1",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Plasma"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "ATP6V1E1",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "C3",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Plasma"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "CBR1",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "CCT6A",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "CCT8",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "CFL1",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "CORO1B",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "DCTN1",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "DMBT1",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "DOWN",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "HUWE1",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "LACRT",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "DOWN",
      "compartment_labels": [
        "Lacrimal"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "LCN1",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "DOWN",
      "compartment_labels": [
        "Lacrimal"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "LGALS3BP",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "DOWN",
      "compartment_labels": [
        "Lacrimal",
        "Plasma"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "LMO7",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "MYH14",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "NSF",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "ORM1",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Plasma"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "PIGR",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "DOWN",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "PIP",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "DOWN",
      "compartment_labels": [
        "Lacrimal"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "PSMA1",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "PSMC5",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "PSMD5",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "S100A8",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Plasma"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "S100A9",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Plasma"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "SCGB2A1",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "DOWN",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "SHTN1",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "SPRR3",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "TF",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Plasma"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "UBA6",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "UBA7",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "UBE2N",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "VCP",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "VWA5A",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "YWHAZ",
      "subtype_group": "ALL",
      "scope_analysis": "all_scopes",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "C3",
      "subtype_group": "ALL",
      "scope_analysis": "bidirectional_only",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Plasma"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "CBR1",
      "subtype_group": "ALL",
      "scope_analysis": "bidirectional_only",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "CFL1",
      "subtype_group": "ALL",
      "scope_analysis": "bidirectional_only",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "LCN1",
      "subtype_group": "ALL",
      "scope_analysis": "bidirectional_only",
      "consensus_direction": "DOWN",
      "compartment_labels": [
        "Lacrimal"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "LGALS3BP",
      "subtype_group": "ALL",
      "scope_analysis": "bidirectional_only",
      "consensus_direction": "DOWN",
      "compartment_labels": [
        "Lacrimal",
        "Plasma"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "PIGR",
      "subtype_group": "ALL",
      "scope_analysis": "bidirectional_only",
      "consensus_direction": "DOWN",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "PIP",
      "subtype_group": "ALL",
      "scope_analysis": "bidirectional_only",
      "consensus_direction": "DOWN",
      "compartment_labels": [
        "Lacrimal"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    },
    {
      "ortholog_key": "YWHAZ",
      "subtype_group": "ALL",
      "scope_analysis": "bidirectional_only",
      "consensus_direction": "UP",
      "compartment_labels": [
        "Other"
      ],
      "role": "Core descriptive view only; not used to truncate Fisher background"
    }
  ],
  "core_consensus_ready": true,
  "multiplicity": {
    "method": "Benjamini-Hochberg",
    "family": "All valid per-cohort and human-subtype/scope directional compartment tests in this JSON; NA tests omitted",
    "tested_n": 28,
    "dependency_note": "Shared cohorts/controls and overlapping subtypes/scopes produce dependent exploratory tests. BH q-values are descriptive multiplicity control, not independent replication."
  },
  "nonstrict_L2_descriptive_panel": [
    {
      "cohort_id": "Yogo2026_KCS_direction",
      "source_key": "3e37fc27518979f18643028e",
      "protein_id_raw": "A0A5F4C7V2",
      "protein_name_raw": "Immunoglobulin gamma heavy chain C",
      "direction": "UP",
      "is_ig": "True",
      "annotation_accession": "A0A5F4C7V2",
      "annotation_basis": "source_protein_descriptive_only",
      "compartment_labels": "Other",
      "annotation_status": "INACTIVE_DELETED_ENTRY_NO_TISSUE_ANNOTATION"
    }
  ],
  "flux_and_treatment_evidence": {
    "Yogo2026": {
      "source_path": "data/raw/pmc_papers/PMC12837657_ncbi.xml",
      "source_sha256": "5472b20e15a409bd416639fc35184492c311d970bde589dd576d6608dead8d93",
      "observed_total_concentration": {
        "KCS_mean_mg_mL": 30.7,
        "KCS_sd": 13.5,
        "healthy_mean_mg_mL": 11.5,
        "healthy_sd": 1.8,
        "ratio_of_group_means": 2.6695652173913045,
        "test": "Mann-Whitney U",
        "p_value": "<0.032"
      },
      "STT_proxy": {
        "KCS_mean_mm_min": 5.4,
        "KCS_sd": 1.8,
        "healthy_mean_mm_min": 22.9,
        "healthy_sd": 5.6,
        "ratio_of_group_means": 0.23580786026200876,
        "measurement_type": "Strip wetting mm/min, not measured tear volume or volumetric flow"
      },
      "total_protein_proxy": {
        "product_of_mean_ratios": 0.6295044617429277,
        "calculation": "(30.7/11.5)*(5.4/22.9)",
        "paper_descriptive_ratio": 0.64,
        "source_rounding_note": "Recalculation from reported rounded means is approximately 0.6295; preserve publication 0.64 separately, not overwrite.",
        "statistical_test": null,
        "is_directly_measured_absolute_protein_secretion": false,
        "is_mean_individual_flux": false
      },
      "conditional_fraction_thresholds": {
        "concentration_scale": 0.3745928338762215,
        "STT_times_concentration_scale_recalculated": 1.5885510918084207,
        "STT_times_concentration_scale_paper_0_64": 1.5625,
        "definition": "Fraction fold F times selected total scale R equals 1 at F=1/R. Symbolic conditional threshold only; not an observed protein FC."
      },
      "protein_specific_interpretation": {
        "named_UP": [
          "Serum albumin",
          "Lactotransferrin isoform 1",
          "Immunoglobulin gamma heavy chain C"
        ],
        "named_UP_effect_type": "Qualitative normalized-spot abundance direction, no numerical fraction FC",
        "protein_specific_FC": null,
        "protein_specific_absolute_flux": null,
        "LYZ_direction": null,
        "Can_f_1_direction": null,
        "unidentified_sub_10kDa_signals": "Reduced/absent, cannot assign to LYZ/PRR4/OPRPN or any identified protein"
      },
      "limitations": [
        "STT is a wetting/flow proxy, not volume.",
        "Product of concentration group mean and STT group mean is not mean individual protein flux.",
        "Reported normalized spot directions do not supply numerical fraction folds; neither UP nor DOWN alone determines absolute protein-specific output.",
        "Total concentration increase and proxy total output decrease can coexist. This does not establish absolute lacrimal secretory failure or an individually measured secretion deficit.",
        "No uncertainty interval or biological per-protein test is inferred from descriptive source tables."
      ],
      "evidence_paragraphs": [
        "Healthy beagles showed STT values of 22.9 ± 5.6 mm/min, whereas dogs with KCS exhibited STT values of 5.4 ± 1.8 mm/min, consistent with the diagnostic threshold used for inclusion. Total tear protein concentration, determined by UV absorbance at 280 nm was significantly higher in the KCS group (30.7 ± 13.5 mg/mL) than in the healthy controls (11.5 ± 1.8 mg/mL; Mann–Whitney U test, p < 0.032; Table 1).",
        "Although the dogs in the KCS group exhibited significantly higher total tear protein concentration (30.7 ± 13.5 mg/mL) than healthy dogs (11.5 ± 1.8 mg/mL), their overall tear production rate was markedly reduced (5.4 ± 1.8 vs. 22.9 ± 5.6 mm/min).",
        "When tear volume and protein concentration were integrated, the estimated total protein flux per minute in the KCS group was approximately 0.64 relative to that of the healthy controls (set as 1.00; Table 2). This indicates that overall tear protein output was reduced despite the elevated protein concentration. This pattern suggests that, although protein concentration increased—likely due to tear film dehydration and the presence of serum-derived proteins—the total secreted protein output was diminished in the KCS group, reflecting the combined effects of aqueous deficiency and compositional remodeling of the tear film.",
        "Statistical testing was limited to total tear protein concentration and STT values, as this study was not designed for quantitative inter-protein comparison; Table 2 and Table 3, therefore, present descriptive and structural comparisons only.",
        "PMF of the mass spectra—obtained via MALDI-TOF MS of tryptic digests from differential spots excised from 2D gels—against Swiss-Prot/NCBInr (taxonomy: Canis familiaris) resulted in the identification of 5 proteins. These included serum albumin (coverage 37.0%; theoretical 68,605 Da/pI 5.5), lactotransferrin isoform 1 (43.6%; 77,296 Da/pI 8.6), immunoglobulin (Ig) gamma heavy chain C (25.3%; 51,843 Da/pI 6.2), major allergen Can f 1 (58.6%; 19,248 Da/pI 5.9), and lysozyme C, milk isozyme (36.4%; 14,472 Da/pI 8.6) (Table 3). Notably, albumin, lactotransferrin, and Ig heavy chain were up-regulated in KCS samples compared to the controls, aligning with the increased intensity of HMW spots observed on the 2DE gels (Figure 2).",
        "The total tear protein concentration was significantly higher in the dogs with KCS (30.7 ± 13.5 mg/mL) than in the healthy dogs (11.5 ± 1.8 mg/mL). This pattern contrasts with findings pertaining to human nonautoimmune dry eye, where total protein levels have been shown to decrease. For instance, Versura et al. reported significantly lower total tear protein concentrations in patients with evaporative or age-related dry eye than in healthy individuals (9.89 ± 2.28 vs. 6.44 ± 2.1 mg/mL), while also identifying lysozyme-C (LYS-C), lactoferrin (LACTO), tear lipocalin-1 (LIPOC-1), zinc-alpha-2-glycoprotein (ZAG-2), transferrin (TRANSF), and serum albumin (ALB) as the predominant tear proteins [22]."
      ]
    },
    "Sussadee2021_CsA": {
      "source_path": "data/raw/pmc_papers/PMC8304416_ncbi.xml",
      "source_sha256": "c827e73bc3ef30c1627ff559f2703818223763163eb219a7a4e2c9c02e917aa9",
      "contrast": "Post-CsA versus untreated KCS",
      "direct_supported_direction": {
        "HSPB1": "DOWN",
        "S100A12": "DOWN"
      },
      "LYZ_separate_evidence": {
        "KCS_vs_healthy": "DOWN",
        "post_CsA_vs_healthy": "Persistent low/non-restored lysozyme is described in source, with ambiguous endpoint wording; no numerical post/healthy effect recovered.",
        "post_vs_pre_CsA": null,
        "restriction": "Do not encode persistent low expression or ambiguous narrative as a matched post/pre contrast."
      },
      "design": {
        "healthy_dogs": 15,
        "untreated_KCS_dogs": 13,
        "treated_dogs_subset_of_KCS": 10,
        "CsA_percent": 2,
        "days": 45,
        "pooling": "Eluted tear protein pooled by group",
        "replication": "Triplicate gels are technical replicates, not independent dog protein measurements"
      },
      "limitations": [
        "Post-treatment group contains 10 of 13 baseline KCS dogs; no individual matched protein measurements.",
        "Group pooling and responder selection prevent paired protein inference.",
        "ANOVA spot significance is global; no pairwise protein p-values imputed.",
        "No CsA-associated LYZ restoration inferred."
      ],
      "evidence_paragraphs": [
        "Tear samples were collected from dogs of either gender and of any breed. The age of the dogs ranged from 2 to 13 years (mean 6.78 years). The vision of all dogs was examined by an obstacle test. Ophthalmic examination was performed, including menace response, dazzle reflex, and pupillary light reflex. The anterior segment of the eyes was examined using a portable slit lamp biomicroscope (SL-15, Kowa Optimed, Japan). Intraocular pressure was measured using a tonometer (TonoVet, iCare, Finland). The subjects were divided into three groups. The control group (G1) consisted of 15 dogs (two mixed breeds, three Shih Tzu, two Pomeranian, two Thai Ridgeback, and one each of Poodle, English Cocker Spaniel, Chihuahua, Labrador Retriever, French bulldog, and Jack Russell) classified as healthy based on an STT value more than 15 mm/min with no abnormal ocular signs or diseases. The KCS group (G2) consisted of 13 dogs (three mixed breeds, two French bulldogs, three Shih Tzu, two English Cocker Spaniel, and one each of Maltese, Poodle, and Pomeranian) diagnosed with KCS based on an STT value ≤10 mm/min. The G3 consisted of 10 of the 13 dogs from G2 that were first diagnosed as KCS and then received topical CsA (2% concentration in corn oil) twice daily for 45 days. The cyclosporine 2% was prepared by diluting the 100 mg/tab cyclosporine for oral administration (Atopica®, R.P. Scherer GmbH and Co.KG., Eberbach/Baden, Germany), using corn oil. The mixture was filtered through a 0.45 mm, Whatman® membrane filter nylon. In severe cases (STT <5 mm/min), when considered necessary by the veterinarian, dogs were treated with commercial artificial tears 3 times a day. All dogs were given a general physical examination and general hematology and serum biochemistry. Only dogs with normal hematology and serum biochemistry values were included in this study. Dogs in the G2 group were excluded from the study if they had ever been treated previously with topical or systemic CsA or with any of the following drugs within 14 days before the study: Topical or systemic corticosteroids, atropine, antihistamines, pilocarpine, or sulfa-containing drugs, essential fatty acids or general anesthetics. Other exclusion criteria included the presence of any systemic disease other than dermatological disorders or of any ocular diseases affecting the ocular surface other than those related to orbital conformation in brachycephalic breeds. The study did not include dogs in which KCS had been determined to be congenital or secondary to neuroparalysis, secondary to surgery of the nictitans gland, due to distemper, or to the use of lacrimotoxic drugs.",
        "To be free of salt or other disturbing agents and provide an appropriate concentration for 2-DE analysis, tear proteins were extracted from STT strips and immediately precipitated. The eluted tear proteins were pooled from each group and centrifuged at 15,000 rpm at 4°C for 5 min. The supernatant was precipitated using the chloroform-methanol method. Briefly, 250 μL of protein solubilized in lysis buffer were incubated with 600 μL methanol, 150 μL chloroform, and 450 μL deionized water. The mixture was centrifuged at 14,000 rpm at 4°C for 5 min. The protein pellet was rinsed with 1 mL methanol and then air-dried, after which the pellets were rehydrated in lysis buffer. The eluted proteins were incubated in an ultrasonic bath for 30 min and centrifuged at 12,000 rpm at 4°C for 10 min. The supernatant was kept at −20oC until used. The tear protein concentration was determined using a Bradford assay at a wavelength of 280 nm.",
        "The identified proteins are shown in Table-1. Spots 1-6 were identified as the lysozyme C protein. Based on the intensity of staining (using Coomassie blue), the amount of lysozyme C in KCS dogs appeared to be less than in the healthy dog tears. Many of the protein groups displayed charge heterogeneity, most likely due to post-translational processing [16]. Spot nos. 7, 8, 9, and 10 in KCS dog tears and spot nos. 7, 9, and 10 in CsA dogs were identified as keratin protein which was not detected in healthy dogs in the same area. Heat shock protein beta-1 (HSPB1) (spot no. 11) was detected in all groups of dog tears but had a higher intensity of staining in KCS dog tears than in the healthy and CsA dog tears. Another major tear protein, protein S100-A12 (spot no. 12), detected in the low-molecular-weight area was found only in KCS dog tears. Interestingly, protein identification in tears from dogs that had received topical CsA twice daily for 45 days (G3 dog group) had similar tears to the KCS dogs, except for the significant decrease of lysozyme C and S100-A12.",
        "Protein spots of lysozymes were detected variably in the 2-DE map of tear fluid samples from all dog groups. Lysozyme has important roles in tear fluids to protect the eye from bacterial infection. It is manufactured in the acinar cells of the lacrimal glands. Lysozyme has an antibacterial action with hydrolyzing glycosidic bonds, particularly those of certain Gram-positive bacteria, in the bacterial cell walls [25]. Lysozyme occurs as an abundant protein in all tear fluids of humans, cows, sheep, and camels [26]. A previous study found that the lysozyme concentrations in tears varied depending on the animal species and may contribute to differing susceptibilities to ocular disorders [27]. The current study identified a statistically significant decrease in lysozyme in the KCS dogs, indicating not only a decrease in lacrimal gland synthesis but also reduced lysozyme could lead to an increased predisposition to the development of infection in the ocular surface. Similarly, a human study reported the amount of lysozyme in human tears also decreased in early dry eye [14]. The tear lysozyme was used as one of the potential biomarkers for diagnosis of human dry eye and mucosal immune competence [14,23,28,29]. In the current study, we collected tear samples of the G3 dogs from the KCS dogs who had received CsA for only 45 days, at which time, the concentration of lysozyme was still decreasing. This indicated that it might need longer than 45 days for CsA dogs to improve the amount of tear lysozyme they produce."
      ]
    }
  },
  "source_identity_review_receipts": [
    {
      "path": "data/processed/gate1/yogo_ltf_independent_review.json",
      "sha256": "d7180e47ba00fbab6c6da8a1a2d223cd7106b11cd6aedb29545de672725ee665"
    },
    {
      "path": "data/processed/gate1/source_identifier_name_audit.tsv",
      "sha256": "246ae5f40952420e089682647e044bfe9e756bdd240a4136f47f0e6aefd74344"
    },
    {
      "path": "data/processed/gate1/gate1_rehydrated_uniprot_entries.json",
      "sha256": "a8774a6941566e1b3801278e52d2e60e330f36178fa9f6ce987d42595c9e5ac6"
    },
    {
      "path": "data/processed/gate1/gate1_rescue_uniprot_entries.json",
      "sha256": "0c39cd16a139bcc6a1a960ff8655ce71a4e4265e4577d95049b069db212730fb"
    },
    {
      "path": "data/processed/gate1/canonical_entry_rehydration_receipt.json",
      "sha256": "ffc39dc9c3b2d627ab5c4e589fdb8fcd2c54a28b394af5af66d0c2fad8ee672f"
    },
    {
      "path": "data/processed/gate1/source_conflict_query_cache/3bb4c5c9d57c79052d025d65.json",
      "sha256": "8741b8db65673248f574b2045a63591ab384624d9336869cb538dec211b107e9"
    },
    {
      "path": "data/processed/gate1/source_conflict_query_cache/80c1e0ed19c43d0fe1950307.json",
      "sha256": "95c587c71baf45265197060e2f2e2194fd4afddce6275fb0a34594a0ed34913f"
    },
    {
      "path": "data/processed/gate1/source_conflict_query_cache/afb1e01bcecb93d38d93ccb8.json",
      "sha256": "a851a4ab39e32c20d1684f8e841fbdef4901d1659ce649ff115203a8af52e2a4"
    }
  ],
  "limitations": [
    "Plasma/tissue mentions indicate association or detection, not exclusive source, leakage or secretion mechanism.",
    "Incomplete target association annotation makes target ratios conservative annotation counts rather than tissue-origin prevalence; a canonical secreted tear protein may remain Other when allowed UniProt fields lack a lacrimal/tear mention.",
    "Only reported UP/DOWN genes form 2x2 backgrounds; no unreported or undetected proteins are classified as unchanged.",
    "Conflicting gene directions are excluded and listed. One-direction tables and constant-compartment tables are NA.",
    "One:many targets are kept as separate verified gene keys, with non-one2one labels; genes within orthology groups and experiments are not necessarily statistically independent.",
    "Ig and other nonstrict L2 remain visible only in source-protein descriptive panel.",
    "Core annotations are a separate view; all per-cohort strict reported directions define enrichment backgrounds.",
    "UP-only reports can dominate aggregate subtype UP denominators; all_scopes versus bidirectional_only summaries are reporting-coverage sensitivity analyses, not confirmation of general secretion biology."
  ],
  "source_receipts": [
    {
      "path": "data/processed/gate1/gene_direction_evidence.tsv",
      "sha256": "e3519580577a125ff3a4e148375ca4fb42847c93fa01249fdf220be7ad574508"
    },
    {
      "path": "data/processed/uniprot_candidates_v2.json",
      "sha256": "40261391fe436a790f7be43fbd530c1ea81f2e51361c44fce91b3faa4fac31f4"
    },
    {
      "path": "data/processed/gate1/protein_compartment_annotations.tsv",
      "sha256": "d84739d4d306eb44f056a3795a10981d35ca5c5e66f8f0d3da34cf7139cfb35d"
    },
    {
      "path": "data/processed/gate1/human_subtype_consensus.tsv",
      "sha256": "bb94368d13f050f464b865028c13b3d0aba643e3c894679e97382d4be63209f6"
    },
    {
      "path": "data/processed/gate1/api_cache/uniprot_A0A5F4C7V2.json",
      "sha256": "14a2000966302dc578453f9ab9bd403bb1897cefbac9ac3e8daa3786873b248c"
    }
  ]
}

区室标签是可追溯的UniProt注释规则推断，并非犬泪液组织来源或渗漏的实验验证。单向表无方向对照时Fisher不可检验。STT为线性润湿长度代理而非体积流率；均值乘积不是个体分泌通量平均值。未报告单蛋白fold-change时，只推演临界倍数，不估算其实际绝对通量。

## 源身份修复与透明性

Gate1保留原始ID及旧命中物种。LTF、GCC2通过官方名称、条目与正交证据进行基因级救援；原登录号与论文名称冲突仍留档，未宣称重鉴定肽段。L1 IL33/PHB2冲突未救援、严格排除；多基因共享蛋白不选首个基因。全部617输入的身份审计见source_identifier_name_audit.tsv。

## 验收与暂停

最终命令python -m pytest -v -W error；实际结果见manifests/pytest_gate1.log。Gate1完整性依据manifests/gate1_sha256.json。等待用户Gate2指令。