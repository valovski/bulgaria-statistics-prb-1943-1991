# Audit Trail & Source Verification Guide (DOI #3: People's Republic of Bulgaria, 1943–1991)

## Zero Third-Party Image Redistribution Policy
In strict compliance with open-data licensing hygiene, **no scanned page images (PNG/JPEG) or PDF copies from the National Statistical Institute of Bulgaria (NSI) Digital Library are committed or redistributed in this repository**.

## Three-Layer Public Verification Protocol
1. **Deterministic Arithmetic & Cross-Layer Verification (`../verify_all.py`):**
   - Executes **`2,163` deterministic checks** across all `26` primary CSVs (`0` errors, `11` documented original TsSU/NSI print quirks).
2. **Permanent Cross-Artifact Integrity Gate (`../audit_integrity.py`):**
   - Enforces CSV hygiene, UNGEGN (2012) transliteration consistency, 1:1 `CODEBOOK.md` column coverage, R/Python loader path integrity, zero third-party scan leaks, and full `SHA256SUMS.txt` cryptographic verification (`0` errors).
3. **Reproducible Seeded Stratified Blind Visual Audit (`sample_blind_audit.py`):**
   - **Reproduce exact sample:** Run `python datasets/audit/sample_blind_audit.py --out audit_sample_seed2026_n300.csv` to deterministically reproduce the exact `n = 300` independent non-summing primary cell coordinates (`seed = 2026`) across all `24` eligible primary CSVs (excluding `prb_master_panel_1943_1991.csv` and `region_crosswalk_1946_1991.csv`).
   - **Archival zero-cell rule:** A printed dash (`—` or `-`) in a numeric count cell denotes a true zero (`0`).
   - **Statistical precision:** Cell-level verbatim accuracy is reported with exact conservative **95% Clopper–Pearson binomial confidence intervals** prior to tagging frozen `v1.0.0` on Zenodo.

## How to Independently Audit Any Cell
1. Look up the NSI identifier (`NSI01000xxxx`) in [`../../catalog.csv`](../../catalog.csv).
2. Open the direct NSI Digital Library URL (`https://statlib.nsi.bg/bg/lister.php?iid=NSI01000xxxx`).
3. Navigate to the printed page cited in `source_ref` / `source_pages`.
