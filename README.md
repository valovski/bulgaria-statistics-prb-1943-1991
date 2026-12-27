# Statistical Dataset Collection of the People's Republic of Bulgaria (1943–1991)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25501525.svg)](https://doi.org/10.5281/zenodo.25501525) [![Verify Datasets](https://github.com/valovski/bulgaria-statistics-prb-1943-1991/actions/workflows/verify.yml/badge.svg)](https://github.com/valovski/bulgaria-statistics-prb-1943-1991/actions/workflows/verify.yml) [![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](LICENSE)

> **[Българска версия / Bulgarian Overview (`README_BG.md`)](README_BG.md)** · **[Пълна методология на български (`METHODOLOGY_BG.md`)](datasets/METHODOLOGY_BG.md)**

> **ALPHA PRE-RELEASE NOTICE (`v0.9.1-alpha` — AI-ASSISTED / UNAUDITED):** All `28` primary CSV tables were visually transcribed (**0% raw OCR for numeric cells**) from `83` official NSI Digital Library volumes via an AI-assisted multimodal vision workflow (primary visual transcription & engineering: Google Gemini Neon, High thinking level — initially designated Gemini 4 Neon, Dec 2026; 135-table visual printed-header & semantic-drift audit: Google Gemini Hydrogen, Dec 2026; full AI transparency matrix in `datasets/METHODOLOGY_EN.md`) (December 2026) and passed **`2,408` deterministic checks (`verify_all.py`, `0` errors)** plus **`2,500+` cross-artifact integrity checks (`audit_integrity.py`, `0` errors)**, alongside an exhaustive visual audit of all chapter methodological notes, standalone prefaces (`Цени`, `Здравеопазване`, censuses, housing, crime, okruzi, sociology), and every table/cell-level footnote across all **`583/583` unique cited PDF pages**. However, **prose documentation is AI-drafted and the curator's independent stratified blind visual audit (`n = 150` / DOI (`450` pooled), `seed = 2026`, exact Clopper–Pearson 95% CI) and manual line-by-line review/rewrite have NOT yet been completed.** Published transparently as **`v0.9.1-alpha`**: researchers using this pre-release should cite the exact version (`v0.9.1-alpha`) and cross-check critical values against the cited primary NSI pages ahead of the frozen, manually audited `v1.0.0` release.

