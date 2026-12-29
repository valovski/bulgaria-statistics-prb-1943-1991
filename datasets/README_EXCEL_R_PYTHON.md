# CSV, Excel, R, Python and Frictionless Data Guide — DOI #3 (`v0.9.1-alpha`)

This guide specifies file formats, encodings, missing-value semantics, Excel workbook layout, OWID/Gapminder exports, and reproducible loading workflows for `bulgaria-statistics-prb-1943-1991` (DOI #3, `1943–1991`).

---

## 1. Primary CSV Format (`datasets/*/tables/*.csv` + Master Panel, 28 files)

- **Encoding and Line Endings:** Strict **UTF-8 without BOM**, RFC 4180 comma-separated, Unix LF (`\n`) line endings — verified by [`verify_all.py`](verify_all.py) and [`audit_integrity.py`](audit_integrity.py).
- **Variable Names:** Lowercase ASCII `snake_case`, 100% identical across CSV, Excel headers, `datapackage.json`, and SPSS `.sav` files (`0` truncated columns).
- **Missingness and Zero Semantics:**
  - `0` = verified true zero (original TsSU/NSI printed `—`).
  - `""` (empty cell) = missing, suppressed, or structurally inapplicable (original printed `.`, `...`, or omitted census/series cells). Zero placeholder strings (`"NA"`, `"N/A"`, `"-"`, `"..."`) appear in any CSV.

---

## 2. Pre-Formatted Microsoft Excel Workbooks (`.xlsx`, 4 Workbooks)

For spreadsheet users (especially on Windows where opening a no-BOM UTF-8 CSV directly can misread Bulgarian Cyrillic), use the four multi-sheet `.xlsx` workbooks:

| Layer | Excel Workbook | Contents |
| :--- | :--- | :--- |
| **Layer 01** | `datasets/01_national_time_series/prb_national_time_series_1943_1991.xlsx` | `prb_master_panel_1943_1991` + 16 annual national tables |
| **Layer 02** | `datasets/02_censuses_and_surveys/prb_censuses_and_surveys_1946_1990.xlsx` | 5 censuses, budgets, housing, wage inequality and 1986 survey |
| **Layer 03** | `datasets/03_regions/prb_regions_1946_1991.xlsx` | 28 Okruzi, 9 Oblasti, 52 cities and 1946–1991 crosswalk |
| **Layer 04** | `datasets/04_international/prb_international_1960_1990.xlsx` | CMEA/OECD macro and world vital statistics panels |

- Missing values are stored as true Excel blanks (`None`), never as `"NA"` text strings or zeros; numeric values use native Excel numeric types.
- To open raw CSVs in Excel manually: **Data → From Text/CSV → File Origin: `65001: Unicode (UTF-8)` → Delimiter: Comma**.

---

## 3. OWID and Gapminder Visualization Exports (`datasets/exports/owid_gapminder/`)

See [`exports/owid_gapminder/README_OWID_GAPMINDER.md`](exports/owid_gapminder/README_OWID_GAPMINDER.md) for three plug-and-play visualization CSVs:
- `owid_prb_national_1943_1991.csv` (`49 × 33`) — OWID Grapher format (`Entity,Code,Year`) with 30 non-currency-distorted physical, demographic, social, and real-index indicators.
- `gapminder_prb_28_okruzi_1960_1986.csv` (`196 × 10`) — Gapminder regional bubble-chart panel (`region,time`).
- `gapminder_prb_intl_cmea_oecd_1960_1990.csv` (`428 × 11`) — Gapminder international comparison panel (`country,time`).

---

## 4. Python (`load_datasets.py`, Pandas and `pyreadstat`)

```python
from load_datasets import list_tables, load_master_panel, load_table

mp = load_master_panel()
okruzi = load_table("okruzi_01_28_okruzi_panel_1960_1986")
```

To read native SPSS `.sav` files with DDI variable labels in Python:
```python
import pyreadstat
df, meta = pyreadstat.read_sav("datasets/03_regions/spss/okruzi_01_28_okruzi_panel_1960_1986.sav")
print(meta.column_names_to_labels["pop_urban"])
```

---

## 5. R (`load_datasets.R`, Base R / Tidyverse / `haven`)

```r
source("load_datasets.R")
list_tables()

mp <- load_master_panel()
okruzi <- load_table("okruzi_01_28_okruzi_panel_1960_1986")

# Or read native SPSS .sav with full DDI labels via haven:
library(haven)
okruzi_sav <- read_sav("datasets/03_regions/spss/okruzi_01_28_okruzi_panel_1960_1986.sav")
```

---

## 6. Frictionless Data Package (`datapackage.json`), Verification and Checksums (`SHA256SUMS.txt`)

- [`../datapackage.json`](../datapackage.json) follows **Frictionless Data Package 1.0**, declaring field types, `missingValues: [""]`, row counts, CC BY 4.0 license, and creator ORCID for all 28 primary CSVs.
- [`../SHA256SUMS.txt`](../SHA256SUMS.txt) provides Unix-LF SHA-256 checksums for every primary CSV, Excel workbook, SPSS `.sav`, OWID/Gapminder export, `datapackage.json`, and `catalog.csv`.
- Run `python datasets/verify_all.py` and `python datasets/audit_integrity.py` (Python 3 standard library only) to reproduce all verification checks.
