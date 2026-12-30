# Statistical Dataset Collection of the People's Republic of Bulgaria (1943–1991)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25501525.svg)](https://doi.org/10.5281/zenodo.25501525) [![Verify Datasets](https://github.com/valovski/bulgaria-statistics-prb-1943-1991/actions/workflows/verify.yml/badge.svg)](https://github.com/valovski/bulgaria-statistics-prb-1943-1991/actions/workflows/verify.yml) [![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)

> **[Българска версия / Bulgarian Overview (`README_BG.md`)](README_BG.md)** · **[Пълна методология на български (`METHODOLOGY_BG.md`)](datasets/METHODOLOGY_BG.md)**

> **ALPHA PRE-RELEASE NOTICE (`v0.9.1-alpha`; AI-ASSISTED / UNAUDITED):** All `28` primary CSV tables (`83` official CSO/NSI Digital Library volumes) were visually transcribed (**0% raw OCR for numeric cells, table headers, category labels, or archival footnotes** — with literal English translation anchored to verbatim printed Bulgarian/French headers specifically to prevent semantic drift) via an AI-assisted multimodal vision workflow (primary visual transcription and engineering: **Google Gemini Neon**, `High` thinking level; initially designated `Gemini 4 Neon`, Dec 2026; visual printed-header and semantic-drift audit: **Google Gemini Hydrogen**, Dec 2026; full AI transparency matrix in [`datasets/METHODOLOGY_EN.md`](datasets/METHODOLOGY_EN.md)) and passed **`2,408` deterministic arithmetic/cross-layer checks (`verify_all.py`, `0` errors)** plus **`5,901` cross-artifact integrity checks (`audit_integrity.py`, `0` errors)**, alongside a complete visual audit of all chapter methodological notes, standalone prefaces (`Цени`, `Здравеопазване`, censuses, housing, crime, okruzi, sociology), and every table/cell-level footnote across all **`583/583` unique cited PDF pages**. However, **prose documentation is AI-drafted and the curator's independent stratified blind visual audit (`n = 370` / DOI [`1,110` pooled across DOIs #1–#3], `seed = 2026`, exact Clopper–Pearson 95% CI + Horvitz–Thompson weighting) and manual line-by-line review/rewrite have NOT yet been completed.** Published transparently as a versioned Alpha pre-release (`v0.9.1-alpha`): researchers using this pre-release should cite this exact version and cross-check critical values against the cited primary NSI pages ahead of the frozen, manually audited `v1.0.0` release.

