# IBM SPSS Statistics — User Guide and Variable Specification — DOI #3 (`v0.9.1-alpha`, 28 `.sav` Files)

All **28 `.sav` files** across `01_national_time_series/spss/`, `02_censuses_and_surveys/spss/`, `03_regions/spss/`, and `04_international/spss/` are native UTF-8 IBM SPSS datasets built and verified 1:1 against their primary CSV tables via `pyreadstat`.

## 1. Variable Naming, DDI Labels, Types and `SYSMIS` Guarantees

- **Exact 1:1 Variable-Name and String Parity (Zero Truncation):** Every column across all `28` `.sav` files preserves its exact primary CSV variable name and full UTF-8 string width (verified cell-by-cell against CSVs).
- **DDI Variable Labels, Value Labels and Measurement Levels:** Every variable carries a descriptive English DDI label with explicit units (`persons`, `thousand leva`, `valuta leva`, `%`, `per 1,000`, `sq. km`, etc.), native SPSS measurement levels (`scale` for numeric counts/rates/amounts; `nominal` or `ordinal` for codes, flags, and text), and Value Labels on coded flags (`flag_currency_regime`, `flag_accounting_regime`, etc.).
- **Missingness Semantics (`SYSMIS`, All Rows Preserved):**
  - Original TsSU/NSI print **`—` (em-dash)** = true numeric **`0`**.
  - Original print **`.` / `...` / blank / suppressed or uncollected category** (e.g., omitted `1975` and `1985` ethnic census tabulations) = SPSS System-Missing (**`SYSMIS`**) for numeric columns and `""` for string columns. Missing values are never imputed or zero-filled.

---

## 2. Unweighted vs. Multi-Panel Filter Rules

Always check the panel-filter and currency-regime rules below before running `SUM`, `FREQUENCIES`, or `CROSSTABS`.

### Layer 01 — National Time Series (`01_national_time_series/spss/`, 17 files — Do NOT use `WEIGHT BY`)
- **Single-row annual series (`15` files):** `prb_master_panel_1943_1991.sav` (`49 × 127`), `agriculture_01` (`39 × 24`), `culture_01` (`45 × 24`), `demography_01` (`49 × 24`), `economy_01` (`40 × 18`), `education_01` (`47 × 26`), `health_01` (`47 × 25`), `health_02` (`32 × 21`), `industry_01` (`40 × 19`), `justice_01` (`48 × 33`), `labor_01` (`42 × 36`), `labor_02` (`44 × 39`), `living_standards_01` (`40 × 25`), `macro_01` (`44 × 24`), `trade_01` (`39 × 21`).
  - **Currency-regime guard:** Filter or stratify by `flag_currency_regime` (`'pre_1952_old_lev'`, `'1952_1961_reform_lev'`, `'1962_1991_new_lev'`) before comparing nominal leva series across the `1952` and `1962` monetary reforms.
  - **Accounting-regime guard (`macro_01`, `prb_master_panel`):** Use `flag_accounting_regime` to distinguish MPS Net Material Product (`nmp_*`) from the `1980–1991` SNA GDP bridge (`gdp_*`).
- **Multi-record national tables (`2` files — Filter before aggregating):**
  - `demography_02_life_expectancy_fertility_1946_1991.sav` (`65 × 34`) — Filter `record_type` (`life_table` vs. `annual_fertility`) and `residence`.
  - `politics_01_elections_bkp_mass_orgs_1945_1991.sav` (`323 × 13`) — Filter `panel_section` and `year`.

### Layer 02 — Censuses and Surveys (`02_censuses_and_surveys/spss/`, 5 files — MANDATORY Panel Filters)
1. `census_01_population_ethnicity_education_1946_1985.sav` (`286 × 13`) — Filter ONE `panel_section`, ONE `census_year`, and ONE `universe_scope` before summing or applying `WEIGHT BY total.`.
2. `households_01_budgets_social_groups_1965_1990.sav` (`942 × 13`) — Survey averages per household/capita; do NOT apply `WEIGHT BY`. Filter `social_group_en`, `budget_side` (`income` vs. `expenditure`), and `year`.
3. `housing_01_dwellings_utilities_censuses_1956_1985.sav` (`438 × 15`) — Filter ONE `panel_section`, ONE `census_year`, and ONE `residence` (`total` vs. `urban`/`rural`).
4. `living_standards_02_wage_income_inequality_1989.sav` (`223 × 13`) — Filter ONE `panel` and ONE `subgroup_en`.
5. `sociology_01_town_and_village_1986.sav` (`625 × 12`) — Filter ONE `panel_section` and `survey_year` (`1962`, `1968`, or `1986`).

### Layer 03 — Regions (`03_regions/spss/`, 4 files — Do NOT use `WEIGHT BY`)
1. `okruzi_01_28_okruzi_panel_1960_1986.sav` (`196 × 25`) — Filter ONE `year` (`1960`–`1986`, 7 benchmarks); all 28 Okruzi sum cleanly to national totals.
2. `oblasti_01_9_oblasti_panel_1987_1991.sav` (`45 × 25`) — Filter ONE `year` (`1987`–`1991`); all 9 Oblasti sum cleanly to national totals.
3. `cities_01_urban_population_1946_1991.sav` (`52 × 12`) — Wide table of 52 cities with `>= 20,000` residents in 1991.
4. `region_crosswalk_1946_1991.sav` (`28 × 16`) — Administrative lookup (`13 Okruzi → 28 Okruzi → 9 Oblasti`).

### Layer 04 — International (`04_international/spss/`, 2 files — Do NOT use `WEIGHT BY`)
1. `intl_01_cmea_oecd_macro_living_standards_1960_1990.sav` (`240 × 23`) — Secondary compiled UN/FAO/CMEA panel (`30` countries × `8` benchmark years).
2. `intl_02_world_vital_stats_comparative_1960_1990.sav` (`396 × 17`) — Secondary compiled vital rates and life expectancy (`44` countries × `9` benchmark years).

---

## 3. Ready-to-Run SPSS Syntax Examples

```spss
* Example 1: Female labor-force share and real wages under the post-1962 new lev.
GET FILE='01_national_time_series/spss/labor_02_female_employment_pensions_1948_1991.sav'.
TEMPORARY.
SELECT IF (flag_currency_regime = '1962_1991_new_lev').
DESCRIPTIVES VARIABLES=female_workers_employees_total_pct avg_pension_annual_leva.

* Example 2: 28-Okruzi regional urbanization in 1985.
GET FILE='03_regions/spss/okruzi_01_28_okruzi_panel_1960_1986.sav'.
TEMPORARY.
SELECT IF (year = 1985).
COMPUTE urban_share_pct = 100 * pop_urban / pop_total.
DESCRIPTIVES VARIABLES=pop_total urban_share_pct.
```
