# OWID and Gapminder Visualization Exports — DOI #3 (`1943–1991`, `v0.9.1-alpha`)

> **Derivative visualization export notice:** All files in this directory are secondary, visualization-ready exports derived from the authoritative primary CSV tables in `datasets/`. For exact verbatim archival values, cell-level derivation provenance, and source page citations, always reference the primary CSVs, `datasets/codebook_master.csv`, and `datasets/cell_derivation_manifest.csv`.

Ready-to-import visualization exports derived strictly from the verified primary CSVs in this collection (`0` imputation, `0` dead columns, `0` duplicate entity–year pairs):

---

## 1. Export Inventory

| File | Target Software / Format | Entities × Time | Indicators |
| :--- | :--- | :--- | :---: |
| `owid_prb_national_1943_1991.csv` | **Our World in Data (OWID Grapher)** (`Entity, Code, Year`) | Bulgaria (`BGR`), `1943–1991` | 30 |
| `gapminder_prb_28_okruzi_1960_1986.csv` | **Gapminder Offline** (`region, time`) | `28` PRB Okruzi, `1960–1986` | 8 |
| `gapminder_prb_intl_cmea_oecd_1960_1990.csv` | **Gapminder Offline** (`country, time`) | CMEA and OECD countries, `1960–1990` | 9 |

---

## 2. Design Hygiene

- **Currency-regime safety:** Raw nominal lev series crossing the `1952` and `1962` monetary reforms are excluded from `owid_prb_national_1943_1991.csv` so animated charts never mix incompatible nominal currency regimes; real indices (`1939=100`, `1952=100`, `1980=100`), physical outputs, shares (`%`), and demographic rates are included instead.
- **Strict integer time axis:** All `Year` / `time` columns are integer calendar years required by OWID Grapher and Gapminder Offline.
