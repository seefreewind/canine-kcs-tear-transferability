# Gate 3.4 finalization audit

The full project suite passed 130 tests with warnings treated as errors: 0 warnings, 0 failures, 1188.85 seconds. Command: `python -m pytest -v -W error -p src.gate3_pytest_plugin --basetemp=manuscript/pytest_tmp`.

## Current presentation and numerical integrity

The current editable manuscript contains 4,875 main-text words, counted independently from DOCX paragraphs, a 289-word citation-free abstract, and 51 API-verified references with bidirectional citation closure. All 76 numerical display/source checks pass. Frozen upstream numerical inputs and triage categories were not recalculated or changed.

Five figures retain 600-DPI TIFF, 300-DPI PNG, and vector PDF outputs. Figure 2C has 93 critical geometry checks, Figure 3 has 20, and Figure 5 has 83,890: zero overlaps in all three. The regression suite rebuilds the critical Matplotlib panels and independently calls the renderer on the current artists, then compares the measured glyph bounds to the saved receipts. Callout arrows are excluded from annotation glyph bounds; actual curves, markers, and reference-line intersections remain checked. There is no outside-canvas text. The complete Word document was rendered and visually reviewed across 41 pages; the former blank page following Figure 2 was removed.

Table 1 preserves all 28 contrasts and source sample sizes, with Citation/DOI display, Muttuvelu spelling, normalized sampling vocabulary, and repeated headers. Table 2 retains the same 25 data rows and explicitly identifies its representative scope within the 41-target panel. Table 3 retains eight risk/category rows, the five-of-23 example clarification, and natural dual-track names. All three preserve three-rule borders, unsplit rows, and their intended landscape/portrait sections.

## Cached reference repair

Exact-DOI cached Crossref and Europe PMC receipts support Unicode-safe normalization of 841 author records across the unchanged 51-reference set. Raw API receipts and raw author metadata remain preserved. Corrected display forms include Lapšanská M, Cehofski LJ, Pérez-Perdomo M, Havanapan PO, Merayo-Lloves J, and Winiarczyk S. Nonbreaking spaces in Jose da Costa Gonzales were removed. Accented uppercase initials are preserved, including Ľ; they are not dropped by an ASCII-only filter. Merayo-Lloves is an explicitly recorded presentation-case normalization of the cached family spelling.

## Historical regression scope

All 1,470 files registered by the Gate 3.3 manifest remain byte-identical in `manuscript/gate3_4/gate3_3_snapshot/`, together with the unchanged old manifest and the minimal frozen upstream dependencies required to execute its contracts. All historical manifest file hashes are unchanged. Gate 3.3 tests that specifically require its prose and raw-DOI table schema run against that frozen version through the version-scoping pytest plugin. Current Gate 3.4 tests independently verify the intentionally revised prose, Unicode authors, source-projected tables, numerical displays, scientific boundaries, renderer geometry, and current citation closure. This preserves historical contracts without treating the requested Abstract/Methods changes as regressions.

## Author-supplied information still required

Nine original `[AUTHOR_METADATA_PLACEHOLDER]` occurrences remain unchanged across the manuscript and cover letter. Required information comprises authors, affiliations, ORCID, corresponding contact/email, public repository URL, competing interests, funding/grant information, author contributions, acknowledgments, suggested reviewers, cover-letter author approval/originality/exclusive-submission confirmations, and signatory details. The existing secondary-public-data ethics statement requires author/institutional review; no new approval number was invented.

The final file inventory is `manifests/gate3_4_sha256.json`. This patch stops at manuscript finalization; no submission has been sent.
