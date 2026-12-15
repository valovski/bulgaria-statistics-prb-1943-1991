# Audit Trail & Source Verification Guide

## Zero Third-Party Image Redistribution Policy

In strict compliance with open-data licensing hygiene, **no scanned page images (PNG/JPEG) or PDF copies from the National Statistical Institute of Bulgaria (NSI) Digital Library are committed or redistributed in this folder**.

## How to Independently Audit Any Cell

Every canonical row in `datasets/` includes explicit provenance columns (`source_nsi_id` and `source_pages`). To audit any value against the original printed ЦСУ/NSI publication:

1. Look up the NSI identifier (`NSI01000xxxx`) in [`../../catalog.csv`](../../catalog.csv).
2. Open the direct NSI Digital Library link (`https://statlib.nsi.bg/bg/lister.php?iid=NSI01000xxxx`).
3. Navigate to the printed page number cited in the row's `source_pages` column.
4. Run `python datasets/verify_all.py` locally to reproduce all deterministic arithmetic, structural, missingness, and cross-layer checks (`0` errors).

## Planned Stratified Blind Audit Log

Prior to freezing the formal `v1.0.0` Zenodo release for peer-reviewed data paper submission, the curator will execute a seeded (`seed = 2026`) stratified random blind visual audit of **`n = 300` independent, non-summing transcribed cells** drawn across all 4 layers against local high-DPI renders, recording exact sample size, cell-level exact-match accuracy, Clopper–Pearson 95% confidence interval, and error profile here.