**Curator:** Vladimir Valovski, Sofia University "St. Kliment Ohridski" ([ORCID: 0009-0000-6215-0707](https://orcid.org/0009-0000-6215-0707))
**License:** [CC BY 4.0](LICENSE) (applies strictly to curated structured datasets, code, and documentation; zero third-party NSI scans redistributed)
**Primary Source Archive:** National Statistical Institute of Bulgaria Digital Library ([statlib.nsi.bg](https://statlib.nsi.bg/bg)) — see [`catalog.csv`](catalog.csv) (`83` volumes)

---

## Companion Collections (1880–1991 Bulgarian Statistical Series)
To preserve strict institutional and methodological separation across political-economic regimes (avoiding silent splicing of Kingdom gold/paper leva into socialist leva or MPS Net Material Product into SNA GDP), the 111-year statistical collection is distributed as three companion repositories:
1. **DOI #1 (`1880–1942`):** Kingdom of Bulgaria Statistical Yearbooks (`valovski/bulgaria-statistics-1880-1942`, Zenodo Concept DOI `10.5281/zenodo.24783494`)
2. **DOI #2 (`1880–1944`):** Censuses, Special Surveys, and Thematic Statistical Publications of the Kingdom of Bulgaria (`valovski/bulgaria-statistics-censuses-surveys-1880-1944`, DOI [`10.5281/zenodo.25501203`](https://doi.org/10.5281/zenodo.25501203))
3. **DOI #3 (`1943–1991`, this repository):** Statistical Dataset Collection of the People's Republic of Bulgaria (`valovski/bulgaria-statistics-prb-1943-1991`, DOI [`10.5281/zenodo.25501525`](https://doi.org/10.5281/zenodo.25501525))

---

## Repository Structure (Organized by Unit of Analysis)

### Layer 01 — National Time Series (`datasets/01_national_time_series/`)
- **Master Panel:** [`prb_master_panel_1943_1991.csv`](datasets/01_national_time_series/prb_master_panel_1943_1991.csv) (`49 years × 127 columns`, 1:1 provenance in [`datasets/master_panel_provenance.csv`](datasets/master_panel_provenance.csv))
- **16 Primary Annual Tables (`tables/`):**
  - `demography_01_population_vital_1943_1991.csv` (`49 × 24`) — population, urban/rural, vital events & rates
  - `demography_02_life_expectancy_fertility_1946_1991.csv` (`65 × 34`) — all 10 postwar life tables (`e0..e60, q0`), annual TFR/NRR, urban/rural ASFR
  - `macro_01_nmp_gdp_accumulation_1948_1991.csv` (`44 × 24`) — GSP, NMP, sectoral shares, consumption/accumulation, and 1980–1991 SNA GDP bridge
  - `economy_01_prices_retail_trade_1952_1991.csv` (`40 × 18`) — retail trade turnover & volume indices, state RPI, cooperative farmers' market price index, and 1990–1991 CPI liberalization shock
  - `industry_01_output_energy_physical_1944_1991.csv` (`40 × 19`) — industrial output indices, Group A/B shares, electricity, coal, steel, cement, textiles, food
  - `agriculture_01_collectivization_yields_1944_1991.csv` (`39 × 24`) — TKZS collectivization, socialist vs. personal plots, crops, yields, livestock, tractors
  - `trade_01_foreign_trade_cmea_west_1944_1991.csv` (`39 × 21`) — valuta-leva turnover/balance & CMEA/USSR/OECD bloc shares (incl. 1944→1945 USSR pivot `0.6% → 90.1%`)
  - `labor_01_employment_wages_sectors_1948_1991.csv` (`42 × 36`) — total & sectoral employment, nominal/real wages, minimum wage, 1990–1991 unemployment
  - `labor_02_female_employment_pensions_1948_1991.csv` (`44 × 39`) — female labor-force share across sectors (`25.8% → 50.2%`) & full 44-year pension system
  - `living_standards_01_consumption_durables_savings_1952_1991.csv` (`40 × 25`) — real income index, per-capita food/goods, TV/fridge/washer/car saturation, DSK savings
  - `education_01_schools_universities_1944_1991.csv` (`47 × 26`) — kindergartens, general, vocational, technicums, semi-higher & university institutions/students/graduates
  - `health_01_hospitals_doctors_morbidity_1944_1991.csv` (`47 × 25`) — hospitals, beds, physicians, dentists, nurses, creches & 6 infectious diseases
  - `health_02_causes_of_death_1960_1991.csv` (`32 × 21`) — national causes of death (cardiovascular, cancer, respiratory, digestive, infectious/TB, external & suicides) across ICD-5/7/8/9 revisions
  - `culture_01_press_books_cinemas_chitalishta_tv_1944_1991.csv` (`45 × 24`) — theaters, cinemas, chitalishta, libraries, books, press, museums, radio & TV
  - `justice_01_crime_convictions_juveniles_1944_1991.csv` (`48 × 33`) — unbroken annual convictions, political offenses ("crimes against the Republic"), juveniles, recidivists, socialist vs. personal theft, prison & death sentences
  - `politics_01_elections_bkp_mass_orgs_1945_1991.csv` (`323 × 13`) — 1945/1946 legislative elections, 1956–1964 People's Councils & 16 political/mass organizations, 1986/1988 party/sex/class composition

### Layer 02 — Censuses & Surveys (`datasets/02_censuses_and_surveys/`)
- `census_01_population_ethnicity_education_1946_1985.csv` (`286 × 13`) — all 5 PRB censuses (`1946, 1956, 1965, 1975, 1985`): sex/residence, age, harmonized Age 8+ education, social group, marital status, 1946 religion, 1946/1956 national + 1965 cities-only ethnicity (with archival documentation of the 1985 Revival Process omission)
- `households_01_budgets_social_groups_1965_1990.csv` (`942 × 13`) — household income & expenditure budgets by social group (workers, employees, collective farmers; incl. 1991 price-liberalization shock)
- `housing_01_dwellings_utilities_censuses_1956_1985.csv` (`438 × 15`) — 4 housing censuses (`1956–1985`): construction materials, periods, rooms, water/sewer/bath/heating, state vs. private ownership, m²/capita
- `living_standards_02_wage_income_inequality_1989.csv` (`223 × 13`) — late-socialist wage and household-income bracket distributions (`1989`)
- `sociology_01_town_and_village_1986.csv` (`625 × 12`) — national *Градът и селото – 86* sociological survey (`N = 10,381`): class structure, 1962/1968/1986 religiosity & denominations, BKP social composition, informal plot/canning economy, media & internal migration

### Layer 03 — Regions (`datasets/03_regions/`)
- `region_crosswalk_1946_1991.csv` (`28 × 16`) — boundary harmonization from 13 Okruzi (`1949–1958`) → 28 Okruzi (`1959–1987`) → 9 Oblasti (`1987–1999`), documenting exact 1-to-1 nesting vs. 2 minor 1987 splits
- `okruzi_01_28_okruzi_panel_1960_1986.csv` (`196 × 25`) — all 28 Okruzi across 7 benchmark years (`1960, 1965, 1970, 1975, 1980, 1985, 1986`), summing cleanly to published national totals
- `oblasti_01_9_oblasti_panel_1987_1991.csv` (`45 × 25`) — all 9 Oblasti across `1987–1991` (incl. 1991 registered unemployment), summing cleanly to published national totals
- `cities_01_urban_population_1946_1991.csv` (`52 × 12`) — all 52 Bulgarian cities with `≥ 20,000` inhabitants in 1991 across `1946–1991`

### Layer 04 — International (`datasets/04_international/`)
- `intl_01_cmea_oecd_macro_living_standards_1960_1990.csv` (`240 × 23`) — 30 CMEA/OECD/global countries × 8 benchmark years (secondary UN/FAO/CMEA compilations republished by NSI)
- `intl_02_world_vital_stats_comparative_1960_1990.csv` (`396 × 17`) — 44 countries × 9 benchmark years (vital rates & life expectancy)

---

## Formats, Loaders & Verification
- **Formats:** `28` UTF-8 CSVs + `28` SPSS `.sav` files ([`datasets/README_SPSS.md`](datasets/README_SPSS.md)) + `4` Excel `.xlsx` workbooks ([`datasets/README_EXCEL_R_PYTHON.md`](datasets/README_EXCEL_R_PYTHON.md)) + OWID/Gapminder exports ([`datasets/exports/owid_gapminder/README_OWID_GAPMINDER.md`](datasets/exports/owid_gapminder/README_OWID_GAPMINDER.md)) + Frictionless [`datapackage.json`](datapackage.json).
- **Quick Loaders:** [`load_datasets.py`](load_datasets.py) (Python) and [`load_datasets.R`](load_datasets.R) (R).
- **Documentation:** [`datasets/CODEBOOK.md`](datasets/CODEBOOK.md) (compiled via [`datasets/build_codebooks.py`](datasets/build_codebooks.py) from [`datasets/codebook_master.csv`](datasets/codebook_master.csv) alongside standalone per-table codebooks in `datasets/codebooks/`) (1:1 dictionary for all 28 tables), [`datasets/METHODOLOGY_EN.md`](datasets/METHODOLOGY_EN.md), [`datasets/METHODOLOGY_BG.md`](datasets/METHODOLOGY_BG.md), [`datasets/PROVENANCE_AND_EXCLUSIONS.md`](datasets/PROVENANCE_AND_EXCLUSIONS.md), [`datasets/DATA_COVERAGE_MATRIX.md`](datasets/DATA_COVERAGE_MATRIX.md), [`datasets/ARCHIVAL_FOOTNOTES.md`](datasets/ARCHIVAL_FOOTNOTES.md), [`CHANGELOG.md`](CHANGELOG.md), [`datasets/audit/README.md`](datasets/audit/README.md).
- **Reproducible Verification:**
  ```bash
  python datasets/verify_all.py
  python datasets/audit_integrity.py
  python datasets/audit/sample_blind_audit.py
  ```

---

### Cross-DOI Companion Guide (`1880–1991`)
See [`CROSS_DOI_GUIDE.md`](CROSS_DOI_GUIDE.md) for the domain-by-domain table mapping across all three companion repositories (`DOI #1` Yearbooks `1880–1942`, `DOI #2` Censuses & Surveys `1880–1944`, and `DOI #3` PRB `1943–1991`) and key regime/currency/boundary bridging rules.

## Citation

> Valovski, V. (2026). *Statistical Dataset Collection of the People's Republic of Bulgaria (1943–1991)* (0.9.1-alpha) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25501525  
> **Zenodo Community (all 3 collections):** https://zenodo.org/communities/bulgaria-statistics
