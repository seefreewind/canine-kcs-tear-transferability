# Canine KCS–human DED tear-proteomics transferability audit

Code and processed data for a secondary computational audit by **Ling Qiu, Yu Zhang, and Sisi Xu**. Yu Zhang manages software/code. This repository supports veterinary research; it does not establish clinical diagnostic performance or commercial immunoassay cross-reactivity.

## Quick start

Use Python 3.11 or later in a virtual environment. The original environment fingerprint is `requirements_lock.txt`; `requirements.txt` lists the portable direct dependencies without pretending untested platforms have identical dependency resolution.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/prepare_data.py
python -m pytest -v -W error
```

Large TSVs are shipped as deterministic gzip streams, each below GitHub's file-size ceiling. `prepare_data.py` verifies both the distributed bytes and the decompressed frozen input SHA256 before restoring the original paths. SHA256 for all distributed files is in `PUBLICATION_SHA256.json`.

## What is included

- `src/`: original acquisition, normalization, statistical integration, sequence, triage, and figure/table-generation scripts.
- `data/processed/curated_cohorts/`: 17 original curated cohort tables; `gate1/`, `gate1_5/`, and `gate2/`: analysis-facing evidence, dual-track human consensus, parent votes, 10,000-permutation results, compartment results, sequence inputs and detailed outputs, and 41-target triage.
- `data/raw/gate2/`: public reference sequence/annotation API evidence and scale documentation used by the sequence audit; includes strict taxon provenance.
- `tables/`: machine-readable main tables. `manuscript/`: numerical provenance and verified bibliography metadata only, **no manuscript draft**.
- `reports/`: original stage reports. Later stages supersede earlier decisions; internal Gate labels are workflow stages, not independent validation cohorts.
- `manifests/`: untouched historical inventories and waiver records, for provenance. Some inventory entries refer to intentionally unshipped files; these historical inventories do **not** claim this compact public distribution is the complete private working directory.
- `validation/historical_tests/`: original historical test sources for transparency; not the compact release's default suite.

## Reproduction scope and commands

The default public tests verify distributed-data integrity, domestic-dog taxonomy, dual-track target counts, deterministic sequence/scale boundaries, and byte-equivalent triage replay. They are distinct from the **138-test full working-project Gate 3.5 suite**; that suite also required excluded historical snapshots, full retrieval receipts, manuscript drafts, and rendering outputs.

After preparing data, triage and clinical-summary replay can be run offline in a disposable copy:

```bash
python src/gate2_translational_triage.py
python src/gate2_benchmark_and_clinical_summary.py
```

Detailed sequence replay is available as `python src/gate2_epitope_and_domain_audit.py`; it recomputes full/annotated-mature-chain alignments, 15-mer windows, KT and Parker/Emini candidate regions, including alternative isoforms. It runs twice to check determinism and can require substantial memory/time. Original outputs are supplied for inspection without recomputation. Replays overwrite derived outputs; use a separate checkout when preserving the distributed snapshot.

Earlier retrieval and human-table re-extraction scripts are provided as source but require the original openly accessible source tables and API responses at their recorded paths. Those scripts may access external APIs. Source DOI/accession/path/hash fields in the cohort and four-state tables document origin. This compact archive supports **processed-data onward auditing**, and does not claim a fully offline raw-literature-to-manuscript rebuild.

## Scientific boundaries

- Parent study, not subtype row, is the independent human vote. Missing/unreported proteins are not nonsignificant observations.
- Both `Primary_All_Bidirectional` and `Sensitivity_No_IOVS` remain visible; the latter excludes the disputed IOVS parent study in full.
- Canine sequences are restricted to domestic dog **taxid:9615**. Missing exact signal annotations produce mature-chain NA; unannotated orthology is not demonstrated evolutionary loss.
- OBP2B/Can f 1 canonical identity correction applies to Gate 2 interpretation; historical Tier-3 mappings/permutation outputs are preserved.
- Schirmer wetting is a group-mean proxy, not calibrated individual volumetric flow or measured protein-specific secretion.
- KT/Parker/Emini regions are deterministic physicochemical screening proxies, not experimentally mapped or proprietary antibody-binding epitopes.
- CS-BTI weighted scoring and RWR propagation were canceled; they are not part of the analysis.

## Data rights and exclusions

Original code/documentation: MIT; original derived research tables: CC BY 4.0. Third-party source observations, UniProt/NCBI sequences/annotations, and source metadata retain their original terms and attribution. Original full texts, publisher supplementary attachments, mass-spectrometry raw files, credentials, manuscript drafts, and recursive historical snapshots are not redistributed. Sequence/annotation provenance is retained in the supplied tables and API records. Re-download source articles/supplements from their lawful providers if raw-table re-extraction is required.

## Archival record

Release `v1.0.1` enables GitHub–Zenodo automatic archival integration after direct file uploads returned HTTP 500. Its scientific source code and data are unchanged from `v1.0.0`; only archive metadata/documentation are updated. Zenodo preservation is complete: version DOI **https://doi.org/10.5281/zenodo.25368199**; all-version DOI **https://doi.org/10.5281/zenodo.25368198**. The published record contains the complete 43.7 MB GitHub source ZIP and lists all three authors in order. Future GitHub releases are automatically preserved. The earlier manual draft DOI `10.5281/zenodo.25367174` is reserved only and must not be cited as a published record. `.zenodo.json` and `CITATION.cff` preserve author order and affiliations. No ethics approval number, funding, or unreported author identifier is invented.