This repository contains structured, machine-readable statistical datasets covering Bulgaria from `1943` through `1991` (wartime transition, the People's Republic of Bulgaria `1946–1990`, and initial post-socialist transition `1990–1991`), visually digitized (**0% raw OCR for numeric cells, table headers, category labels, or archival footnotes** — with literal English translation anchored to verbatim printed Bulgarian/French headers specifically to prevent semantic drift) from **83 official publications** of the Central Statistical Office (CSO / ЦСУ) and the National Statistical Institute of Bulgaria (NSI; [NSI Digital Library](https://statlib.nsi.bg/bg)). Original NSI archival PDFs and scanned page images are **not** redistributed here; bibliographic metadata and exact catalog identifiers (`NSI01000xxxx`) for all 83 volumes are recorded in [`catalog.csv`](catalog.csv) / [`catalog.json`](catalog.json).

**Curator:** Vladimir Valovski, Sofia University "St. Kliment Ohridski" ([ORCID: 0009-0000-6215-0707](https://orcid.org/0009-0000-6215-0707))

---

## 1. Collection at a glance

| Metric | Value |
| :--- | :--- |
| **Time Span** | `1943–1991` (Wartime transition, People's Republic of Bulgaria, and 1990–1991 transition bridge) |
| **Primary CSV Tables** | **28** UTF-8 (no BOM, LF) CSVs across **4 Unit-of-Analysis layers** |
| **Total Structured Data** | **4,504** data rows · **80,342** cells · **717** documented variables |
| **Primary Source Volumes** | **83** official CSO/NSI Yearbooks, censuses and thematic volumes indexed in [`catalog.csv`](catalog.csv) / [`catalog.json`](catalog.json) (`583` cited pages) |
| **Deterministic Verification** | **`2,408`** arithmetic/cross-layer checks ([`verify_all.py`](datasets/verify_all.py)) + **`5,901`** integrity checks ([`audit_integrity.py`](datasets/audit_integrity.py)): **`0` errors** |
| **Confirmed Source Quirks** | **11** original CSO/NSI printing/addition/reporting quirks preserved verbatim and documented |
| **Distribution Formats** | Primary CSV · 4 multi-sheet Excel `.xlsx` · 28 DDI-labeled SPSS `.sav` · OWID/Gapminder exports · Frictionless [`datapackage.json`](datapackage.json) |
| **Release Version and DOI** | **`v0.9.1-alpha`** · Concept DOI [`10.5281/zenodo.25501525`](https://doi.org/10.5281/zenodo.25501525) |
| **License** | **CC BY 4.0** (curated datasets, schemas, scripts and docs; original NSI volumes remain public domain under Bulgarian Copyright Act Art. 4) |

---

## 2. Companion collections (`1880–1991`)

To preserve strict institutional and methodological separation across political-economic regimes (avoiding silent splicing of Kingdom gold/paper leva into socialist leva or MPS Net Material Product into SNA GDP), the 111-year statistical archive is distributed as three companion repositories in Zenodo Community [`bulgaria-statistics`](https://zenodo.org/communities/bulgaria-statistics):

| Collection | Time Span | Archival Scope | GitHub Repository | Concept DOI |
| :--- | :--- | :--- | :--- | :--- |
| **DOI #1** | `1880–1942` | Statistical Yearbooks of the Kingdom of Bulgaria (`23` vols., `82` CSVs) | [`valovski/bulgaria-statistics-1880-1942`](https://github.com/valovski/bulgaria-statistics-1880-1942) | [`10.5281/zenodo.24783494`](https://doi.org/10.5281/zenodo.24783494) |
| **DOI #2** | `1880–1944` | Censuses, Special Surveys and Thematic Publications (`61` vols., `27` CSVs) | [`valovski/bulgaria-statistics-censuses-surveys-1880-1944`](https://github.com/valovski/bulgaria-statistics-censuses-surveys-1880-1944) | [`10.5281/zenodo.25501203`](https://doi.org/10.5281/zenodo.25501203) |
| **DOI #3 *(this repository)*** | `1943–1991` | People's Republic of Bulgaria Statistical Collection (`83` vols., `28` CSVs) | [`valovski/bulgaria-statistics-prb-1943-1991`](https://github.com/valovski/bulgaria-statistics-prb-1943-1991) | [`10.5281/zenodo.25501525`](https://doi.org/10.5281/zenodo.25501525) |

See [`CROSS_DOI_GUIDE.md`](CROSS_DOI_GUIDE.md) for the domain-by-domain table mapping across all three repositories and explicit regime, currency, and boundary bridging rules.

---

## 3. Repository structure (by unit of analysis)

All **28 primary CSV tables** are strictly separated by **Unit of Analysis** into four layers inside `datasets/`:

| Layer | Directory | Tables | Unit of Analysis | Core Domains |
| :---: | :--- | :---: | :--- | :--- |
| **01** | [`datasets/01_national_time_series/`](datasets/01_national_time_series/) | **17** | `Bulgaria × Year` | 49-year by 127-column Master Panel (`prb_master_panel_1943_1991.csv`, 1:1 provenance in [`master_panel_provenance.csv`](datasets/master_panel_provenance.csv)) + 16 annual series: population and vital stats, life tables and fertility (`1946–1991`), MPS NMP and SNA GDP bridge (`1948–1991`), retail prices and 1991 CPI shock, industry and energy, TKZS collectivization and yields, CMEA/USSR/OECD foreign trade, employment/wages, female labor and pensions, consumption/durables/DSK savings, education, health, national causes of death (`1960–1991`), culture/TV, criminal convictions, and elections/BKP/mass organizations |
| **02** | [`datasets/02_censuses_and_surveys/`](datasets/02_censuses_and_surveys/) | **5** | `Subgroup Cell / Survey` | All 5 PRB population censuses (`1946, 1956, 1965, 1975, 1985` incl. archival documentation of the 1975/1985 ethnicity omission), household budgets by social group (`1965–1991`), 4 housing censuses (`1956–1985`), 1989 wage/income inequality brackets, and the national *Town and Village '86* sociological survey (`N = 10,381`) |
| **03** | [`datasets/03_regions/`](datasets/03_regions/) | **4** | `Okrug / Oblast / City × Year` | [`region_crosswalk_1946_1991.csv`](datasets/03_regions/tables/region_crosswalk_1946_1991.csv) (`13 → 28 Okruzi → 9 Oblasti`), 28-Okruzi panel (`1960–1986`), 9-Oblasti panel (`1987–1991`), and 52 cities with `≥ 20,000` inhabitants (`1946–1991`) |
| **04** | [`datasets/04_international/`](datasets/04_international/) | **2** | `Country × Benchmark Year` | `secondary_compiled` UN/FAO/CMEA comparative tables republished by CSO/NSI: 30 CMEA/OECD/global economies (`1960–1990`) and 44 countries' vital rates and life expectancy (`1960–1990`) |

<details>
<summary>Complete Table Index (all 28 primary CSVs)</summary>

**Layer 01; National Time Series (`datasets/01_national_time_series/`, 17 CSVs)**
- **Master Panel:** [`prb_master_panel_1943_1991.csv`](datasets/01_national_time_series/prb_master_panel_1943_1991.csv) (`49 × 127`)
- **16 Primary Annual Tables (`tables/`):**
  1. `demography_01_population_vital_1943_1991.csv` (`49 × 24`): population, urban/rural, vital events and rates
  2. `demography_02_life_expectancy_fertility_1946_1991.csv` (`65 × 34`): all 10 postwar life tables (`e0..e60, q0`), annual TFR/NRR, urban/rural ASFR
  3. `macro_01_nmp_gdp_accumulation_1948_1991.csv` (`44 × 24`): GSP, NMP, sectoral shares, consumption/accumulation, and 1980–1991 SNA GDP bridge
  4. `economy_01_prices_retail_trade_1952_1991.csv` (`40 × 18`): retail trade turnover and volume indices, state RPI, cooperative farmers' market price index, and 1990–1991 CPI liberalization shock
  5. `industry_01_output_energy_physical_1944_1991.csv` (`40 × 19`): industrial output indices, Group A/B shares, electricity, coal, steel, cement, textiles, food
  6. `agriculture_01_collectivization_yields_1944_1991.csv` (`39 × 24`): TKZS collectivization, socialist vs. personal plots, crops, yields, livestock, tractors
  7. `trade_01_foreign_trade_cmea_west_1944_1991.csv` (`39 × 21`): valuta-leva turnover/balance and CMEA/USSR/OECD bloc shares (incl. 1944→1945 USSR pivot `0.6% → 90.1%`)
  8. `labor_01_employment_wages_sectors_1948_1991.csv` (`42 × 36`): total and sectoral employment, nominal/real wages, minimum wage, 1990–1991 unemployment
  9. `labor_02_female_employment_pensions_1948_1991.csv` (`44 × 39`): female labor-force share across sectors (`25.8% → 50.2%`) and full 44-year pension system
  10. `living_standards_01_consumption_durables_savings_1952_1991.csv` (`40 × 25`): real income index, per-capita food/goods, TV/fridge/washer/car saturation, DSK savings
  11. `education_01_schools_universities_1944_1991.csv` (`47 × 26`): kindergartens, general, vocational, technicums, semi-higher and university institutions/students/graduates
  12. `health_01_hospitals_doctors_morbidity_1944_1991.csv` (`47 × 25`): hospitals, beds, physicians, dentists, nurses, creches and 6 infectious diseases
  13. `health_02_causes_of_death_1960_1991.csv` (`32 × 21`): national causes of death (cardiovascular, cancer, respiratory, digestive, infectious/TB, external and suicides) across ICD-5/7/8/9 revisions
  14. `culture_01_press_books_cinemas_chitalishta_tv_1944_1991.csv` (`45 × 24`): theaters, cinemas, chitalishta, libraries, books, press, museums, radio and TV
  15. `justice_01_crime_convictions_juveniles_1944_1991.csv` (`48 × 33`): unbroken annual convictions, political offenses ("crimes against the Republic"), juveniles, recidivists, socialist vs. personal theft, prison and death sentences
  16. `politics_01_elections_bkp_mass_orgs_1945_1991.csv` (`323 × 13`): 1945/1946 legislative elections, 1956–1964 People's Councils and 16 political/mass organizations, 1986/1988 party/sex/class composition

**Layer 02; Censuses and Surveys (`datasets/02_censuses_and_surveys/tables/`, 5 CSVs)**
1. `census_01_population_ethnicity_education_1946_1985.csv` (`286 × 13`): all 5 PRB censuses (`1946, 1956, 1965, 1975, 1985`): sex/residence, age, harmonized Age 8+ education, social group, marital status, 1946 religion, 1946/1956 national + 1965 cities-only ethnicity
2. `households_01_budgets_social_groups_1965_1990.csv` (`942 × 13`): household income and expenditure budgets by social group (workers, employees, collective farmers; incl. 1991 price-liberalization shock)
3. `housing_01_dwellings_utilities_censuses_1956_1985.csv` (`438 × 15`): 4 housing censuses (`1956–1985`): construction materials, periods, rooms, water/sewer/bath/heating, state vs. private ownership, m²/capita
4. `living_standards_02_wage_income_inequality_1989.csv` (`223 × 13`): late-socialist wage and household-income bracket distributions (`1989`)
5. `sociology_01_town_and_village_1986.csv` (`625 × 12`): national *Градът и селото – 86* sociological survey (`N = 10,381`): class structure, 1962/1968/1986 religiosity and denominations, BKP social composition, informal plot/canning economy, media and internal migration

**Layer 03; Regions (`datasets/03_regions/tables/`, 4 CSVs)**
1. `region_crosswalk_1946_1991.csv` (`28 × 16`): boundary harmonization from 13 Okruzi (`1949–1958`) → 28 Okruzi (`1959–1987`) → 9 Oblasti (`1987–1999`), documenting exact 1-to-1 nesting vs. 2 minor 1987 splits
2. `okruzi_01_28_okruzi_panel_1960_1986.csv` (`196 × 25`): all 28 Okruzi across 7 benchmark years (`1960, 1965, 1970, 1975, 1980, 1985, 1986`), summing cleanly to published national totals
3. `oblasti_01_9_oblasti_panel_1987_1991.csv` (`45 × 25`): all 9 Oblasti across `1987–1991` (incl. 1991 registered unemployment), summing cleanly to published national totals
4. `cities_01_urban_population_1946_1991.csv` (`52 × 12`): all 52 Bulgarian cities with `≥ 20,000` inhabitants in 1991 across `1946–1991`

**Layer 04; International (`datasets/04_international/tables/`, 2 CSVs)**
1. `intl_01_cmea_oecd_macro_living_standards_1960_1990.csv` (`240 × 23`): 30 CMEA/OECD/global countries by 8 benchmark years (secondary UN/FAO/CMEA compilations republished by CSO/NSI)
2. `intl_02_world_vital_stats_comparative_1960_1990.csv` (`396 × 17`): 44 countries by 9 benchmark years (vital rates and life expectancy)

</details>

---

## 4. Distribution formats and quick start

> **Authoritative core vs. derivative exports:** The primary UTF-8 CSV tables in `datasets/`, together with `codebook_master.csv`, `cell_derivation_manifest.csv`, and `datapackage.json`, constitute the authoritative archival release. The SPSS (`.sav`), Excel (`.xlsx`), and OWID/Gapminder packages below are convenience derivative exports compiled from those primary CSVs for ready-to-use analysis and visualization.

Ready-to-use distribution packages are located in `datasets/` and [`datasets/exports/`](datasets/exports/):
- **SPSS:** `28` `.sav` files with DDI variable labels and panel-filter guidance ([`datasets/README_SPSS.md`](datasets/README_SPSS.md)).
- **Excel, R and Python:** `4` multi-sheet `.xlsx` workbooks covering all 28 tables plus starter loaders [`load_datasets.py`](load_datasets.py) and [`load_datasets.R`](load_datasets.R) ([`datasets/README_EXCEL_R_PYTHON.md`](datasets/README_EXCEL_R_PYTHON.md)).
- **OWID / Gapminder Exports (`datasets/exports/owid_gapminder/`):** Currency-regime-safe OWID national file (`owid_prb_national_1943_1991.csv`, `30` indicators) and two Gapminder Offline panels (`gapminder_prb_28_okruzi_1960_1986.csv`, `gapminder_prb_intl_cmea_oecd_1960_1990.csv`: [`README_OWID_GAPMINDER.md`](datasets/exports/owid_gapminder/README_OWID_GAPMINDER.md)).
- **Frictionless Data Package and Checksums:** [`datapackage.json`](datapackage.json) and [`SHA256SUMS.txt`](SHA256SUMS.txt).

**CLI Verification (Python 3 standard library only):**
```bash
python datasets/verify_all.py
python datasets/audit_integrity.py
python datasets/audit/sample_blind_audit.py
```

**Python:**
```python
from load_datasets import load_master_panel, load_table
mp = load_master_panel()
okruzi = load_table("okruzi_01_28_okruzi_panel_1960_1986")
```

**R:**
```r
source("load_datasets.R")
mp <- load_master_panel()
okruzi <- load_table("okruzi_01_28_okruzi_panel_1960_1986")
```

---

## 5. Documentation and verbatim codebooks

| Document | Purpose | Link |
| :--- | :--- | :--- |
| **Verbatim Codebooks** | 1:1 variable dictionary with verbatim printed BG headers, literal EN labels, `Origin` tags and `D1–D4` derivation formulas (`build_codebooks.py` from `codebook_master.csv` + `28` standalone per-table codebooks in `datasets/codebooks/`) | [`datasets/CODEBOOK.md`](datasets/CODEBOOK.md) · [`codebook_master.csv`](datasets/codebook_master.csv) · [`cell_derivation_manifest.csv`](datasets/cell_derivation_manifest.csv); `datasets/category_value_dictionary.csv` (80 visually verified 1:1 verbatim BG/FR to EN mappings for all compact `snake_case` and English category values across 3 tables, CI Gate D); permanent **CI Gate E** blocks anachronistic/ideological English modernization |
| **Methodology (EN and BG)** | Full archival provenance, digitization/verification protocol, official CSO/NSI definitions, seam audits, epistemology, CARE ethics and 2026 AI disclosure matrix | [`datasets/METHODOLOGY_EN.md`](datasets/METHODOLOGY_EN.md) · [`datasets/METHODOLOGY_BG.md`](datasets/METHODOLOGY_BG.md) |
| **Provenance, Coverage and Footnotes** | Volume/table inclusion and exclusion registry (`83` CSO/NSI vols.), Master Panel lineage, coverage matrix and table/cell-level archival footnotes (`583/583` pages) | [`PROVENANCE_AND_EXCLUSIONS.md`](datasets/PROVENANCE_AND_EXCLUSIONS.md) · [`DATA_COVERAGE_MATRIX.md`](datasets/DATA_COVERAGE_MATRIX.md) · [`ARCHIVAL_FOOTNOTES.md`](datasets/ARCHIVAL_FOOTNOTES.md) |
| **Blind Visual Audit Protocol** | Reproducible stratified random audit (`seed = 2026`, `n = 370 / DOI`, Clopper–Pearson 95% CI + Horvitz–Thompson weighting; zero NSI scans redistributed) | [`datasets/audit/README.md`](datasets/audit/README.md) |
| **Cross-DOI Guide and Changelog** | 111-year cross-repository table mapping (`1880–1991`), bridging rules and chronological version history | [`CROSS_DOI_GUIDE.md`](CROSS_DOI_GUIDE.md) · [`CHANGELOG.md`](CHANGELOG.md) |

---

## 6. Key analytical and archival notes

1. **Socialist MPS accounting vs. SNA GDP and monetary reforms (`1952`, `1962`):** Macroeconomic series before `1980` follow the CMEA Material Product System (MPS: Gross Social Product and Net Material Product, excluding non-material services): the explicit `1980–1991` SNA GDP bridge is preserved separately in `macro_01_nmp_gdp_accumulation_1948_1991.csv`. Nominal monetary figures reflect the `1952` (`100:4`/`100:1`) and `1962` (`10:1`) currency reforms and the 1991 price-liberalization shock; check `currency_regime` / `source_note` before comparing nominal values across reforms.
2. **Missingness vs. true zeros and political omissions:** Original printed `—` (zero/absent phenomenon) is encoded as `0` where representing a true zero count and as an empty cell (`""`) where structurally inapplicable; `.` / `...` (unavailable/not applicable) are always encoded as empty cells (`""` in CSV, blank `None` in Excel, `SYSMIS` in SPSS, `NA`/`NaN` in R/Python).`/`...`/unpublished cells are encoded as `""` (CSV), blank `None` (Excel), `SYSMIS` (SPSS), and `NA`/`NaN` (R/Python). State-suppressed series (such as ethnic-group breakdowns in the 1975 and 1985 censuses during the "Revival Process") are left blank and documented explicitly rather than imputed.
3. **Administrative boundary regimes (`13 → 28 Okruzi → 9 Oblasti`):** Pre-1987 (`28` Okruzi) and post-1987 (`9` Oblasti) regional panels are stored in separate files linked via [`region_crosswalk_1946_1991.csv`](datasets/03_regions/tables/region_crosswalk_1946_1991.csv), which flags the two minor 1987 okrug splits.
4. **Confirmed original CSO/NSI print quirks:** Eleven confirmed printing/addition/reporting quirks in the original 1943–1991 CSO/NSI volumes are preserved verbatim as printed and documented in [`datasets/CODEBOOK.md`](datasets/CODEBOOK.md) and [`datasets/ARCHIVAL_FOOTNOTES.md`](datasets/ARCHIVAL_FOOTNOTES.md).

---

## 7. Citation and license

Curated datasets, schemas, code, and documentation are licensed under [CC BY 4.0](LICENSE). Primary official statistics (`1943–1991`) published by the Central Statistical Office (CSO / ЦСУ) and National Statistical Institute of Bulgaria (NSI) are official public-domain publications (Bulgarian Copyright Act Art. 4; `https://statlib.nsi.bg/bg`). Zero third-party NSI scan images are redistributed. Machine-readable citation metadata is provided in [`CITATION.cff`](CITATION.cff).

> Valovski, V. (2026). *Statistical Dataset Collection of the People's Republic of Bulgaria (1943–1991)* (0.9.1-alpha) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25501525  
> **Zenodo Community (all 3 collections):** https://zenodo.org/communities/bulgaria-statistics
