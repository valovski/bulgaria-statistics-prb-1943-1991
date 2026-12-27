# Codebook & Complete Variable Dictionary (DOI #3: People's Republic of Bulgaria, 1943–1991, `v0.9.1-alpha`)

> **ALPHA PRE-RELEASE NOTICE (`v0.9.1-alpha` — AI-ASSISTED / UNAUDITED):** All `28` primary CSVs were visually transcribed (`0%` raw OCR for numeric cells) from `83` NSI Digital Library volumes and passed deterministic arithmetic/structural verification (`verify_all.py`, `2,408` checks, `0` errors) plus automated cross-artifact integrity checks (`audit_integrity.py`, `1,854` checks, `0` errors) and a `100%` visual footnote audit across all `583/583` unique cited PDF pages (documented in `METHODOLOGY_EN.md` and `METHODOLOGY_BG.md`). However, per-table prose and variable descriptions were drafted with AI assistance, and the curator's independent stratified blind visual audit (`n = 300`, `seed = 2026`, Clopper–Pearson 95% CI) and manual line-by-line rewrite have **not yet been completed** ahead of the frozen `v1.0.0` release.

## Variable Provenance Taxonomy (`Origin` Column)

Every variable documented below carries an explicit `Origin` classification so zero derivations or curator-constructed helper keys are ever implicit:

| `Origin` Tag | Definition | Verification Method |
| :--- | :--- | :--- |
| `printed_primary` | Raw count, amount, wage, yield, or primary measure transcribed verbatim from the printed NSI scan (printed dash `—` → `0`). | Stratified blind visual audit (`sample_blind_audit.py`) + `verify_all.py` |
| `printed_agg_rate` | Printed NSI total, subtotal, difference, average, percentage, or vital rate copied verbatim from the source scan. | 100% deterministic arithmetic checks in `verify_all.py` (Tier 2 visual fallback only for rate-only tables) |
| `curator_derived` | Deterministic analytical variable computed by the curator from primary columns (e.g., `*_calc`, `trade_balance_*`, `enp_*`); never overwrites a printed NSI value. | Formula documented explicitly + verified in `verify_all.py` |
| `structural_key` | Curator-constructed or source-identifying key, flag, date/period plotting key (e.g., exact midpoint `period_midyear = (start + end) / 2`, `year_end`, `lower_leva`/`upper_leva`), or metadata citation. | Enforced by `audit_integrity.py` & documented with explicit rules |

## Conventions & Missing-Value Rules
- **Missing / Unavailable / Not Applicable (`...`, `.`, blank in NSI print):** Stored strictly as empty string `""` in CSV, system-missing in SPSS `.sav`, and true blank `None` in Excel `.xlsx`.
- **True Zero (`—` or `-` in a printed NSI count cell):** Stored strictly as numeric `0`.
- **Currency Regimes (`flag_currency_regime`):** `1` = pre-May 1952 lev (`1943–1951`), `2` = May 1952 reform lev (`1952–1961`), `3` = Jan 1962 10:1 redenominated lev (`1962–1991`). Retrospective NSI tables in post-1962 yearbooks generally scale historical monetary series to post-1962 leva; check each table's `source_note` before comparing nominal values across 1952, 1962, or the 1991 price-liberalization shock.
- **Accounting Regimes (`flag_accounting_regime`):** PRB macroeconomic series follow the Material Product System (MPS: Gross Social Product & Net Material Product) for `1948–1991`, bridged to the UN System of National Accounts (SNA GDP) for `1980–1991` in `macro_01_nmp_gdp_accumulation_1948_1991.csv`.
- **Transliteration:** All `*_en` columns follow the Bulgarian Law on Transliteration (2009) / UNGEGN Resolution X/6 (2012) / BGN-PCGN (2013) Streamlined System; original Bulgarian Cyrillic is preserved verbatim in `*_bg`.
- **No Double-Count Total Rows in Regional Panels:** `okruzi_01_28_okruzi_panel_1960_1986.csv` (28 Okruzi) and `oblasti_01_9_oblasti_panel_1987_1991.csv` (9 Oblasti) contain **only** individual regions (zero national total rows mixed in). In `census_01` and `housing_01`/`sociology_01`/`households_01`, always filter by `panel_section`, `universe_scope`, `residence`, and `item_level` before summing.

---

## Complete 1:1 Per-Table Variable Dictionary (All 28 Primary CSVs)

### 1. `01_national_time_series/prb_master_panel_1943_1991.csv` (49 rows × 127 columns)
- **Title:** PRB Master National Panel: Macro, Demography, Living Standards & Society (1943-1991)
- **SPSS file:** `01_national_time_series/spss/prb_master_panel_1943_1991.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1943`, `1944`, `1945` |
| `flag_currency_regime` | integer | `nominal` | `structural_key` | 1=Pre-May 1952 lev (1943-1951), 2=1952-1961 reform lev, 3=Post-Jan 1962 10:1 redenominated lev (1962-1991); NSI retrospective series are generally scaled to post-1962 leva (code (1/2/3)) | 0 | `1`, `2`, `3` |
| `flag_accounting_regime` | string | `nominal` | `structural_key` | pre_mps_transition (1943-47), mps_nmp (1948-79), mps_nmp_plus_sna_gdp_bridge (1980-91) (regime code) | 0 | `pre_mps_transition`, `mps_nmp`, `mps_nmp_plus_sna_gdp_bridge` |
| `pop_end_total` | integer | `scale` | `printed_agg_rate` | End-of-year total population (31 Dec) (persons) | 0 | `6856000`, `6913300`, `6971100` |
| `pop_end_urban` | integer | `scale` | `printed_primary` | End-of-year urban population (persons) | 0 | `1634100`, `1665500`, `1702500` |
| `pop_end_rural` | integer | `scale` | `printed_primary` | End-of-year rural population (persons) | 0 | `5221900`, `5247800`, `5268600` |
| `urban_share_pct` | numeric | `scale` | `printed_agg_rate` | Urban share of total population (%) | 0 | `23.8`, `24.1`, `24.4` |
| `marriages` | integer | `scale` | `printed_primary` | Total registered marriages | 0 | `68687`, `63050`, `82826` |
| `live_births` | integer | `scale` | `printed_primary` | Total live births | 0 | `148840`, `151013`, `166960` |
| `deaths` | integer | `scale` | `printed_primary` | Deaths (numeric value) | 0 | `88386`, `94082`, `103591` |
| `natural_increase` | integer | `scale` | `printed_agg_rate` | Natural population increase (live births minus deaths) (persons) | 0 | `60454`, `56931`, `63369` |
| `divorces` | numeric | `scale` | `printed_primary` | Total registered divorces | 18 | `1726`, `1545`, `2817` |
| `birth_rate_per1000` | numeric | `scale` | `printed_agg_rate` | Crude birth rate (per 1,000 mid-year population) (per 1,000 pop.) | 0 | `21.8`, `21.9`, `24.0` |
| `death_rate_per1000` | numeric | `scale` | `printed_agg_rate` | Crude death rate (per 1,000 mid-year population) (per 1,000 pop.) | 0 | `12.9`, `13.6`, `14.9` |
| `nat_increase_rate_per1000` | numeric | `scale` | `printed_agg_rate` | Crude natural increase rate (per 1,000 population) (per 1,000 pop.) | 0 | `8.9`, `8.3`, `9.1` |
| `imr_per1000_live_births` | numeric | `scale` | `printed_agg_rate` | Infant mortality rate under age 1 (per 1,000 live births) | 0 | `130.0`, `120.6`, `144.5` |
| `divorce_rate_per1000` | numeric | `scale` | `printed_agg_rate` | Crude divorce rate (per 1,000 population) (per 1,000 pop.) | 20 | `0.93`, `0.90`, `1.08` |
| `tfr` | numeric | `scale` | `printed_primary` | Total Fertility Rate (average children per woman) (children/woman) | 12 | `2.97`, `2.35`, `2.26` |
| `nrr` | numeric | `scale` | `printed_primary` | Net Reproduction Rate (5-decimal NSI series) (daughters/woman) | 12 | `1.11312`, `1.02399`, `0.99171` |
| `gsp_curr_mln_leva` | numeric | `scale` | `printed_primary` | Gross Social Product at current prices (MPS) (million leva) | 9 | `2431.0`, `3124.4`, `4945.2` |
| `nmp_curr_mln_leva` | numeric | `scale` | `printed_primary` | Net Material Product (National Income) at current prices (MPS) (million leva) | 9 | `1576.9`, `1876.6`, `2580.6` |
| `nmp_pc_curr_leva` | numeric | `scale` | `printed_agg_rate` | Net Material Product per capita at current prices (leva/capita) | 41 | `2314`, `2840`, `2998` |
| `nmp_real_idx_1939` | numeric | `scale` | `printed_primary` | Real Net Material Product index (1939=100) | 19 | `101.3`, `100`, `139.7` |
| `nmp_share_industry_pct` | numeric | `scale` | `printed_agg_rate` | Industry share of Net Material Product (%) | 9 | `23`, `33`, `29` |
| `nmp_share_agriculture_pct` | numeric | `scale` | `printed_agg_rate` | Agriculture share of Net Material Product (%) | 9 | `58`, `45`, `39` |
| `nmp_use_consumption_pct` | numeric | `scale` | `printed_agg_rate` | Consumption fund share of used NMP (%) | 9 | `76.2`, `69.7`, `79.7` |
| `nmp_use_accumulation_pct` | numeric | `scale` | `printed_agg_rate` | Accumulation (investment) fund share of used NMP (%) | 9 | `23.8`, `30.3`, `20.3` |
| `gdp_curr_mln_leva` | numeric | `scale` | `printed_primary` | Gross Domestic Product at current prices (SNA bridge, 1980-1991) (million leva) | 46 | `39579.2`, `45389.8`, `131058.0` |
| `gdp_pc_curr_leva` | numeric | `scale` | `printed_agg_rate` | GDP per capita at current prices (SNA bridge, 1980-1991) (leva/capita) | 42 | `2910`, `3638`, `4072` |
| `gdp_real_growth_prev_yr_pct` | numeric | `scale` | `printed_agg_rate` | Real GDP annual growth rate vs previous year (%) | 47 | `-9.1`, `-11.7` |
| `capital_investments_mln_leva` | numeric | `scale` | `printed_primary` | Total capital investments (comparable/current NSI series) (million leva) | 6 | `365.2`, `371.2`, `464.3` |
| `ind_gross_output_idx_1939` | numeric | `scale` | `printed_primary` | Gross industrial output volume index (1939=100) | 38 | `203`, `268`, `309` |
| `ind_group_a_means_prod_pct` | numeric | `scale` | `printed_agg_rate` | Group A (means of production) share of industrial output (%) | 19 | `36.7`, `37.0`, `38.2` |
| `ind_group_b_consumer_goods_pct` | numeric | `scale` | `printed_agg_rate` | Group B (consumer goods) share of industrial output (%) | 19 | `63.3`, `63.0`, `61.8` |
| `electricity_mln_kwh` | numeric | `scale` | `printed_primary` | Total electricity generation (million kWh) | 10 | `550`, `657`, `797` |
| `coal_total_ths_t` | numeric | `scale` | `printed_agg_rate` | Total coal extraction (thousand metric tonnes) (thousand tonnes) | 10 | `4266`, `5232`, `5928` |
| `crude_steel_ths_t` | numeric | `scale` | `printed_primary` | Crude steel output (thousand metric tonnes) (thousand tonnes) | 10 | `5.0`, `5.8`, `5.1` |
| `cement_ths_t` | numeric | `scale` | `printed_primary` | Cement output (thousand metric tonnes) (thousand tonnes) | 10 | `378`, `491`, `602` |
| `cotton_fabrics_mln_m` | numeric | `scale` | `printed_primary` | Cotton fabrics production (million meters) | 10 | `58.3`, `65.8`, `83.1` |
| `sugar_ths_t` | numeric | `scale` | `printed_primary` | Refined sugar output (thousand metric tonnes) (thousand tonnes) | 17 | `60.6`, `65.4`, `36.9` |
| `tobacco_products_ths_t` | numeric | `scale` | `printed_primary` | Tobacco products output (thousand metric tonnes) (thousand tonnes) | 10 | `7.3`, `9.2`, `10.0` |
| `tkzs_count` | numeric | `scale` | `printed_primary` | Number of cooperative farms (TKZS) | 41 | `2747`, `2744`, `2723` |
| `tkzs_collectivization_degree_pct` | numeric | `scale` | `printed_agg_rate` | Collectivization degree (% of eligible peasant land/households in TKZS) | 41 | `60.5`, `61.1`, `61.3` |
| `socialist_sector_arable_land_pct` | numeric | `scale` | `printed_agg_rate` | Socialist sector share of total arable land (%) | 21 | `52.5`, `53.8`, `55.0` |
| `personal_private_plots_arable_land_pct` | numeric | `scale` | `printed_agg_rate` | Personal auxiliary & private plots share of arable land (%) | 23 | `47.5`, `46.2`, `45.0` |
| `arable_land_ths_ha` | numeric | `scale` | `printed_primary` | Total arable agricultural land (thousand hectares) (thousand ha) | 16 | `4689.8`, `4694.1`, `4859.9` |
| `wheat_prod_ths_t` | numeric | `scale` | `printed_primary` | Wheat production (thousand metric tonnes) (thousand tonnes) | 10 | `1688.5`, `814.3`, `1757.1` |
| `wheat_yield_kg_ha` | numeric | `scale` | `printed_primary` | Wheat yield (kg per hectare) (kg/ha) | 10 | `1155`, `642`, `1209` |
| `maize_prod_ths_t` | numeric | `scale` | `printed_primary` | Maize production (thousand metric tonnes) (thousand tonnes) | 10 | `802.4`, `688.5`, `654.1` |
| `cattle_ths` | numeric | `scale` | `printed_primary` | Cattle livestock inventory (thousand head) | 11 | `1783`, `1664`, `1625` |
| `tractors_physical_n` | numeric | `scale` | `printed_primary` | Agricultural tractors in physical units | 18 | `5231`, `6630`, `8292` |
| `trade_turnover_mln_valuta_leva` | numeric | `scale` | `printed_agg_rate` | Total foreign trade turnover (million valuta leva) | 10 | `17834.989`, `18052.081`, `32456.019` |
| `exports_mln_valuta_leva` | numeric | `scale` | `printed_primary` | Total exports (million valuta leva) | 10 | `11356.702`, `12232.444`, `14941.736` |
| `imports_mln_valuta_leva` | numeric | `scale` | `printed_primary` | Total imports (million valuta leva) | 10 | `6478.287`, `5819.637`, `17514.283` |
| `trade_balance_mln_valuta_leva` | numeric | `scale` | `curator_derived` | Foreign trade balance: exports minus imports (million valuta leva) | 10 | `4878.415`, `6412.807`, `-2572.547` |
| `share_socialist_bloc_pct` | numeric | `scale` | `printed_agg_rate` | Socialist countries share of foreign trade (%) | 29 | `89.5`, `84.7`, `84.5` |
| `share_cmea_pct` | numeric | `scale` | `printed_agg_rate` | CMEA (COMECON) share of foreign trade (%) | 23 | `81.9`, `81.0`, `74.9` |
| `share_ussr_pct` | numeric | `scale` | `printed_agg_rate` | USSR share of foreign trade (%) | 20 | `0.6`, `90.1`, `74.6` |
| `share_developed_capitalist_pct` | numeric | `scale` | `printed_agg_rate` | Developed capitalist (OECD/West) share of foreign trade (%) | 33 | `12.2`, `13.2`, `19.1` |
| `share_developing_countries_pct` | numeric | `scale` | `printed_agg_rate` | Developing countries share of foreign trade (%) | 33 | `3.1`, `2.9`, `4.1` |
| `employed_total_ths` | numeric | `scale` | `printed_agg_rate` | Total employed population in the national economy (thousands) (thousand persons) | 40 | `4363.943`, `4459.484`, `4459.53` |
| `material_sphere_share_pct` | numeric | `scale` | `printed_agg_rate` | Material-production sphere share of total employment (%) | 9 | `95.7`, `95.0`, `93.6` |
| `workers_employees_total_ths` | numeric | `scale` | `printed_agg_rate` | State & cooperative workers and employees (thousands) (thousand persons) | 9 | `629`, `806`, `1016` |
| `female_emp_total_pct` | numeric | `scale` | `printed_agg_rate` | Female share of workers and employees (%) | 12 | `27.4`, `25.8`, `27.7` |
| `female_emp_industry_pct` | numeric | `scale` | `printed_agg_rate` | Female share of industrial workers and employees (%) | 17 | `27.8`, `30.3`, `32.8` |
| `emp_industry_persons` | numeric | `scale` | `printed_primary` | Average annual workers and employees in industry (persons) | 27 | `263172`, `359089`, `401659` |
| `emp_agriculture_persons` | numeric | `scale` | `printed_primary` | Average annual workers and employees in agriculture (persons) | 27 | `29985`, `37118`, `62853` |
| `avg_annual_wage_total_leva` | numeric | `scale` | `printed_agg_rate` | Average annual nominal wage of workers & employees (leva) (leva/year) | 18 | `485`, `547`, `646` |
| `wage_industry_leva` | numeric | `scale` | `printed_primary` | Average annual nominal wage in industry (leva) (leva/year) | 21 | `457`, `542`, `663` |
| `wage_agriculture_leva` | numeric | `scale` | `printed_primary` | Average annual nominal wage in agriculture (leva) (leva/year) | 21 | `383`, `424`, `472` |
| `real_wage_idx_1952` | numeric | `scale` | `printed_primary` | Official real wage index (1952=100) | 41 | `100`, `112`, `132` |
| `unemployed_registered_end_yr` | numeric | `scale` | `printed_primary` | Registered unemployed persons at year-end (1990-1991) | 47 | `65079`, `419123` |
| `unemployment_rate_pct` | numeric | `scale` | `printed_agg_rate` | Registered unemployment rate (1990-1991, %) | 47 | `1.56`, `10.52` |
| `total_pensions_ths` | numeric | `scale` | `printed_agg_rate` | Total pensions paid at year-end (thousands) (thousand pensions) | 5 | `763`, `779`, `795` |
| `total_pension_expenditure_mln_leva` | numeric | `scale` | `printed_agg_rate` | Total annual pension expenditure (million leva, post-1962 scale) | 5 | `45.3`, `54.2`, `63.2` |
| `avg_annual_pension_leva` | numeric | `scale` | `printed_agg_rate` | Average annual pension per pensioner (leva) (leva/year) | 10 | `59`, `85`, `98` |
| `real_income_pc_idx_1952` | numeric | `scale` | `printed_agg_rate` | Official real income per capita index (1952=100) | 13 | `100`, `122`, `124` |
| `cons_meat_kg` | numeric | `scale` | `printed_primary` | Annual per-capita consumption of meat and meat products (kg) (kg/capita) | 13 | `21.3`, `26.6`, `27.5` |
| `cons_milk_liters` | numeric | `scale` | `printed_primary` | Annual per-capita consumption of milk and dairy (liters) (liters/capita) | 13 | `80.2`, `81.0`, `84.9` |
| `cons_eggs_n` | numeric | `scale` | `printed_primary` | Annual per-capita consumption of eggs (count) (eggs/capita) | 11 | `68`, `67`, `69` |
| `cons_sugar_kg` | numeric | `scale` | `printed_primary` | Annual per-capita consumption of sugar (kg) (kg/capita) | 13 | `6.5`, `11.6`, `14.2` |
| `cons_bread_flour_kg` | numeric | `scale` | `printed_primary` | Annual per-capita consumption of bread and flour products (kg) (kg/capita) | 27 | `264.0`, `257.0`, `261.4` |
| `durables_tvs_per100hh` | numeric | `scale` | `printed_agg_rate` | Television sets per 100 households | 33 | `8`, `42`, `66` |
| `durables_washers_per100hh` | numeric | `scale` | `printed_agg_rate` | Washing machines per 100 households | 33 | `23`, `50`, `59` |
| `durables_fridges_per100hh` | numeric | `scale` | `printed_agg_rate` | Refrigerators per 100 households | 33 | `5`, `29`, `59` |
| `durables_cars_per100hh` | numeric | `scale` | `printed_agg_rate` | Passenger cars per 100 households | 33 | `2`, `6`, `15` |
| `savings_deposits_ths_n` | numeric | `scale` | `printed_primary` | State Savings Bank (DSK) savings deposit accounts (thousands) (thousand accounts) | 31 | `4353`, `4837`, `4427` |
| `savings_total_mln_leva` | numeric | `scale` | `printed_agg_rate` | Total household savings deposits in DSK (million leva) | 22 | `166.5`, `174.6`, `190.8` |
| `kindergarten_children_n` | numeric | `scale` | `printed_primary` | Children enrolled in kindergartens (children) | 2 | `11334`, `19435`, `28961` |
| `general_students_n` | numeric | `scale` | `printed_primary` | Students in general education schools (students) | 2 | `1052566`, `1090633`, `1075506` |
| `vocational_tech_students_n` | numeric | `scale` | `printed_primary` | Students in vocational-technical schools (PTU/SPTU) (students) | 5 | `28018`, `32561`, `35724` |
| `technicum_art_students_n` | numeric | `scale` | `printed_primary` | Students in technicums and art schools (students) | 5 | `21212`, `52768`, `61594` |
| `higher_edu_students_total` | numeric | `scale` | `printed_agg_rate` | Total university / higher-education students | 3 | `26412`, `42540`, `46579` |
| `higher_edu_graduates_total` | numeric | `scale` | `printed_agg_rate` | Annual higher-education graduates (excl. abroad) | 5 | `1989`, `3350`, `6145` |
| `total_students_all_levels` | numeric | `scale` | `printed_agg_rate` | Total enrolled students across all school levels | 3 | `1130113`, `1187120`, `1181239` |
| `hospital_beds_n` | numeric | `scale` | `printed_primary` | Hospital beds (harmonized bed-fund series) | 4 | `11232`, `18717`, `20926` |
| `total_beds_n` | numeric | `scale` | `printed_agg_rate` | Total hospital and sanatoria beds | 4 | `13366`, `21073`, `24931` |
| `beds_per_10k_pop` | numeric | `scale` | `printed_agg_rate` | Hospital & sanatoria beds per 10,000 population (per 10,000 pop.) | 21 | `19`, `29`, `35` |
| `physicians_n` | numeric | `scale` | `printed_primary` | Total practicing physicians | 5 | `3516`, `4670`, `4906` |
| `dentists_n` | numeric | `scale` | `printed_primary` | Total practicing dentists | 5 | `824`, `1150`, `1294` |
| `pop_per_physician` | numeric | `scale` | `printed_agg_rate` | Inhabitants per physician (persons/physician) | 7 | `1966`, `1520`, `1460` |
| `creches_places_n` | numeric | `scale` | `printed_primary` | Total creche (nursery) places | 11 | `3425`, `3708`, `5256` |
| `deaths_circulatory_cardiovascular` | numeric | `scale` | `printed_primary` | Deaths from circulatory / cardiovascular diseases (incl. cerebrovascular) (deaths) | 17 | `24687`, `25796`, `29190` |
| `deaths_neoplasms_cancer` | numeric | `scale` | `printed_primary` | Deaths from malignant and benign neoplasms (cancer) (deaths) | 17 | `9244`, `10113`, `10652` |
| `deaths_suicides` | numeric | `scale` | `printed_primary` | Deaths from suicide and self-inflicted injury (deaths) | 34 | `595`, `688`, `638` |
| `rate_circulatory_cardiovascular_per100k` | numeric | `scale` | `printed_agg_rate` | Cardiovascular mortality rate (per 100,000 population) (per 100,000 pop.) | 30 | `489.7`, `517.5`, `530.2` |
| `rate_neoplasms_cancer_per100k` | numeric | `scale` | `printed_agg_rate` | Cancer (neoplasms) mortality rate (per 100,000 population) (per 100,000 pop.) | 30 | `142.3`, `142.9`, `141.3` |
| `retail_trade_total_mln_leva` | numeric | `scale` | `printed_agg_rate` | Total retail trade turnover at current prices (post-1962 leva scale) (million leva) | 9 | `1155.1`, `1227.3`, `1348.7` |
| `retail_trade_volume_idx_1952` | numeric | `scale` | `printed_primary` | Real retail trade volume index (1952=100) | 24 | `100.0`, `114.0`, `141.4` |
| `rpi_state_total_idx_1960` | numeric | `scale` | `printed_agg_rate` | State & cooperative Retail Price Index (1960=100) (index (1960=100)) | 13 | `141.4`, `132.1`, `117.0` |
| `rpi_prev_yr_pct` | numeric | `scale` | `printed_agg_rate` | Annual Retail Price Index / CPI vs. previous year (prev. yr = 100) (% of prev. year) | 10 | `93.2`, `88.6`, `94.2` |
| `rpi_coop_market_total_idx_1960` | numeric | `scale` | `printed_agg_rate` | Cooperative farmers' market price index (1960=100) | 12 | `106.4`, `99.7`, `95.7` |
| `cinemas_n` | numeric | `scale` | `printed_primary` | Cinemas (count) (numeric value) | 4 | `165`, `448`, `650` |
| `cinema_attendance_ths` | numeric | `scale` | `printed_primary` | Annual cinema attendance (thousands) (thousand visits) | 4 | `14925`, `32047`, `33958` |
| `chitalishta_n` | numeric | `scale` | `printed_primary` | Community cultural centers (chitalishta) (institutions) | 4 | `2425`, `3978`, `3984` |
| `books_titles_n` | numeric | `scale` | `printed_primary` | Book and brochure titles published | 4 | `737`, `2322`, `1925` |
| `books_copies_ths` | numeric | `scale` | `printed_primary` | Total book print run (thousand copies) | 4 | `4140`, `19893`, `15672` |
| `newspapers_annual_circ_ths` | numeric | `scale` | `printed_primary` | Annual newspaper circulation (thousand copies) | 5 | `122003`, `345905`, `310931` |
| `radio_subscribers_ths` | numeric | `scale` | `printed_primary` | Registered radio subscribers (receivers + wired points, thousands) (thousand subscribers) | 5 | `210.366`, `228.489`, `227.455` |
| `tv_subscribers_ths` | numeric | `scale` | `printed_primary` | Registered television subscribers (thousands) (thousand subscribers) | 7 | `0.000`, `2.573`, `31.061` |
| `crimes_convicted_total` | numeric | `scale` | `printed_agg_rate` | Total crimes ending in conviction | 1 | `19211`, `36712`, `26761` |
| `persons_convicted_total` | numeric | `scale` | `printed_agg_rate` | Total persons convicted | 1 | `19335`, `43685`, `26623` |
| `convicted_per_100k_total_pop` | numeric | `scale` | `printed_agg_rate` | Convicted persons per 100,000 total population (per 100,000 pop.) | 1 | `281`, `629`, `380` |
| `persons_convicted_juveniles_14_17` | numeric | `scale` | `printed_primary` | Convicted juveniles aged 14-17 (persons) | 16 | `2165`, `2227`, `1708` |
| `crimes_against_republic` | numeric | `scale` | `printed_primary` | Persons convicted of crimes against the Republic (political offenses) (persons) | 23 | `281`, `224`, `266` |
| `prison_sentences` | numeric | `scale` | `printed_primary` | Imprisonment sentences imposed | 17 | `19523`, `19895`, `19796` |
| `death_sentences` | numeric | `scale` | `printed_primary` | Death sentences imposed (moratorium from 1990) | 17 | `15`, `7`, `8` |

### 2. `01_national_time_series/tables/agriculture_01_collectivization_yields_1944_1991.csv` (39 rows × 24 columns)
- **Title:** PRB Agriculture: Collectivization (TKZS), Land Use, Yields & Mechanization (1944-1991)
- **SPSS file:** `01_national_time_series/spss/agriculture_01_collectivization_yields_1944_1991.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1948`, `1949`, `1950` |
| `tkzs_count` | numeric | `scale` | `printed_primary` | Number of cooperative farms (TKZS) | 31 | `2747`, `2744`, `2723` |
| `tkzs_households_ths` | numeric | `scale` | `printed_primary` | Tkzs households (thousands) | 31 | `553`, `569`, `591` |
| `tkzs_collectivization_degree_pct` | numeric | `scale` | `printed_agg_rate` | Collectivization degree (% of eligible peasant land/households in TKZS) | 31 | `60.5`, `61.1`, `61.3` |
| `tkzs_share_arable_land_pct` | numeric | `scale` | `printed_agg_rate` | Tkzs share arable land (%) | 22 | `3.8`, `10.3`, `11.8` |
| `socialist_sector_arable_land_pct` | numeric | `scale` | `printed_agg_rate` | Socialist sector share of total arable land (%) | 11 | `52.5`, `53.8`, `55.0` |
| `personal_private_plots_arable_land_pct` | numeric | `scale` | `printed_agg_rate` | Personal auxiliary & private plots share of arable land (%) | 13 | `47.5`, `46.2`, `45.0` |
| `arable_land_ths_ha` | numeric | `scale` | `printed_primary` | Total arable agricultural land (thousand hectares) (thousand ha) | 6 | `4689.8`, `4694.1`, `4859.9` |
| `wheat_prod_ths_t` | numeric | `scale` | `printed_primary` | Wheat production (thousand metric tonnes) (thousand tonnes) | 0 | `1688.5`, `814.3`, `1757.1` |
| `wheat_yield_kg_ha` | integer | `scale` | `printed_primary` | Wheat yield (kg per hectare) (kg/ha) | 0 | `1155`, `642`, `1209` |
| `maize_prod_ths_t` | numeric | `scale` | `printed_primary` | Maize production (thousand metric tonnes) (thousand tonnes) | 0 | `802.4`, `688.5`, `654.1` |
| `maize_yield_kg_ha` | integer | `scale` | `printed_primary` | Maize yield (kg) (hectares) | 0 | `1118`, `898`, `865` |
| `sunflower_prod_ths_t` | numeric | `scale` | `printed_primary` | Sunflower prod (thousands) (metric tonnes) | 0 | `166.5`, `131.9`, `161.9` |
| `tobacco_oriental_prod_ths_t` | numeric | `scale` | `printed_primary` | Tobacco oriental prod (thousands) (metric tonnes) | 0 | `27.8`, `45.4`, `40.3` |
| `tomatoes_prod_ths_t` | numeric | `scale` | `printed_primary` | Tomatoes prod (thousands) (metric tonnes) | 0 | `95.1`, `95.7`, `95.5` |
| `cattle_ths` | numeric | `scale` | `printed_primary` | Cattle livestock inventory (thousand head) | 1 | `1783`, `1664`, `1625` |
| `pigs_ths` | numeric | `scale` | `printed_primary` | Pigs (thousands) (numeric value) | 1 | `1078`, `818`, `1058` |
| `sheep_ths` | numeric | `scale` | `printed_primary` | Sheep (thousands) (numeric value) | 1 | `9266`, `7820`, `7569` |
| `tractors_physical_n` | numeric | `scale` | `printed_primary` | Agricultural tractors in physical units | 8 | `5231`, `6630`, `8292` |
| `tractors_15hp_units_n` | numeric | `scale` | `printed_primary` | Tractors 15hp units (count) | 7 | `7494`, `8657`, `11318` |
| `chem_fertilizers_active_ths_t` | numeric | `scale` | `printed_primary` | Chem fertilizers active (thousands) (metric tonnes) | 12 | `4.564`, `19.943`, `35.427` |
| `source_nsi_id` | string | `nominal` | `structural_key` | NSI Digital Library catalog volume identifier (NSI01000xxxx) | 0 | `NSI010001934;NSI010002657`, `NSI010001934`, `NSI010004298;NSI010002657;NSI01000` |
| `source_pages` | string | `nominal` | `structural_key` | Exact printed page(s) in the cited NSI publication | 0 | `SG_1960:164,167-168,181,185-187,18`, `SG_1960:164,168,181,185-187`, `SG_1960:164,168,181,185-187,189;SG` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 0 | `TKZS arable share 3.8% computed fr`, `Severe 1949 drought (wheat yield 6`, `TKZS arable share 11.8% from 5738/` |

### 3. `01_national_time_series/tables/culture_01_press_books_cinemas_chitalishta_tv_1944_1991.csv` (45 rows × 24 columns)
- **Title:** PRB Culture & Media: Press, Books, Cinemas, Chitalishta, Radio & TV (1944-1991)
- **SPSS file:** `01_national_time_series/spss/culture_01_press_books_cinemas_chitalishta_tv_1944_1991.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1944`, `1948`, `1949` |
| `theaters_n` | integer | `scale` | `printed_primary` | Theaters (count) (numeric value) | 0 | `17`, `21`, `23` |
| `theater_attendance_ths` | integer | `scale` | `printed_primary` | Theater attendance (thousands) | 0 | `1167`, `1851`, `1758` |
| `cinemas_n` | integer | `scale` | `printed_primary` | Cinemas (count) (numeric value) | 0 | `165`, `448`, `650` |
| `cinema_attendance_ths` | integer | `scale` | `printed_primary` | Annual cinema attendance (thousands) (thousand visits) | 0 | `14925`, `32047`, `33958` |
| `chitalishta_n` | integer | `scale` | `printed_primary` | Community cultural centers (chitalishta) (institutions) | 0 | `2425`, `3978`, `3984` |
| `chitalishta_members_ths` | integer | `scale` | `printed_primary` | Chitalishta members (thousands) | 0 | `202`, `460`, `500` |
| `libraries_n` | numeric | `scale` | `printed_primary` | Libraries (count) (numeric value) | 4 | `4024`, `4434`, `4841` |
| `library_volumes_ths` | numeric | `scale` | `printed_primary` | Library volumes (thousands) | 4 | `6566`, `8138`, `9024` |
| `library_holdings_total_ths` | numeric | `scale` | `printed_agg_rate` | Library holdings total (thousands) | 30 | `82675`, `86408`, `89606` |
| `books_titles_n` | integer | `scale` | `printed_primary` | Book and brochure titles published | 0 | `737`, `2322`, `1925` |
| `books_copies_ths` | integer | `scale` | `printed_primary` | Total book print run (thousand copies) | 0 | `4140`, `19893`, `15672` |
| `newspapers_titles_n` | integer | `scale` | `printed_primary` | Newspapers titles (count) | 0 | `302`, `92`, `86` |
| `newspapers_annual_circ_ths` | numeric | `scale` | `printed_primary` | Annual newspaper circulation (thousand copies) | 1 | `122003`, `345905`, `310931` |
| `magazines_titles_n` | integer | `scale` | `printed_primary` | Magazines titles (count) | 0 | `121`, `246`, `211` |
| `magazines_annual_circ_ths` | integer | `scale` | `printed_primary` | Magazines annual circ (thousands) | 0 | `4102`, `10421`, `11337` |
| `radio_subscribers_ths` | numeric | `scale` | `printed_primary` | Registered radio subscribers (receivers + wired points, thousands) (thousand subscribers) | 1 | `210.366`, `228.489`, `227.455` |
| `radio_broadcast_hours` | numeric | `scale` | `printed_primary` | Radio broadcast hours (numeric value) | 28 | `37051`, `39040`, `39872` |
| `tv_subscribers_ths` | numeric | `scale` | `printed_primary` | Registered television subscribers (thousands) (thousand subscribers) | 3 | `0.000`, `2.573`, `31.061` |
| `tv_broadcast_hours` | numeric | `scale` | `printed_primary` | Tv broadcast hours (numeric value) | 28 | `3887`, `4397`, `4924` |
| `museums_n` | integer | `scale` | `printed_primary` | Museums (count) (numeric value) | 0 | `73`, `68`, `70` |
| `museum_exhibits_ths` | numeric | `scale` | `printed_primary` | Museum exhibits (thousands) | 14 | `1800`, `2006`, `2109` |
| `source_ref` | string | `nominal` | `structural_key` | Primary archival source citation (NSI ID, printed page & PDF page) | 0 | `NSI010002202_p346_pdf398; NSI01000`, `NSI010003087_p364_pdf406; NSI01000`, `NSI010001774_p118_pdf130; NSI01000` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 30 | `1945-1947 not published in SG Cult`, `Through 1954 museums_n includes ar`, `Libraries series begins 1951 (libr` |

### 4. `01_national_time_series/tables/demography_01_population_vital_1943_1991.csv` (49 rows × 24 columns)
- **Title:** PRB National Population & Vital Statistics (1943-1991)
- **SPSS file:** `01_national_time_series/spss/demography_01_population_vital_1943_1991.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1943`, `1944`, `1945` |
| `pop_end_total` | integer | `scale` | `printed_agg_rate` | End-of-year total population (31 Dec) (persons) | 0 | `6856000`, `6913300`, `6971100` |
| `pop_end_male` | integer | `scale` | `printed_primary` | Population end male (count/value) | 0 | `3434600`, `3461800`, `3489200` |
| `pop_end_female` | integer | `scale` | `printed_primary` | Population end female (count/value) | 0 | `3421400`, `3451500`, `3481900` |
| `pop_end_urban` | integer | `scale` | `printed_primary` | End-of-year urban population (persons) | 0 | `1634100`, `1665500`, `1702500` |
| `pop_end_rural` | integer | `scale` | `printed_primary` | End-of-year rural population (persons) | 0 | `5221900`, `5247800`, `5268600` |
| `urban_share_pct` | numeric | `scale` | `printed_agg_rate` | Urban share of total population (%) | 0 | `23.8`, `24.1`, `24.4` |
| `marriages` | integer | `scale` | `printed_primary` | Total registered marriages | 0 | `68687`, `63050`, `82826` |
| `live_births` | integer | `scale` | `printed_primary` | Total live births | 0 | `148840`, `151013`, `166960` |
| `deaths` | integer | `scale` | `printed_primary` | Deaths (numeric value) | 0 | `88386`, `94082`, `103591` |
| `natural_increase` | integer | `scale` | `printed_agg_rate` | Natural population increase (live births minus deaths) (persons) | 0 | `60454`, `56931`, `63369` |
| `divorces` | numeric | `scale` | `printed_primary` | Total registered divorces | 18 | `1726`, `1545`, `2817` |
| `marriage_rate_per1000` | numeric | `scale` | `printed_agg_rate` | Marriage rate per1000 (numeric value) | 0 | `10.1`, `9.2`, `11.9` |
| `birth_rate_per1000` | numeric | `scale` | `printed_agg_rate` | Crude birth rate (per 1,000 mid-year population) (per 1,000 pop.) | 0 | `21.8`, `21.9`, `24.0` |
| `death_rate_per1000` | numeric | `scale` | `printed_agg_rate` | Crude death rate (per 1,000 mid-year population) (per 1,000 pop.) | 0 | `12.9`, `13.6`, `14.9` |
| `nat_increase_rate_per1000` | numeric | `scale` | `printed_agg_rate` | Crude natural increase rate (per 1,000 population) (per 1,000 pop.) | 0 | `8.9`, `8.3`, `9.1` |
| `infant_deaths_under1` | integer | `scale` | `printed_primary` | Infant deaths under1 (numeric value) | 0 | `19354`, `18206`, `24129` |
| `imr_per1000_live_births` | numeric | `scale` | `printed_agg_rate` | Infant mortality rate under age 1 (per 1,000 live births) | 0 | `130.0`, `120.6`, `144.5` |
| `divorce_rate_per1000` | numeric | `scale` | `printed_agg_rate` | Crude divorce rate (per 1,000 population) (per 1,000 pop.) | 20 | `0.93`, `0.90`, `1.08` |
| `life_exp_male_period` | numeric | `scale` | `printed_primary` | Life exp male period (numeric value) | 40 | `64.17`, `67.82`, `68.81` |
| `life_exp_female_period` | numeric | `scale` | `printed_primary` | Life exp female period (numeric value) | 40 | `67.65`, `71.35`, `72.67` |
| `source_nsi_id` | string | `nominal` | `structural_key` | NSI Digital Library catalog volume identifier (NSI01000xxxx) | 0 | `NSI010004298; NSI010001934; NSI010`, `NSI010004298; NSI010001934`, `NSI010004298` |
| `source_pages` | string | `nominal` | `structural_key` | Exact printed page(s) in the cited NSI publication | 0 | `NSI010004298:pp.33,35-36; NSI01000`, `NSI010004298:pp.33,35-36; NSI01000`, `NSI010004298:pp.33,35-36; NSI01000` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 13 | `Divorces cover Eastern Orthodox po`, `Divorces cover Eastern Orthodox po`, `Census 31.12.1946 exact total=7029` |

### 5. `01_national_time_series/tables/demography_02_life_expectancy_fertility_1946_1991.csv` (65 rows × 34 columns)
- **Title:** PRB Life Tables, Total Fertility Rate (TFR), NRR & ASFR Schedules (1946-1991)
- **SPSS file:** `01_national_time_series/spss/demography_02_life_expectancy_fertility_1946_1991.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `record_type` | string | `nominal` | `structural_key` | Record panel type (life_table / annual_fertility / asfr) | 0 | `period_life_table`, `annual_fertility`, `period_asfr_residence` |
| `period_label` | string | `nominal` | `structural_key` | Life-table or statistical reference period | 0 | `1956-1957`, `1960-1962`, `1965-1967` |
| `period_midyear` | numeric | `scale` | `structural_key` | Midpoint calendar year of reference period (YYYY) | 0 | `1956.5`, `1961`, `1966` |
| `residence` | string | `nominal` | `structural_key` | Settlement residence category (total / urban / rural) | 0 | `total`, `urban`, `rural` |
| `e0_total` | numeric | `scale` | `printed_agg_rate` | Life expectancy at birth, both sexes (years) | 55 | `65.89`, `69.59`, `70.66` |
| `e0_male` | numeric | `scale` | `printed_primary` | Life expectancy at birth, males (years) | 55 | `64.17`, `67.82`, `68.81` |
| `e0_female` | numeric | `scale` | `printed_primary` | Life expectancy at birth, females (years) | 55 | `67.65`, `71.35`, `72.67` |
| `e1_male` | numeric | `scale` | `printed_primary` | Life expectancy at age 1, males (years) | 57 | `68.65`, `69.91`, `70.28` |
| `e1_female` | numeric | `scale` | `printed_primary` | Life expectancy at age 1, females (years) | 57 | `71.38`, `73.04`, `73.81` |
| `e20_male` | numeric | `scale` | `printed_primary` | Life expectancy at age 20, males (years) | 57 | `51.85`, `52.32`, `52.40` |
| `e20_female` | numeric | `scale` | `printed_primary` | Life expectancy at age 20, females (years) | 57 | `54.47`, `55.16`, `55.64` |
| `e60_male` | numeric | `scale` | `printed_primary` | Life expectancy at age 60, males (years) | 57 | `16.74`, `16.91`, `16.83` |
| `e60_female` | numeric | `scale` | `printed_primary` | Life expectancy at age 60, females (years) | 57 | `18.23`, `18.54`, `18.64` |
| `q0_male` | numeric | `scale` | `printed_primary` | Infant mortality probability q(0), males (per 1,000) | 57 | `0.078976`, `0.04371`, `0.03473` |
| `q0_female` | numeric | `scale` | `printed_primary` | Infant mortality probability q(0), females (per 1,000) | 57 | `0.065596`, `0.03643`, `0.02865` |
| `tfr` | numeric | `scale` | `printed_primary` | Total Fertility Rate (average children per woman) (children/woman) | 28 | `2.97`, `2.35`, `2.26` |
| `nrr` | numeric | `scale` | `printed_primary` | Net Reproduction Rate (5-decimal NSI series) (daughters/woman) | 28 | `1.11312`, `1.02399`, `0.99171` |
| `gfr_15_49_per1000` | numeric | `scale` | `printed_agg_rate` | Gfr 15 49 per1000 (numeric value) | 50 | `69.7`, `62.8`, `59.9` |
| `asfr_15_19` | numeric | `scale` | `printed_primary` | Asfr 15 19 (numeric value) | 56 | `50.1`, `47.3`, `51.0` |
| `asfr_20_24` | numeric | `scale` | `printed_primary` | Asfr 20 24 (numeric value) | 56 | `188.4`, `164.9`, `196.6` |
| `asfr_25_29` | numeric | `scale` | `printed_primary` | Asfr 25 29 (numeric value) | 56 | `175.1`, `160.7`, `180.6` |
| `asfr_30_34` | numeric | `scale` | `printed_primary` | Asfr 30 34 (numeric value) | 56 | `99.0`, `95.0`, `100.5` |
| `asfr_35_39` | numeric | `scale` | `printed_primary` | Asfr 35 39 (numeric value) | 56 | `52.4`, `49.1`, `53.4` |
| `asfr_40_44` | numeric | `scale` | `printed_primary` | Asfr 40 44 (numeric value) | 56 | `16.2`, `13.0`, `17.3` |
| `asfr_45_plus` | numeric | `scale` | `printed_primary` | Asfr 45 plus (numeric value) | 56 | `4.0`, `2.4`, `4.6` |
| `mean_age_mother_all` | numeric | `scale` | `printed_agg_rate` | Mean age mother all (numeric value) | 60 | `25.3`, `24.4`, `24.0` |
| `mean_age_mother_first` | numeric | `scale` | `printed_agg_rate` | Mean age mother first (numeric value) | 60 | `22.2`, `21.9`, `22.0` |
| `extramarital_births_pct` | numeric | `scale` | `printed_agg_rate` | Extramarital births (%) | 60 | `8.0`, `9.4`, `10.9` |
| `abortions_per_100_births` | numeric | `scale` | `printed_agg_rate` | Abortions per 100 births (numeric value) | 60 | `52.3`, `101.7`, `120.8` |
| `abortion_rate_per1000` | numeric | `scale` | `printed_agg_rate` | Abortion rate per1000 (numeric value) | 60 | `36.9`, `64.5`, `72.9` |
| `sex_ratio_births_m_per_1000f` | numeric | `scale` | `printed_agg_rate` | Sex ratio births m per 1000f (numeric value) | 19 | `1066`, `1065`, `1071` |
| `sex_ratio_deaths_m_per_1000f` | numeric | `scale` | `printed_agg_rate` | Sex ratio deaths m per 1000f (numeric value) | 19 | `1144`, `1137`, `1124` |
| `source_ref` | string | `nominal` | `structural_key` | Primary archival source citation (NSI ID, printed page & PDF page) | 0 | `NSI010002039_p66-67_pdf082-083; NS`, `NSI010002202_p56-57_pdf072-073; NS`, `NSI010002657_p58-59_pdf072-073; NS` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 0 | `First postwar official PRB life ta`, `Full age schedule from SG 1965 Tab`, `Full age schedule from SG 1970 Tab` |

### 6. `01_national_time_series/tables/economy_01_prices_retail_trade_1952_1991.csv` (40 rows × 18 columns)
- **Title:** PRB Prices & Retail Trade: Turnover, State RPI, Farmers' Market Prices & 1991 CPI Shock (1952-1991)
- **SPSS file:** `01_national_time_series/spss/economy_01_prices_retail_trade_1952_1991.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1952`, `1953`, `1954` |
| `flag_currency_regime` | integer | `nominal` | `structural_key` | 1=Pre-May 1952 lev (1943-1951), 2=1952-1961 reform lev, 3=Post-Jan 1962 10:1 redenominated lev (1962-1991); NSI retrospective series are generally scaled to post-1962 leva (code (1/2/3)) | 0 | `2`, `3` |
| `retail_trade_total_mln_leva` | numeric | `scale` | `printed_agg_rate` | Total retail trade turnover at current prices (post-1962 leva scale) (million leva) | 0 | `1155.1`, `1227.3`, `1348.7` |
| `retail_trade_food_mln_leva` | numeric | `scale` | `printed_primary` | Retail trade food (millions) (leva) | 0 | `530.3`, `573.0`, `591.3` |
| `retail_trade_nonfood_mln_leva` | numeric | `scale` | `printed_primary` | Retail trade nonfood (millions) (leva) | 0 | `624.8`, `654.3`, `757.4` |
| `retail_trade_volume_idx_1952` | numeric | `scale` | `printed_primary` | Real retail trade volume index (1952=100) | 15 | `100.0`, `114.0`, `141.4` |
| `retail_trade_volume_idx_1980` | numeric | `scale` | `printed_primary` | Retail trade volume index 1980 | 17 | `9.1`, `16.7`, `26.8` |
| `retail_trade_volume_idx_1985` | numeric | `scale` | `printed_primary` | Retail trade volume index 1985 | 28 | `83.4`, `87.2`, `91.2` |
| `rpi_state_total_idx_1952` | numeric | `scale` | `printed_agg_rate` | Rpi state total index 1952 | 19 | `100.0`, `93.2`, `82.6` |
| `rpi_state_food_idx_1952` | numeric | `scale` | `printed_primary` | Rpi state food index 1952 | 19 | `100.0`, `96.1`, `84.1` |
| `rpi_state_nonfood_idx_1952` | numeric | `scale` | `printed_primary` | Rpi state nonfood index 1952 | 19 | `100.0`, `89.9`, `80.5` |
| `rpi_state_total_idx_1960` | numeric | `scale` | `printed_agg_rate` | State & cooperative Retail Price Index (1960=100) (index (1960=100)) | 4 | `141.4`, `132.1`, `117.0` |
| `rpi_state_total_idx_1980` | numeric | `scale` | `printed_agg_rate` | Rpi state total index 1980 | 22 | `75.1`, `74.1`, `78.7` |
| `rpi_prev_yr_pct` | numeric | `scale` | `printed_agg_rate` | Annual Retail Price Index / CPI vs. previous year (prev. yr = 100) (% of prev. year) | 1 | `93.2`, `88.6`, `94.2` |
| `rpi_coop_market_total_idx_1960` | numeric | `scale` | `printed_agg_rate` | Cooperative farmers' market price index (1960=100) | 3 | `106.4`, `99.7`, `95.7` |
| `rpi_coop_market_prev_yr_pct` | numeric | `scale` | `printed_agg_rate` | Rpi coop market prev yr (%) | 2 | `93.7`, `96.1`, `98.2` |
| `source_ref` | string | `nominal` | `structural_key` | Primary archival source citation (NSI ID, printed page & PDF page) | 0 | `NSI010002084_p272_pdf302; NSI01000`, `NSI010001991_p270_pdf298; NSI01000`, `NSI010002084_p272_pdf302; NSI01000` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 25 | `Turnover harmonized by NSI to post`, `Turnover converted 10:1 from SG_19`, `Turnover converted 10:1 from SG_19` |

### 7. `01_national_time_series/tables/education_01_schools_universities_1944_1991.csv` (47 rows × 26 columns)
- **Title:** PRB Education: Kindergartens, Schools, Vocational & Higher Education (1944-1991)
- **SPSS file:** `01_national_time_series/spss/education_01_schools_universities_1944_1991.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1944`, `1945`, `1946` |
| `school_year` | string | `nominal` | `structural_key` | Academic school year (YYYY/YY) | 0 | `1944/45`, `1945/46`, `1946/47` |
| `kindergartens_n` | integer | `scale` | `printed_primary` | Kindergartens (count) (numeric value) | 0 | `243`, `426`, `663` |
| `kindergarten_teachers_n` | integer | `scale` | `printed_primary` | Kindergarten teachers (count) | 0 | `292`, `477`, `741` |
| `kindergarten_children_n` | integer | `scale` | `printed_primary` | Children enrolled in kindergartens (children) | 0 | `11334`, `19435`, `28961` |
| `general_schools_n` | integer | `scale` | `printed_primary` | General schools (count) | 0 | `7932`, `8464`, `8921` |
| `general_teachers_n` | integer | `scale` | `printed_primary` | General teachers (count) | 0 | `29697`, `30995`, `34523` |
| `general_students_n` | integer | `scale` | `printed_primary` | Students in general education schools (students) | 0 | `1052566`, `1090633`, `1075506` |
| `special_schools_n` | numeric | `scale` | `printed_primary` | Special schools (count) | 1 | `4`, `5`, `9` |
| `special_students_n` | numeric | `scale` | `printed_primary` | Special students (count) | 1 | `208`, `327`, `362` |
| `vocational_tech_schools_n` | numeric | `scale` | `printed_primary` | Vocational tech schools (count) | 3 | `323`, `131`, `187` |
| `vocational_tech_students_n` | numeric | `scale` | `printed_primary` | Students in vocational-technical schools (PTU/SPTU) (students) | 3 | `28018`, `32561`, `35724` |
| `technicum_art_schools_n` | numeric | `scale` | `printed_primary` | Technicum art schools (count) | 3 | `62`, `205`, `175` |
| `technicum_art_students_n` | numeric | `scale` | `printed_primary` | Students in technicums and art schools (students) | 3 | `21212`, `52768`, `61594` |
| `semi_higher_institutions_n` | integer | `scale` | `printed_primary` | Semi higher institutions (count) | 0 | `9`, `11`, `20` |
| `semi_higher_students_n` | integer | `scale` | `printed_primary` | Semi higher students (count) | 0 | `1697`, `1839`, `3332` |
| `higher_edu_institutions_n` | numeric | `scale` | `printed_primary` | Higher edu institutions (count) | 1 | `7`, `9`, `10` |
| `higher_edu_teachers_n` | numeric | `scale` | `printed_primary` | Higher edu teachers (count) | 1 | `803`, `699`, `1012` |
| `higher_edu_students_total` | numeric | `scale` | `printed_agg_rate` | Total university / higher-education students | 1 | `26412`, `42540`, `46579` |
| `higher_edu_students_female` | numeric | `scale` | `printed_primary` | Higher edu students female (numeric value) | 22 | `21834`, `25107`, `28356` |
| `higher_edu_graduates_total` | numeric | `scale` | `printed_agg_rate` | Annual higher-education graduates (excl. abroad) | 3 | `1989`, `3350`, `6145` |
| `total_schools_all_levels` | numeric | `scale` | `printed_agg_rate` | Total schools all levels (numeric value) | 1 | `8337`, `8869`, `9359` |
| `total_teachers_all_levels` | numeric | `scale` | `printed_agg_rate` | Total teachers all levels (numeric value) | 1 | `32565`, `33824`, `37931` |
| `total_students_all_levels` | numeric | `scale` | `printed_agg_rate` | Total enrolled students across all school levels | 1 | `1130113`, `1187120`, `1181239` |
| `source_ref` | string | `nominal` | `structural_key` | Primary archival source citation (NSI ID, printed page & PDF page) | 0 | `NSI010003087_p343_pdf385; NSI01000`, `NSI010001567_p294_pdf306`, `NSI010001934_p290_pdf324; NSI01000` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 0 | `Kindergartens exclude minor charit`, `Pre-1948 classification: teachers `, `Pre-1948 classification: teachers ` |

### 8. `01_national_time_series/tables/health_01_hospitals_doctors_morbidity_1944_1991.csv` (47 rows × 25 columns)
- **Title:** PRB Healthcare: Hospitals, Beds, Physicians, Creches & Infectious Morbidity (1944-1991)
- **SPSS file:** `01_national_time_series/spss/health_01_hospitals_doctors_morbidity_1944_1991.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1944`, `1946`, `1947` |
| `hospital_establishments_n` | numeric | `scale` | `printed_primary` | Hospital establishments (count) | 14 | `175`, `475`, `908` |
| `hospital_beds_n` | numeric | `scale` | `printed_primary` | Hospital beds (harmonized bed-fund series) | 2 | `11232`, `18717`, `20926` |
| `sanatoria_beds_n` | numeric | `scale` | `printed_primary` | Sanatoria beds (count) | 2 | `2134`, `2356`, `4005` |
| `total_beds_n` | numeric | `scale` | `printed_agg_rate` | Total hospital and sanatoria beds | 2 | `13366`, `21073`, `24931` |
| `beds_per_10k_pop` | numeric | `scale` | `printed_agg_rate` | Hospital & sanatoria beds per 10,000 population (per 10,000 pop.) | 19 | `19`, `29`, `35` |
| `hospital_beds_per_10k_pop` | numeric | `scale` | `printed_agg_rate` | Hospital beds per 10k population | 4 | `16`, `26`, `29` |
| `sanatoria_beds_per_10k_pop` | numeric | `scale` | `printed_agg_rate` | Sanatoria beds per 10k population | 4 | `3`, `6`, `8` |
| `physicians_n` | numeric | `scale` | `printed_primary` | Total practicing physicians | 3 | `3516`, `4670`, `4906` |
| `dentists_n` | numeric | `scale` | `printed_primary` | Total practicing dentists | 3 | `824`, `1150`, `1294` |
| `pharmacists_n` | numeric | `scale` | `printed_primary` | Pharmacists (count) (numeric value) | 19 | `1113`, `1395`, `1725` |
| `nurses_n` | numeric | `scale` | `printed_primary` | Nurses (count) (numeric value) | 3 | `372`, `940`, `1558` |
| `midwives_n` | numeric | `scale` | `printed_primary` | Midwives (count) (numeric value) | 4 | `1070`, `1530`, `1797` |
| `feldshers_n` | numeric | `scale` | `printed_primary` | Feldshers (count) (numeric value) | 3 | `826`, `850`, `475` |
| `pop_per_physician` | numeric | `scale` | `printed_agg_rate` | Inhabitants per physician (persons/physician) | 5 | `1966`, `1520`, `1460` |
| `creches_places_n` | numeric | `scale` | `printed_primary` | Total creche (nursery) places | 9 | `3425`, `3708`, `5256` |
| `creches_places_permanent_n` | numeric | `scale` | `printed_primary` | Creches places permanent (count) | 8 | `0`, `1625`, `1774` |
| `diphtheria_cases` | numeric | `scale` | `printed_primary` | Diphtheria cases (numeric value) | 10 | `3929`, `3897`, `3111` |
| `scarlet_fever_cases` | numeric | `scale` | `printed_primary` | Scarlet fever cases (numeric value) | 10 | `1778`, `16906`, `23346` |
| `measles_cases` | numeric | `scale` | `printed_primary` | Measles cases (numeric value) | 10 | `1604`, `4880`, `12225` |
| `whooping_cough_cases` | numeric | `scale` | `printed_primary` | Whooping cough cases (numeric value) | 10 | `1053`, `2369`, `6643` |
| `dysentery_cases` | numeric | `scale` | `printed_primary` | Dysentery cases (numeric value) | 10 | `135`, `454`, `3043` |
| `viral_hepatitis_cases` | numeric | `scale` | `printed_primary` | Viral hepatitis cases (numeric value) | 10 | `0`, `2138`, `12221` |
| `source_ref` | string | `nominal` | `structural_key` | Primary archival source citation (NSI ID, printed page & PDF page) | 0 | `NSI010002202_p354_pdf410; NSI01000`, `NSI010002084_p364_pdf402`, `NSI010002084_p363_pdf401; NSI01000` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 11 | `Includes private hospitals (87 est`, `Registered infectious diseases fro`, `Medical personnel includes private` |

### 9. `01_national_time_series/tables/health_02_causes_of_death_1960_1991.csv` (32 rows × 21 columns)
- **Title:** PRB Causes of Death: Cardiovascular, Cancer, Respiratory, External & Suicides (1960-1991)
- **SPSS file:** `01_national_time_series/spss/health_02_causes_of_death_1960_1991.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1960`, `1961`, `1962` |
| `icd_revision` | string | `nominal` | `structural_key` | Active WHO International Classification of Diseases revision (ICD-5 / ICD-7 / ICD-8 / ICD-9) | 0 | `ICD-5_1938_short_Soviet1951`, `ICD-7_B_list`, `ICD-8_B_list` |
| `deaths_total` | integer | `scale` | `printed_agg_rate` | Deaths total (numeric value) | 0 | `63665`, `62562`, `69640` |
| `deaths_infectious_parasitic` | integer | `scale` | `printed_primary` | Deaths infectious parasitic (numeric value) | 0 | `2129`, `2100`, `2023` |
| `deaths_tb` | numeric | `scale` | `printed_primary` | Deaths tb (numeric value) | 17 | `1252`, `1345`, `1403` |
| `deaths_neoplasms_cancer` | integer | `scale` | `printed_primary` | Deaths from malignant and benign neoplasms (cancer) (deaths) | 0 | `9244`, `10113`, `10652` |
| `deaths_circulatory_cardiovascular` | integer | `scale` | `printed_primary` | Deaths from circulatory / cardiovascular diseases (incl. cerebrovascular) (deaths) | 0 | `24687`, `25796`, `29190` |
| `deaths_respiratory` | integer | `scale` | `printed_primary` | Deaths respiratory (numeric value) | 0 | `9203`, `5535`, `9691` |
| `deaths_digestive` | integer | `scale` | `printed_primary` | Deaths digestive (numeric value) | 0 | `2005`, `1457`, `1539` |
| `deaths_external_accidents_poisonings` | integer | `scale` | `printed_primary` | Deaths external accidents poisonings (numeric value) | 0 | `3603`, `3601`, `3897` |
| `deaths_suicides` | numeric | `scale` | `printed_primary` | Deaths from suicide and self-inflicted injury (deaths) | 17 | `595`, `688`, `638` |
| `deaths_other` | integer | `scale` | `printed_primary` | Deaths other (numeric value) | 0 | `12794`, `13960`, `12648` |
| `rate_total_per100k` | numeric | `scale` | `printed_agg_rate` | Rate total per100k (numeric value) | 13 | `945.0`, `982.1`, `1031.7` |
| `rate_infectious_parasitic_per100k` | numeric | `scale` | `printed_agg_rate` | Rate infectious parasitic per100k (numeric value) | 13 | `14.1`, `13.0`, `12.2` |
| `rate_neoplasms_cancer_per100k` | numeric | `scale` | `printed_agg_rate` | Cancer (neoplasms) mortality rate (per 100,000 population) (per 100,000 pop.) | 13 | `142.3`, `142.9`, `141.3` |
| `rate_circulatory_cardiovascular_per100k` | numeric | `scale` | `printed_agg_rate` | Cardiovascular mortality rate (per 100,000 population) (per 100,000 pop.) | 13 | `489.7`, `517.5`, `530.2` |
| `rate_respiratory_per100k` | numeric | `scale` | `printed_agg_rate` | Rate respiratory per100k (numeric value) | 13 | `108.3`, `107.5`, `139.5` |
| `rate_digestive_per100k` | numeric | `scale` | `printed_agg_rate` | Rate digestive per100k (numeric value) | 13 | `22.7`, `24.6`, `25.3` |
| `rate_external_accidents_poisonings_per100k` | numeric | `scale` | `printed_agg_rate` | Rate external accidents poisonings per100k (numeric value) | 13 | `54.2`, `54.3`, `57.2` |
| `source_ref` | string | `nominal` | `structural_key` | Primary archival source citation (NSI ID, printed page & PDF page) | 0 | `NSI010001991_p54_pdf070; NSI010001`, `NSI010002084_p54_pdf070; NSI010002`, `NSI010002149_p54_pdf070` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 0 | `1938 Short International Nomenclat`, `First year of ICD-7 (1955 rev.) na`, `ICD-7 B-list (B1-B50): infectious=` |

### 10. `01_national_time_series/tables/industry_01_output_energy_physical_1944_1991.csv` (40 rows × 19 columns)
- **Title:** PRB Industry & Energy: Output Indices, Group A/B Shares & Physical Production (1944-1991)
- **SPSS file:** `01_national_time_series/spss/industry_01_output_energy_physical_1944_1991.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1948`, `1949`, `1950` |
| `ind_gross_output_idx_1939` | numeric | `scale` | `printed_primary` | Gross industrial output volume index (1939=100) | 29 | `203`, `268`, `309` |
| `ind_gross_output_idx_1985` | numeric | `scale` | `printed_primary` | Ind gross output index 1985 | 8 | `2.2`, `3.4`, `4.7` |
| `ind_group_a_means_prod_pct` | numeric | `scale` | `printed_agg_rate` | Group A (means of production) share of industrial output (%) | 10 | `36.7`, `37.0`, `38.2` |
| `ind_group_b_consumer_goods_pct` | numeric | `scale` | `printed_agg_rate` | Group B (consumer goods) share of industrial output (%) | 10 | `63.3`, `63.0`, `61.8` |
| `electricity_mln_kwh` | numeric | `scale` | `printed_primary` | Total electricity generation (million kWh) | 1 | `550`, `657`, `797` |
| `coal_total_ths_t` | numeric | `scale` | `printed_agg_rate` | Total coal extraction (thousand metric tonnes) (thousand tonnes) | 1 | `4266`, `5232`, `5928` |
| `crude_steel_ths_t` | numeric | `scale` | `printed_primary` | Crude steel output (thousand metric tonnes) (thousand tonnes) | 1 | `5.0`, `5.8`, `5.1` |
| `rolled_ferrous_metals_ths_t` | numeric | `scale` | `printed_primary` | Rolled ferrous metals (thousands) (metric tonnes) | 1 | `3.1`, `4.9`, `6.1` |
| `cement_ths_t` | numeric | `scale` | `printed_primary` | Cement output (thousand metric tonnes) (thousand tonnes) | 1 | `378`, `491`, `602` |
| `nitrogen_fertilizers_excl_urea_100n_ths_t` | numeric | `scale` | `printed_primary` | Nitrogen fertilizers excl urea 100n (thousands) (metric tonnes) | 1 | `0.0`, `18.2`, `27.1` |
| `phosphate_fertilizers_100p2o5_ths_t` | numeric | `scale` | `printed_primary` | Phosphate fertilizers 100p2o5 (thousands) (metric tonnes) | 1 | `0.0`, `3.2`, `12.9` |
| `cotton_fabrics_mln_m` | numeric | `scale` | `printed_primary` | Cotton fabrics production (million meters) | 1 | `58.3`, `65.8`, `83.1` |
| `wool_fabrics_mln_m` | numeric | `scale` | `printed_primary` | Wool fabrics (millions) m | 1 | `5.4`, `6.5`, `8.9` |
| `sugar_ths_t` | numeric | `scale` | `printed_primary` | Refined sugar output (thousand metric tonnes) (thousand tonnes) | 8 | `60.6`, `65.4`, `36.9` |
| `tobacco_products_ths_t` | numeric | `scale` | `printed_primary` | Tobacco products output (thousand metric tonnes) (thousand tonnes) | 1 | `7.3`, `9.2`, `10.0` |
| `source_nsi_id` | string | `nominal` | `structural_key` | NSI Digital Library catalog volume identifier (NSI01000xxxx) | 0 | `NSI010001934;NSI010004298`, `NSI010001934`, `NSI010004298;NSI010002657` |
| `source_pages` | string | `nominal` | `structural_key` | Exact printed page(s) in the cited NSI publication | 0 | `SG_1960:93,96-98;SG_1990:163`, `SG_1960:93,96-98`, `SG_1990:16,18,163;SG_1970:117,125` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 0 | `Physical series from SG_1960 Table`, `SG_1960 Tables 3 & 8; coal=gross e`, `SG_1960 Tables 3 & 8; idx_1985 fro` |

### 11. `01_national_time_series/tables/justice_01_crime_convictions_juveniles_1944_1991.csv` (48 rows × 33 columns)
- **Title:** PRB Criminal Justice: Convictions, Political Offenses, Juveniles & Sentences (1944-1991)
- **SPSS file:** `01_national_time_series/spss/justice_01_crime_convictions_juveniles_1944_1991.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1944`, `1945`, `1946` |
| `penal_code_regime` | string | `nominal` | `structural_key` | Active Bulgarian Penal Code regime (1896 / 1951 / 1968) | 0 | `1896_criminal_law`, `1951_penal_code`, `1968_penal_code` |
| `crimes_convicted_total` | integer | `scale` | `printed_agg_rate` | Total crimes ending in conviction | 0 | `19211`, `36712`, `26761` |
| `persons_convicted_total` | integer | `scale` | `printed_agg_rate` | Total persons convicted | 0 | `19335`, `43685`, `26623` |
| `persons_convicted_male` | numeric | `scale` | `printed_primary` | Persons convicted male (numeric value) | 16 | `29198`, `29794`, `27496` |
| `persons_convicted_female` | numeric | `scale` | `printed_primary` | Persons convicted female (numeric value) | 16 | `5334`, `5962`, `4498` |
| `persons_convicted_juveniles_14_17` | numeric | `scale` | `printed_primary` | Convicted juveniles aged 14-17 (persons) | 15 | `2165`, `2227`, `1708` |
| `persons_convicted_prior_convictions` | numeric | `scale` | `printed_primary` | Persons convicted prior convictions (numeric value) | 21 | `5150`, `7101`, `6835` |
| `persons_convicted_recidivists` | numeric | `scale` | `printed_primary` | Persons convicted recidivists (numeric value) | 21 | `1026`, `1888`, `1850` |
| `convicted_per_100k_total_pop` | integer | `scale` | `printed_agg_rate` | Convicted persons per 100,000 total population (per 100,000 pop.) | 0 | `281`, `629`, `380` |
| `convicted_per_100k_liable_pop` | numeric | `scale` | `printed_agg_rate` | Convicted per 100k liable population | 24 | `418`, `455`, `437` |
| `crimes_against_republic` | numeric | `scale` | `printed_primary` | Persons convicted of crimes against the Republic (political offenses) (persons) | 22 | `281`, `224`, `266` |
| `crimes_against_person` | numeric | `scale` | `printed_primary` | Crimes against person (numeric value) | 20 | `10990`, `11923`, `10257` |
| `crimes_against_socialist_property` | numeric | `scale` | `printed_primary` | Crimes against socialist property (numeric value) | 20 | `6173`, `5592`, `5537` |
| `crimes_against_personal_property` | numeric | `scale` | `printed_primary` | Crimes against personal property (numeric value) | 19 | `5227`, `5189`, `4766` |
| `economic_crimes_convicted` | numeric | `scale` | `printed_primary` | Economic crimes convicted (numeric value) | 20 | `1739`, `1184`, `1214` |
| `homicide_convicted` | integer | `scale` | `printed_primary` | Homicide convicted (numeric value) | 0 | `495`, `815`, `731` |
| `rape_convicted` | numeric | `scale` | `printed_primary` | Rape convicted (numeric value) | 24 | `408`, `397`, `436` |
| `theft_socialist_property_convicted` | numeric | `scale` | `printed_primary` | Theft socialist property convicted (numeric value) | 24 | `2475`, `2769`, `2719` |
| `theft_personal_property_convicted` | numeric | `scale` | `printed_primary` | Theft personal property convicted (numeric value) | 24 | `3261`, `3164`, `3131` |
| `theft_convicted` | integer | `scale` | `printed_primary` | Theft convicted (numeric value) | 0 | `6025`, `11397`, `9385` |
| `robbery_convicted` | integer | `scale` | `printed_primary` | Robbery convicted (numeric value) | 0 | `23`, `52`, `65` |
| `embezzlement_convicted` | integer | `scale` | `printed_primary` | Embezzlement convicted (numeric value) | 0 | `380`, `572`, `374` |
| `hooliganism_convicted` | numeric | `scale` | `printed_primary` | Hooliganism convicted (numeric value) | 24 | `924`, `858`, `1121` |
| `transport_crimes_convicted` | numeric | `scale` | `printed_primary` | Transport crimes convicted (numeric value) | 24 | `2868`, `2069`, `2337` |
| `prison_sentences` | numeric | `scale` | `printed_primary` | Imprisonment sentences imposed | 16 | `19523`, `19895`, `19796` |
| `death_sentences` | numeric | `scale` | `printed_primary` | Death sentences imposed (moratorium from 1990) | 16 | `15`, `7`, `8` |
| `corrective_labor_sentences` | numeric | `scale` | `printed_primary` | Corrective labor sentences (numeric value) | 16 | `8693`, `8659`, `6470` |
| `fine_sentences` | numeric | `scale` | `printed_primary` | Fine sentences (numeric value) | 16 | `5192`, `6197`, `4937` |
| `mandatory_settlement_sentences` | numeric | `scale` | `printed_primary` | Mandatory settlement sentences (numeric value) | 25 | `46`, `113`, `176` |
| `juvenile_reform_school_tvu` | numeric | `scale` | `printed_primary` | Juvenile reform school tvu (numeric value) | 16 | `615`, `511`, `418` |
| `source_ref` | string | `nominal` | `structural_key` | Primary archival source citation (NSI ID, printed page & PDF page) | 0 | `NSI010002575_pp14-16_pdf014-016`, `NSI010002575_pp14-16_pdf014-016; N`, `NSI010004443_pp25-28_pdf029-032; N` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 31 | `1951 Penal Code enacted (Feb 1951)`, `1951 Penal Code chapters: socialis`, `NSI010002575 p.200 prints typo Obs` |

### 12. `01_national_time_series/tables/labor_01_employment_wages_sectors_1948_1991.csv` (42 rows × 36 columns)
- **Title:** PRB Labor Force: Sectoral Employment, Nominal/Real Wages & 1990-91 Unemployment (1948-1991)
- **SPSS file:** `01_national_time_series/spss/labor_01_employment_wages_sectors_1948_1991.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1948`, `1950`, `1952` |
| `flag_currency_regime` | string | `nominal` | `structural_key` | 1=Pre-May 1952 lev (1943-1951), 2=1952-1961 reform lev, 3=Post-Jan 1962 10:1 redenominated lev (1962-1991); NSI retrospective series are generally scaled to post-1962 leva (code (1/2/3)) | 0 | `pre_1952_old_lev`, `1952_1961_reform_lev`, `1962_1991_new_lev` |
| `employed_total_ths` | numeric | `scale` | `printed_agg_rate` | Total employed population in the national economy (thousands) (thousand persons) | 33 | `4363.943`, `4459.484`, `4459.53` |
| `material_sphere_share_pct` | numeric | `scale` | `printed_agg_rate` | Material-production sphere share of total employment (%) | 2 | `95.7`, `95.0`, `93.6` |
| `non_material_sphere_share_pct` | numeric | `scale` | `printed_agg_rate` | Non material sphere share (%) | 2 | `4.3`, `5.0`, `6.4` |
| `workers_employees_total_ths` | numeric | `scale` | `printed_agg_rate` | State & cooperative workers and employees (thousands) (thousand persons) | 2 | `629`, `806`, `1016` |
| `workers_employees_total_persons` | numeric | `scale` | `printed_agg_rate` | Workers employees total persons (numeric value) | 19 | `629204`, `805928`, `1016008` |
| `workers_employees_female_pct` | numeric | `scale` | `printed_agg_rate` | Workers employees female (%) | 17 | `25.8`, `27.7`, `30.5` |
| `emp_industry_persons` | numeric | `scale` | `printed_primary` | Average annual workers and employees in industry (persons) | 20 | `263172`, `359089`, `401659` |
| `emp_construction_persons` | numeric | `scale` | `printed_primary` | Employment construction persons | 20 | `64736`, `64160`, `106406` |
| `emp_agriculture_persons` | numeric | `scale` | `printed_primary` | Average annual workers and employees in agriculture (persons) | 20 | `29985`, `37118`, `62853` |
| `emp_transport_persons` | numeric | `scale` | `printed_primary` | Employment transport persons | 20 | `41425`, `54565`, `69143` |
| `emp_trade_persons` | numeric | `scale` | `printed_primary` | Employment trade persons | 20 | `60400`, `85358`, `109426` |
| `emp_science_persons` | numeric | `scale` | `printed_primary` | Employment science persons | 20 | `1551`, `2383`, `5945` |
| `emp_education_persons` | numeric | `scale` | `printed_primary` | Employment education persons | 20 | `54161`, `63535`, `82770` |
| `emp_health_persons` | numeric | `scale` | `printed_primary` | Employment health persons | 20 | `15620`, `21179`, `30878` |
| `emp_admin_persons` | numeric | `scale` | `printed_primary` | Employment admin persons | 20 | `57756`, `59710`, `62885` |
| `emp_other_persons` | numeric | `scale` | `printed_primary` | Employment other persons | 20 | `40398`, `58831`, `84043` |
| `avg_annual_wage_total_leva` | numeric | `scale` | `printed_agg_rate` | Average annual nominal wage of workers & employees (leva) (leva/year) | 11 | `485`, `547`, `646` |
| `wage_industry_leva` | numeric | `scale` | `printed_primary` | Average annual nominal wage in industry (leva) (leva/year) | 14 | `457`, `542`, `663` |
| `wage_construction_leva` | numeric | `scale` | `printed_primary` | Wage construction (leva) | 14 | `640`, `639`, `812` |
| `wage_agriculture_leva` | numeric | `scale` | `printed_primary` | Average annual nominal wage in agriculture (leva) (leva/year) | 14 | `383`, `424`, `472` |
| `wage_transport_leva` | numeric | `scale` | `printed_primary` | Wage transport (leva) | 14 | `641`, `632`, `730` |
| `wage_trade_leva` | numeric | `scale` | `printed_primary` | Wage trade (leva) | 14 | `436`, `502`, `598` |
| `wage_education_leva` | numeric | `scale` | `printed_primary` | Wage education (leva) | 14 | `478`, `580`, `600` |
| `wage_health_leva` | numeric | `scale` | `printed_primary` | Wage health (leva) | 14 | `401`, `468`, `573` |
| `wage_admin_leva` | numeric | `scale` | `printed_primary` | Wage admin (leva) | 14 | `465`, `548`, `613` |
| `real_wage_idx_1952` | numeric | `scale` | `printed_primary` | Official real wage index (1952=100) | 34 | `100`, `112`, `132` |
| `real_wage_idx_1960` | numeric | `scale` | `printed_primary` | Real wage index 1960 | 34 | `100.0`, `110.4`, `142.6` |
| `real_wage_idx_1980` | numeric | `scale` | `printed_primary` | Real wage index 1980 | 32 | `100.0`, `106.8`, `110.2` |
| `min_monthly_wage_leva` | numeric | `scale` | `printed_primary` | Min monthly wage (leva) | 36 | `100`, `120`, `140` |
| `unemployed_registered_end_yr` | numeric | `scale` | `printed_primary` | Registered unemployed persons at year-end (1990-1991) | 40 | `65079`, `419123` |
| `unemployment_rate_pct` | numeric | `scale` | `printed_agg_rate` | Registered unemployment rate (1990-1991, %) | 40 | `1.56`, `10.52` |
| `source_nsi_id` | string | `nominal` | `structural_key` | NSI Digital Library catalog volume identifier (NSI01000xxxx) | 0 | `NSI010002657;NSI010003535`, `NSI010001934;NSI010003535`, `NSI010002657;NSI010001934;NSI01000` |
| `source_pages` | string | `nominal` | `structural_key` | Exact printed page(s) in the cited NSI publication | 0 | `SG_1970 p.66,p.408; SG_1980 pp.12-`, `SG_1960 p.69,p.322; SG_1980 p.12`, `SG_1970 p.66,p.408; SG_1960 pp.71,` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 0 | `wages retroactively expressed in p`, `SG_1960 branch taxonomy: emp_agric`, `Wages from SG_1960 p.322 divided b` |

### 13. `01_national_time_series/tables/labor_02_female_employment_pensions_1948_1991.csv` (44 rows × 39 columns)
- **Title:** PRB Female Sectoral Employment & Pension System (1948-1991)
- **SPSS file:** `01_national_time_series/spss/labor_02_female_employment_pensions_1948_1991.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1948`, `1949`, `1950` |
| `flag_currency_regime` | integer | `nominal` | `structural_key` | 1=Pre-May 1952 lev (1943-1951), 2=1952-1961 reform lev, 3=Post-Jan 1962 10:1 redenominated lev (1962-1991); NSI retrospective series are generally scaled to post-1962 leva (code (1/2/3)) | 0 | `1`, `2`, `3` |
| `female_emp_total_n` | numeric | `scale` | `printed_agg_rate` | Female employment total (count) | 14 | `237172`, `329238`, `437268` |
| `female_emp_total_pct` | numeric | `scale` | `printed_agg_rate` | Female share of workers and employees (%) | 7 | `27.4`, `25.8`, `27.7` |
| `female_emp_industry_n` | numeric | `scale` | `printed_primary` | Female employment industry (count) | 19 | `199336`, `290208`, `378306` |
| `female_emp_industry_pct` | numeric | `scale` | `printed_agg_rate` | Female share of industrial workers and employees (%) | 12 | `27.8`, `30.3`, `32.8` |
| `female_emp_construction_n` | numeric | `scale` | `printed_primary` | Female employment construction (count) | 19 | `6607`, `13602`, `27547` |
| `female_emp_construction_pct` | numeric | `scale` | `printed_agg_rate` | Female employment construction (%) | 12 | `4.2`, `4.5`, `6.1` |
| `female_emp_agriculture_n` | numeric | `scale` | `printed_primary` | Female employment agriculture (count) | 19 | `26803`, `66017`, `144220` |
| `female_emp_agriculture_pct` | numeric | `scale` | `printed_agg_rate` | Female employment agriculture (%) | 12 | `23.2`, `18.9`, `19.7` |
| `female_emp_transport_n` | numeric | `scale` | `printed_primary` | Female employment transport (count) | 19 | `7901`, `10873`, `19563` |
| `female_emp_transport_pct` | numeric | `scale` | `printed_agg_rate` | Female employment transport (%) | 12 | `13.8`, `9.7`, `6.9` |
| `female_emp_trade_n` | numeric | `scale` | `printed_primary` | Female employment trade (count) | 19 | `44423`, `61918`, `97881` |
| `female_emp_trade_pct` | numeric | `scale` | `printed_agg_rate` | Female employment trade (%) | 12 | `23.0`, `33.8`, `33.9` |
| `female_emp_education_culture_n` | numeric | `scale` | `printed_primary` | Female employment education culture (count) | 19 | `66251`, `79390`, `112748` |
| `female_emp_education_culture_pct` | numeric | `scale` | `printed_agg_rate` | Female employment education culture (%) | 21 | `51.6`, `54.3`, `56.8` |
| `female_emp_education_only_pct` | numeric | `scale` | `printed_agg_rate` | Female employment education only (%) | 32 | `68.9`, `72.0`, `74.5` |
| `female_emp_culture_only_pct` | numeric | `scale` | `printed_agg_rate` | Female employment culture only (%) | 32 | `47.0`, `53.2`, `56.6` |
| `female_emp_health_social_n` | numeric | `scale` | `printed_primary` | Female employment health social (count) | 19 | `32972`, `41837`, `61587` |
| `female_emp_health_social_pct` | numeric | `scale` | `printed_agg_rate` | Female employment health social (%) | 12 | `57.9`, `60.6`, `61.2` |
| `female_emp_admin_n` | numeric | `scale` | `printed_primary` | Female employment admin (count) | 19 | `14879`, `13407`, `13395` |
| `female_emp_admin_pct` | numeric | `scale` | `printed_agg_rate` | Female employment admin (%) | 12 | `24.5`, `26.2`, `25.6` |
| `total_pensions_ths` | integer | `scale` | `printed_agg_rate` | Total pensions paid at year-end (thousands) (thousand pensions) | 0 | `763`, `779`, `795` |
| `work_service_old_age_disability_pensions_ths` | integer | `scale` | `printed_primary` | Work service old age disability pensions (thousands) | 0 | `85`, `91`, `99` |
| `old_age_only_pensions_ths` | numeric | `scale` | `printed_primary` | Old age only pensions (thousands) | 34 | `67`, `71`, `76` |
| `general_work_disability_pensions_ths` | numeric | `scale` | `printed_primary` | General work disability pensions (thousands) | 34 | `18`, `20`, `23` |
| `agricultural_tkzs_pensions_ths` | integer | `scale` | `printed_primary` | Agricultural tkzs pensions (thousands) | 0 | `585`, `594`, `601` |
| `war_civil_disability_pensions_ths` | integer | `scale` | `printed_primary` | War civil disability pensions (thousands) | 0 | `84`, `83`, `75` |
| `peoples_merit_pensions_ths` | integer | `scale` | `printed_primary` | Peoples merit pensions (thousands) | 0 | `8`, `9`, `10` |
| `social_pensions_ths` | numeric | `scale` | `printed_primary` | Social pensions (thousands) | 25 | `13`, `33`, `36` |
| `total_pension_expenditure_mln_leva` | numeric | `scale` | `printed_agg_rate` | Total annual pension expenditure (million leva, post-1962 scale) | 0 | `45.3`, `54.2`, `63.2` |
| `work_service_pension_exp_mln_leva` | numeric | `scale` | `printed_primary` | Work service pension exp (millions) (leva) | 0 | `12.5`, `18.2`, `23.8` |
| `agricultural_pension_exp_mln_leva` | numeric | `scale` | `printed_primary` | Agricultural pension exp (millions) (leva) | 0 | `22.5`, `22.8`, `23.1` |
| `avg_annual_pension_leva` | numeric | `scale` | `printed_agg_rate` | Average annual pension per pensioner (leva) (leva/year) | 5 | `59`, `85`, `98` |
| `avg_annual_pension_incl_comp_leva` | numeric | `scale` | `printed_agg_rate` | Avg annual pension incl comp (leva) | 42 | `1680`, `5157` |
| `avg_annual_pension_work_service_leva` | numeric | `scale` | `printed_agg_rate` | Avg annual pension work service (leva) | 6 | `147`, `247`, `345` |
| `avg_annual_pension_agricultural_leva` | numeric | `scale` | `printed_agg_rate` | Avg annual pension agricultural (leva) | 6 | `38`, `24`, `64` |
| `source_ref` | string | `nominal` | `structural_key` | Primary archival source citation (NSI ID, printed page & PDF page) | 0 | `NSI010001872_p226_pdf256; NSI01000`, `NSI010001872_p226_pdf256`, `NSI010001934_p71_pdf089; NSI010001` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 0 | `[Pensions] SG 1959 breaks out old-`, `[Pensions] SG 1959 old-age=71k, di`, `[Pensions] SG 1959 old-age=76k, di` |

### 14. `01_national_time_series/tables/living_standards_01_consumption_durables_savings_1952_1991.csv` (40 rows × 25 columns)
- **Title:** PRB Living Standards: Real Income, Food Consumption, Durables & Savings (1952-1991)
- **SPSS file:** `01_national_time_series/spss/living_standards_01_consumption_durables_savings_1952_1991.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1952`, `1953`, `1954` |
| `flag_currency_regime` | string | `nominal` | `structural_key` | 1=Pre-May 1952 lev (1943-1951), 2=1952-1961 reform lev, 3=Post-Jan 1962 10:1 redenominated lev (1962-1991); NSI retrospective series are generally scaled to post-1962 leva (code (1/2/3)) | 0 | `1952_1961_reform_lev`, `1962_1991_new_lev` |
| `real_income_pc_idx_1952` | numeric | `scale` | `printed_agg_rate` | Official real income per capita index (1952=100) | 4 | `100`, `122`, `124` |
| `real_income_pc_idx_1985` | numeric | `scale` | `printed_agg_rate` | Real income per capita index 1985 | 34 | `100.0`, `106.9`, `110.4` |
| `cons_meat_kg` | numeric | `scale` | `printed_primary` | Annual per-capita consumption of meat and meat products (kg) (kg/capita) | 4 | `21.3`, `26.6`, `27.5` |
| `cons_milk_liters` | numeric | `scale` | `printed_primary` | Annual per-capita consumption of milk and dairy (liters) (liters/capita) | 4 | `80.2`, `81.0`, `84.9` |
| `cons_eggs_n` | numeric | `scale` | `printed_primary` | Annual per-capita consumption of eggs (count) (eggs/capita) | 2 | `68`, `67`, `69` |
| `cons_sugar_kg` | numeric | `scale` | `printed_primary` | Annual per-capita consumption of sugar (kg) (kg/capita) | 4 | `6.5`, `11.6`, `14.2` |
| `cons_bread_flour_kg` | numeric | `scale` | `printed_primary` | Annual per-capita consumption of bread and flour products (kg) (kg/capita) | 18 | `264.0`, `257.0`, `261.4` |
| `cons_vegetables_kg` | numeric | `scale` | `printed_primary` | Cons vegetables (kg) | 4 | `79.6`, `73.3`, `90.7` |
| `cons_fruits_kg` | numeric | `scale` | `printed_primary` | Cons fruits (kg) | 4 | `91.8`, `83.5`, `102.0` |
| `cons_cotton_fabrics_m2` | numeric | `scale` | `printed_primary` | Cons cotton fabrics (sq. meters) | 4 | `8.6`, `13.4`, `13.1` |
| `cons_footwear_pairs` | numeric | `scale` | `printed_primary` | Cons footwear pairs (numeric value) | 2 | `0.3`, `0.6`, `0.7` |
| `durables_radios_per100hh` | numeric | `scale` | `printed_agg_rate` | Durables radios per100hh (numeric value) | 24 | `59`, `62`, `76` |
| `durables_tvs_per100hh` | numeric | `scale` | `printed_agg_rate` | Television sets per 100 households | 24 | `8`, `42`, `66` |
| `durables_washers_per100hh` | numeric | `scale` | `printed_agg_rate` | Washing machines per 100 households | 24 | `23`, `50`, `59` |
| `durables_fridges_per100hh` | numeric | `scale` | `printed_agg_rate` | Refrigerators per 100 households | 24 | `5`, `29`, `59` |
| `durables_cars_per100hh` | numeric | `scale` | `printed_agg_rate` | Passenger cars per 100 households | 24 | `2`, `6`, `15` |
| `pensions_total_ths` | numeric | `scale` | `printed_agg_rate` | Pensions total (thousands) | 12 | `794`, `786`, `770` |
| `pension_avg_annual_leva` | numeric | `scale` | `printed_agg_rate` | Pension avg annual (leva) | 12 | `85`, `81`, `94` |
| `savings_deposits_ths_n` | numeric | `scale` | `printed_primary` | State Savings Bank (DSK) savings deposit accounts (thousands) (thousand accounts) | 22 | `4353`, `4837`, `4427` |
| `savings_total_mln_leva` | numeric | `scale` | `printed_agg_rate` | Total household savings deposits in DSK (million leva) | 13 | `166.5`, `174.6`, `190.8` |
| `source_nsi_id` | string | `nominal` | `structural_key` | NSI Digital Library catalog volume identifier (NSI01000xxxx) | 0 | `NSI010004298; NSI010002657`, `NSI010001934`, `NSI010003535; NSI010001934` |
| `source_pages` | string | `nominal` | `structural_key` | Exact printed page(s) in the cited NSI publication | 0 | `NSI010004298:p.22; NSI010002657:p.`, `NSI010001934:p.283; NSI010001934:p`, `NSI010003535:p.20; NSI010003535:pp` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 19 | `Pensions in 1962 new leva (SG_1960`, `SG_1960 p.283 pre-reform avg=814 l`, `SG_1960 p.283 pre-reform avg=936 l` |

### 15. `01_national_time_series/tables/macro_01_nmp_gdp_accumulation_1948_1991.csv` (44 rows × 24 columns)
- **Title:** PRB Macroeconomic Accounts: GSP, NMP, Accumulation & 1980-91 SNA GDP Bridge (1948-1991)
- **SPSS file:** `01_national_time_series/spss/macro_01_nmp_gdp_accumulation_1948_1991.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1948`, `1949`, `1950` |
| `flag_accounting_regime` | string | `nominal` | `structural_key` | pre_mps_transition (1943-47), mps_nmp (1948-79), mps_nmp_plus_sna_gdp_bridge (1980-91) (regime code) | 0 | `MPS_NMP_only`, `MPS_and_SNA_GDP_bridge` |
| `flag_currency_regime` | string | `nominal` | `structural_key` | 1=Pre-May 1952 lev (1943-1951), 2=1952-1961 reform lev, 3=Post-Jan 1962 10:1 redenominated lev (1962-1991); NSI retrospective series are generally scaled to post-1962 leva (code (1/2/3)) | 0 | `pre_1952_old_lev`, `1952_1961_reform_lev`, `1962_1991_new_lev` |
| `gsp_curr_mln_leva` | numeric | `scale` | `printed_primary` | Gross Social Product at current prices (MPS) (million leva) | 4 | `2431.0`, `3124.4`, `4945.2` |
| `nmp_curr_mln_leva` | numeric | `scale` | `printed_primary` | Net Material Product (National Income) at current prices (MPS) (million leva) | 4 | `1576.9`, `1876.6`, `2580.6` |
| `nmp_pc_curr_leva` | numeric | `scale` | `printed_agg_rate` | Net Material Product per capita at current prices (leva/capita) | 36 | `2314`, `2840`, `2998` |
| `nmp_real_idx_1939` | numeric | `scale` | `printed_primary` | Real Net Material Product index (1939=100) | 14 | `101.3`, `100`, `139.7` |
| `nmp_real_idx_1980` | numeric | `scale` | `printed_primary` | Nmp real index 1980 | 24 | `8.7`, `12.1`, `17.5` |
| `nmp_share_industry_pct` | numeric | `scale` | `printed_agg_rate` | Industry share of Net Material Product (%) | 4 | `23`, `33`, `29` |
| `nmp_share_construction_pct` | numeric | `scale` | `printed_agg_rate` | Nmp share construction (%) | 4 | `4`, `6`, `7` |
| `nmp_share_agriculture_pct` | numeric | `scale` | `printed_agg_rate` | Agriculture share of Net Material Product (%) | 4 | `58`, `45`, `39` |
| `nmp_share_forestry_pct` | numeric | `scale` | `printed_agg_rate` | Nmp share forestry (%) | 4 | `1`, `0`, `0.7` |
| `nmp_share_transport_comms_pct` | numeric | `scale` | `printed_agg_rate` | Nmp share transport comms (%) | 4 | `2`, `3`, `4` |
| `nmp_share_trade_pct` | numeric | `scale` | `printed_agg_rate` | Nmp share trade (%) | 4 | `8`, `19`, `17` |
| `nmp_share_other_pct` | numeric | `scale` | `printed_agg_rate` | Nmp share other (%) | 4 | `4`, `5`, `3` |
| `nmp_use_consumption_pct` | numeric | `scale` | `printed_agg_rate` | Consumption fund share of used NMP (%) | 4 | `76.2`, `69.7`, `79.7` |
| `nmp_use_accumulation_pct` | numeric | `scale` | `printed_agg_rate` | Accumulation (investment) fund share of used NMP (%) | 4 | `23.8`, `30.3`, `20.3` |
| `gdp_curr_mln_leva` | numeric | `scale` | `printed_primary` | Gross Domestic Product at current prices (SNA bridge, 1980-1991) (million leva) | 41 | `39579.2`, `45389.8`, `131058.0` |
| `gdp_pc_curr_leva` | numeric | `scale` | `printed_agg_rate` | GDP per capita at current prices (SNA bridge, 1980-1991) (leva/capita) | 37 | `2910`, `3638`, `4072` |
| `gdp_real_growth_prev_yr_pct` | numeric | `scale` | `printed_agg_rate` | Real GDP annual growth rate vs previous year (%) | 42 | `-9.1`, `-11.7` |
| `capital_investments_mln_leva` | numeric | `scale` | `printed_primary` | Total capital investments (comparable/current NSI series) (million leva) | 1 | `365.2`, `371.2`, `464.3` |
| `source_nsi_id` | string | `nominal` | `structural_key` | NSI Digital Library catalog volume identifier (NSI01000xxxx) | 0 | `NSI010003535;NSI010004298;NSI01000`, `NSI010002657`, `NSI010003535;NSI010004361` |
| `source_pages` | string | `nominal` | `structural_key` | Exact printed page(s) in the cited NSI publication | 0 | `SG_1980 pp.12,138; SG_1990 p.120; `, `SG_1970 p.88`, `SG_1980 p.12; SG_1991 p.12` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 0 | `1948 GSP/NMP estimated by State Pl`, `Only capital investments published`, `Retroactively expressed in post-19` |

### 16. `01_national_time_series/tables/politics_01_elections_bkp_mass_orgs_1945_1991.csv` (323 rows × 13 columns)
- **Title:** PRB Politics & State Institutions: Elections, People's Councils & Mass Organizations (1945-1991)
- **SPSS file:** `01_national_time_series/spss/politics_01_elections_bkp_mass_orgs_1945_1991.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `panel_section` | string | `nominal` | `structural_key` | Structured table section / thematic panel identifier | 0 | `legislative_elections`, `elected_organs_composition`, `state_organs_and_councils` |
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1945`, `1946`, `1986` |
| `ref_date` | string | `nominal` | `structural_key` | Exact reference or election date (YYYY-MM-DD) | 0 | `1945-11-18`, `1946-10-27`, `1986-06-08` |
| `entity_code` | string | `nominal` | `structural_key` | Standardized institutional or party entity code | 0 | `xxvi_national_assembly`, `vi_grand_national_assembly`, `ix_national_assembly` |
| `entity_label_en` | string | `nominal` | `structural_key` | Institution, council, or organization name (English) | 0 | `XXVI Ordinary National Assembly`, `VI Grand National Assembly`, `IX National Assembly deputies` |
| `entity_label_bg` | string | `nominal` | `structural_key` | Institution, council, or organization name (Bulgarian) | 0 | `XXVI Обикновено народно събрание`, `VI Велико народно събрание`, `Народни представители (IX НС)` |
| `indicator_code` | string | `nominal` | `structural_key` | Standardized indicator code within panel | 0 | `registered_voters_total`, `registered_voters_urban`, `registered_voters_rural` |
| `indicator_label_en` | string | `nominal` | `structural_key` | Indicator description (English) | 0 | `Registered voters (total)`, `Registered voters (urban)`, `Registered voters (rural)` |
| `value` | integer | `scale` | `printed_primary` | Reported statistical value (see unit column) | 0 | `4558332`, `1375384`, `3182948` |
| `unit` | string | `nominal` | `structural_key` | Measurement unit of reported value | 0 | `persons`, `count` |
| `share_pct` | numeric | `scale` | `printed_agg_rate` | Percentage share of group total (%) | 172 | `30.2`, `69.8`, `54.3` |
| `source_ref` | string | `nominal` | `structural_key` | Primary archival source citation (NSI ID, printed page & PDF page) | 0 | `NSI010001498_p434-438_pdf452-456`, `NSI010001567_p316-319_pdf328-331`, `NSI010004058_p14-16_pdf032-034; NS` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 258 | `XXVI Ordinary National Assembly; o`, `Includes 313,968 voters of Sofia C`, `Excludes 313,968 Sofia City voters` |

### 17. `01_national_time_series/tables/trade_01_foreign_trade_cmea_west_1944_1991.csv` (39 rows × 21 columns)
- **Title:** PRB Foreign Trade: Turnover, Balance & CMEA/USSR/OECD Bloc Shares (1944-1991)
- **SPSS file:** `01_national_time_series/spss/trade_01_foreign_trade_cmea_west_1944_1991.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1944`, `1945`, `1946` |
| `flag_currency_regime` | string | `nominal` | `structural_key` | 1=Pre-May 1952 lev (1943-1951), 2=1952-1961 reform lev, 3=Post-Jan 1962 10:1 redenominated lev (1962-1991); NSI retrospective series are generally scaled to post-1962 leva (code (1/2/3)) | 0 | `pre_1952_lev`, `post_1962_valuta_lev`, `1952_1961_valuta_lev` |
| `trade_turnover_mln_valuta_leva` | numeric | `scale` | `printed_agg_rate` | Total foreign trade turnover (million valuta leva) | 0 | `17834.989`, `18052.081`, `32456.019` |
| `exports_mln_valuta_leva` | numeric | `scale` | `printed_primary` | Total exports (million valuta leva) | 0 | `11356.702`, `12232.444`, `14941.736` |
| `imports_mln_valuta_leva` | numeric | `scale` | `printed_primary` | Total imports (million valuta leva) | 0 | `6478.287`, `5819.637`, `17514.283` |
| `trade_balance_mln_valuta_leva` | numeric | `scale` | `curator_derived` | Foreign trade balance: exports minus imports (million valuta leva) | 0 | `4878.415`, `6412.807`, `-2572.547` |
| `bloc_share_basis` | string | `nominal` | `structural_key` | Trade bloc percentage denominator basis (total turnover / exports) | 3 | `total_turnover_pct` |
| `share_socialist_bloc_pct` | numeric | `scale` | `printed_agg_rate` | Socialist countries share of foreign trade (%) | 19 | `89.5`, `84.7`, `84.5` |
| `share_cmea_pct` | numeric | `scale` | `printed_agg_rate` | CMEA (COMECON) share of foreign trade (%) | 12 | `87.3`, `81.9`, `81.0` |
| `share_ussr_pct` | numeric | `scale` | `printed_agg_rate` | USSR share of foreign trade (%) | 10 | `0.6`, `90.1`, `74.6` |
| `share_developed_capitalist_pct` | numeric | `scale` | `printed_agg_rate` | Developed capitalist (OECD/West) share of foreign trade (%) | 22 | `8.8`, `12.2`, `13.2` |
| `share_developing_countries_pct` | numeric | `scale` | `printed_agg_rate` | Developing countries share of foreign trade (%) | 22 | `1.7`, `3.1`, `2.9` |
| `share_eec_pct` | numeric | `scale` | `printed_agg_rate` | Share eec (%) | 23 | `11.8`, `12.3`, `10.2` |
| `share_other_non_cmea_eec_pct` | numeric | `scale` | `printed_agg_rate` | Share other non cmea eec (%) | 23 | `12.0`, `13.8`, `13.0` |
| `exports_ussr_mln_lv` | numeric | `scale` | `printed_primary` | Exports ussr (millions) (leva) | 10 | `112.006`, `11625.766`, `9865.249` |
| `imports_ussr_mln_lv` | numeric | `scale` | `printed_primary` | Imports ussr (millions) (leva) | 10 | `1.093`, `4631.870`, `14341.404` |
| `exports_frg_mln_lv` | numeric | `scale` | `printed_primary` | Exports frg (millions) (leva) | 10 | `9965.135`, `59.665`, `24.311` |
| `imports_frg_mln_lv` | numeric | `scale` | `printed_primary` | Imports frg (millions) (leva) | 10 | `4675.658`, `368.562`, `63.208` |
| `source_nsi_id` | string | `nominal` | `structural_key` | NSI Digital Library catalog volume identifier (NSI01000xxxx) | 0 | `NSI010001567`, `NSI010004298`, `NSI010001934` |
| `source_pages` | string | `nominal` | `structural_key` | Exact printed page(s) in the cited NSI publication | 0 | `SG_1947_48:171-173`, `SG_1990:22`, `SG_1960:258,260-261` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 0 | `Pre-1952 old leva (converted from `, `Pre-1952 old leva; geopolitical pi`, `Pre-1952 old leva; USSR=74.6% of t` |

### 18. `02_censuses_and_surveys/tables/census_01_population_ethnicity_education_1946_1985.csv` (286 rows × 13 columns)
- **Title:** PRB Population Censuses: Age, Education, Social Group, Ethnicity & Religion (1946-1985)
- **SPSS file:** `02_censuses_and_surveys/spss/census_01_population_ethnicity_education_1946_1985.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `census_year` | integer | `scale` | `structural_key` | Census year (YYYY) | 0 | `1946`, `1956`, `1965` |
| `panel_section` | string | `nominal` | `structural_key` | Structured table section / thematic panel identifier | 0 | `sex_residence`, `age_group`, `education_level_age8plus` |
| `universe_scope` | string | `nominal` | `structural_key` | Population universe scope (all_population / age_8_plus / cities_only) | 0 | `all_population`, `age_8_plus`, `cities_only_population` |
| `category_bg` | string | `nominal` | `structural_key` | Category label in original Bulgarian archival spelling | 0 | `В градовете`, `В селата`, `0-4` |
| `category_en` | string | `nominal` | `structural_key` | Category label in standardized English | 0 | `Urban`, `Rural`, `0-4 years` |
| `total` | integer | `scale` | `printed_agg_rate` | Total population or frequency count (persons/units) | 0 | `1735188`, `5294161`, `2556071` |
| `male` | numeric | `scale` | `printed_primary` | Male count (persons) | 8 | `888538`, `2628236`, `1276670` |
| `female` | numeric | `scale` | `printed_primary` | Female count (persons) | 8 | `846650`, `2665925`, `1279401` |
| `urban` | numeric | `scale` | `printed_primary` | Urban population or frequency count (persons/units) | 73 | `1735188`, `2556071`, `3822824` |
| `rural` | numeric | `scale` | `printed_primary` | Rural population or frequency count (persons/units) | 126 | `5294161`, `5057638`, `4405042` |
| `share_pct` | numeric | `scale` | `printed_agg_rate` | Percentage share of group total (%) | 238 | `24.7`, `33.6`, `46.5` |
| `source_ref` | string | `nominal` | `structural_key` | Primary archival source citation (NSI ID, printed page & PDF page) | 0 | `NSI010004361_p27_pdf051`, `NSI010001574_p2-7_pdf006-011`, `NSI010001872_p26-27_pdf040-041` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 0 | `Census date 31.XII.1946 (de facto `, `Census date 1.XII.1956 (de facto /`, `Census date 1.XII.1965 (permanent ` |

### 19. `02_censuses_and_surveys/tables/households_01_budgets_social_groups_1965_1990.csv` (942 rows × 13 columns)
- **Title:** PRB Household Budgets by Social Group: Workers, Employees & Collective Farmers (1965-1990)
- **SPSS file:** `02_censuses_and_surveys/spss/households_01_budgets_social_groups_1965_1990.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1965`, `1970`, `1975` |
| `social_group_bg` | string | `nominal` | `structural_key` | Social class / household group (Bulgarian archival) | 0 | `Общо`, `Работници`, `Интелигенция и служещи` |
| `social_group_en` | string | `nominal` | `structural_key` | Social class / household group (English) | 0 | `total_households`, `workers`, `intelligentsia_employees` |
| `budget_side` | string | `nominal` | `structural_key` | Household budget side (income vs expenditure) | 0 | `income`, `expenditure` |
| `item_level` | string | `nominal` | `structural_key` | Budget hierarchy level (total / component / sub-item) | 0 | `grand_total`, `subtotal`, `component` |
| `item_bg` | string | `nominal` | `structural_key` | Budget income or expenditure item (Bulgarian archival) | 0 | `ОБЩО`, `ОБЩ ДОХОД`, `Работна заплата` |
| `item_en` | string | `nominal` | `structural_key` | Budget income or expenditure item (English) | 0 | `Grand total (total income plus fin`, `Total income`, `Wages and salaries` |
| `leva_per_household` | integer | `scale` | `printed_agg_rate` | (leva) per household | 0 | `2486`, `2246`, `1453` |
| `leva_per_capita` | integer | `scale` | `printed_agg_rate` | (leva) per capita | 0 | `691`, `624`, `403` |
| `pct_share` | numeric | `scale` | `printed_agg_rate` | Percentage share of total budget or group (%) | 234 | `100.0`, `64.6`, `0` |
| `source_nsi_id` | string | `nominal` | `structural_key` | NSI Digital Library catalog volume identifier (NSI01000xxxx) | 0 | `NSI010004302`, `NSI010004365` |
| `source_pages` | string | `nominal` | `structural_key` | Exact printed page(s) in the cited NSI publication | 0 | `p. 21 (Tables 11-12)`, `p. 20 (Tables 9-10)`, `p. 22 (Tables 13-14)` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 0 | `In cash and kind; up to 1981 wages`, `In cash and kind; 1991 price liber`, `In cash and kind; comparable socia` |

### 20. `02_censuses_and_surveys/tables/housing_01_dwellings_utilities_censuses_1956_1985.csv` (438 rows × 15 columns)
- **Title:** PRB Housing Stock, Construction Materials, Utilities & Tenure Censuses (1956-1985)
- **SPSS file:** `02_censuses_and_surveys/spss/housing_01_dwellings_utilities_censuses_1956_1985.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `census_year` | integer | `scale` | `structural_key` | Census year (YYYY) | 0 | `1956`, `1965`, `1975` |
| `residence` | string | `nominal` | `structural_key` | Settlement residence category (total / urban / rural) | 0 | `total`, `urban`, `rural` |
| `panel_section` | string | `nominal` | `structural_key` | Structured table section / thematic panel identifier | 0 | `housing_stock_summary`, `construction_material`, `period_of_construction` |
| `category_bg` | string | `nominal` | `structural_key` | Category label in original Bulgarian archival spelling | 0 | `Жилищни сгради — общо`, `Общо`, `Железобетонни` |
| `category_en` | string | `nominal` | `structural_key` | Category label in standardized English | 0 | `Residential buildings — total`, `Total residential buildings`, `Reinforced concrete` |
| `buildings_n` | numeric | `scale` | `printed_primary` | Buildings (count) (numeric value) | 248 | `1533507`, `15330`, `711960` |
| `dwellings_n` | numeric | `scale` | `printed_primary` | Dwellings (count) (numeric value) | 211 | `540582`, `2063240`, `2002968` |
| `useful_area_m2` | numeric | `scale` | `printed_primary` | Useful area (sq. meters) | 255 | `20604366.4`, `101450112`, `99033764` |
| `living_area_m2` | numeric | `scale` | `printed_primary` | Living area (sq. meters) | 255 | `14438054.6`, `85636346`, `83567757` |
| `inhabitants_n` | numeric | `scale` | `printed_primary` | Inhabitants (count) (numeric value) | 233 | `2419609`, `8078094`, `8000443` |
| `share_pct` | numeric | `scale` | `printed_agg_rate` | Percentage share of group total (%) | 376 | `95.4`, `99.8`, `100.0` |
| `per_capita_or_rate` | numeric | `scale` | `printed_agg_rate` | Per capita or rate (numeric value) | 401 | `10.1`, `1.7`, `3.9` |
| `rate_unit` | string | `nominal` | `structural_key` | Measurement unit of reported rate or ratio | 401 | `m2_per_capita`, `persons_per_room`, `persons_per_dwelling` |
| `source_ref` | string | `nominal` | `structural_key` | Primary archival source citation (NSI ID, printed page & PDF page) | 0 | `NSI010001878_p1_pdf013`, `NSI010001878_p126_pdf138`, `NSI010001878_p5_pdf017` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 0 | `1 Dec 1956 Housing Census, Table I`, `1 Dec 1956 Housing Census, Table I`, `1 Dec 1956 Housing Census, Table I` |

### 21. `02_censuses_and_surveys/tables/living_standards_02_wage_income_inequality_1989.csv` (223 rows × 13 columns)
- **Title:** PRB Late-Socialist Wage & Household Income Distribution Inequality (1989)
- **SPSS file:** `02_censuses_and_surveys/spss/living_standards_02_wage_income_inequality_1989.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1989`, `1980`, `1984` |
| `panel` | string | `nominal` | `structural_key` | Distribution panel identifier (wages / household income) | 0 | `A_monthly_wage_brackets_dec1989`, `B_social_minimum_1989`, `C_monthly_pension_brackets_1989` |
| `subgroup_en` | string | `nominal` | `structural_key` | Subgroup label (English) | 0 | `total_personnel`, `workers`, `specialists` |
| `bracket_bg` | string | `nominal` | `structural_key` | Income or wage bracket label (Bulgarian archival) | 0 | `Общо`, `До 160`, `161-180` |
| `bracket_en` | string | `nominal` | `structural_key` | Income or wage bracket label (English) | 0 | `Total`, `Up to 160 leva`, `161-180 leva` |
| `lower_leva` | numeric | `scale` | `structural_key` | Lower (leva) (numeric value) | 52 | `0`, `161`, `181` |
| `upper_leva` | numeric | `scale` | `structural_key` | Upper (leva) (numeric value) | 75 | `160`, `180`, `200` |
| `count_or_share_value` | numeric | `scale` | `printed_agg_rate` | Count or share value (numeric value) | 0 | `100.0`, `9.3`, `6.8` |
| `value_unit` | string | `nominal` | `structural_key` | Value unit (text label) | 0 | `percent`, `leva_per_capita_per_month`, `leva_per_household_per_month` |
| `pct_share` | numeric | `scale` | `printed_agg_rate` | Percentage share of total budget or group (%) | 28 | `100.0`, `9.3`, `6.8` |
| `source_nsi_id` | string | `nominal` | `structural_key` | NSI Digital Library catalog volume identifier (NSI01000xxxx) | 0 | `NSI010004298` |
| `source_pages` | string | `nominal` | `structural_key` | Exact printed page(s) in the cited NSI publication | 0 | `p. 81 (PDF p. 103)`, `p. 84 (PDF p. 106)`, `p. 85 (PDF p. 109)` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 0 | `SG 1990 Ch. IV Table 6 (p. 81): gr`, `SG 1990 Ch. IV Table 8 (p. 81): of`, `SG 1990 Ch. IV Table 13 (p. 84): d` |

### 22. `02_censuses_and_surveys/tables/sociology_01_town_and_village_1986.csv` (625 rows × 12 columns)
- **Title:** PRB Sociological Survey 'Town and Village - 86': Class, Religiosity, BKP & Culture (1986)
- **SPSS file:** `02_censuses_and_surveys/spss/sociology_01_town_and_village_1986.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `survey_year` | integer | `scale` | `structural_key` | Sociological survey year (YYYY) | 0 | `1986`, `1968`, `1962` |
| `panel_section` | string | `nominal` | `structural_key` | Structured table section / thematic panel identifier | 0 | `social_class_structure`, `education_attainment`, `employment_spheres_and_occupation` |
| `row_group_bg` | string | `nominal` | `structural_key` | Row grouping dimension (Bulgarian archival) | 0 | `Основни социални групи`, `Подгрупи по квалификация`, `Изследвани лица (16+ г.)` |
| `row_group_en` | string | `nominal` | `structural_key` | Row grouping dimension (English) | 0 | `Main social groups`, `Qualification subgroups`, `All respondents (aged 16+)` |
| `category_bg` | string | `nominal` | `structural_key` | Category label in original Bulgarian archival spelling | 0 | `Общо`, `1. Работници`, `2. Селскостопански работници` |
| `category_en` | string | `nominal` | `structural_key` | Category label in standardized English | 0 | `Total respondents`, `1. Workers (industrial/constructio`, `2. Agricultural and forestry worke` |
| `subgroup_bg` | string | `nominal` | `structural_key` | Subgroup label (Bulgarian archival) | 0 | `Общо`, `Град`, `Село` |
| `subgroup_en` | string | `nominal` | `structural_key` | Subgroup label (English) | 0 | `Total`, `Urban`, `Rural` |
| `share_pct` | numeric | `scale` | `printed_agg_rate` | Percentage share of group total (%) | 4 | `100.0`, `50.38`, `23.28` |
| `unit` | string | `nominal` | `structural_key` | Measurement unit of reported value | 0 | `percent` |
| `source_ref` | string | `nominal` | `structural_key` | Primary archival source citation (NSI ID, printed page & PDF page) | 0 | `NSI010004148_p288_pdf289`, `NSI010004148_p60_pdf061`, `NSI010004148_p35_pdf036` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 0 | `Town and Village 86 empirical soci`, `Town and Village 68 vs 86 comparis`, `Town and Village 86 empirical soci` |

### 23. `03_regions/tables/cities_01_urban_population_1946_1991.csv` (52 rows × 12 columns)
- **Title:** PRB Major Cities Population Panel (>=20,000 inh., 52 Cities, 1946-1991)
- **SPSS file:** `03_regions/spss/cities_01_urban_population_1946_1991.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `city_bg` | string | `nominal` | `structural_key` | City name in original Bulgarian archival spelling | 0 | `София`, `Пловдив`, `Варна` |
| `city_en` | string | `nominal` | `structural_key` | City name in standardized English (UNGEGN 2012) | 0 | `Sofia`, `Plovdiv`, `Varna` |
| `oblast_1987_en` | string | `nominal` | `structural_key` | Parent 1987 Oblast name (English UNGEGN 2012) | 0 | `Sofia City`, `Plovdiv`, `Varna` |
| `pop_1946` | integer | `scale` | `printed_primary` | Population 1946 (numeric value) | 0 | `366801`, `126563`, `76954` |
| `pop_1956` | integer | `scale` | `printed_primary` | Population 1956 (numeric value) | 0 | `644727`, `161836`, `120345` |
| `pop_1965` | integer | `scale` | `printed_primary` | Population 1965 (numeric value) | 0 | `802388`, `222947`, `180633` |
| `pop_1975` | integer | `scale` | `printed_primary` | Population 1975 (numeric value) | 0 | `968211`, `300185`, `253039` |
| `pop_1985` | integer | `scale` | `printed_primary` | Population 1985 (numeric value) | 0 | `1121763`, `343064`, `302816` |
| `pop_1990` | integer | `scale` | `printed_primary` | Population 1990 (numeric value) | 0 | `1141142`, `379083`, `314913` |
| `pop_1991` | integer | `scale` | `printed_primary` | Population 1991 (numeric value) | 0 | `1140795`, `379112`, `316231` |
| `source_ref` | string | `nominal` | `structural_key` | Primary archival source citation (NSI ID, printed page & PDF page) | 0 | `NSI010001872_p24_pdf038;NSI0100044`, `NSI010001872_p24_pdf038;NSI0100044`, `NSI010001872_p23_pdf037;NSI0100044` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 0 | `All cities with end-of-year 1991 p`, `All cities with end-of-year 1991 p`, `All cities with end-of-year 1991 p` |

### 24. `03_regions/tables/oblasti_01_9_oblasti_panel_1987_1991.csv` (45 rows × 25 columns)
- **Title:** PRB Regional Panel: 9 Oblasti Socioeconomic & Demographic Series (1987-1991)
- **SPSS file:** `03_regions/spss/oblasti_01_9_oblasti_panel_1987_1991.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1987`, `1988`, `1989` |
| `oblast_code` | string | `nominal` | `structural_key` | Standardized 9-Oblast administrative identifier code (1987-1991) | 0 | `OBL01`, `OBL02`, `OBL03` |
| `oblast_bg` | string | `nominal` | `structural_key` | Oblast administrative name (Bulgarian archival) | 0 | `Гр. София`, `Бургаска`, `Варненска` |
| `oblast_en` | string | `nominal` | `structural_key` | Oblast administrative name (English UNGEGN 2012) | 0 | `Sofia City`, `Burgas`, `Varna` |
| `municipalities_n` | integer | `scale` | `printed_primary` | Municipalities (count) (numeric value) | 0 | `24`, `21`, `30` |
| `area_km2` | numeric | `scale` | `printed_primary` | Administrative land area (sq. km) | 0 | `1310.8`, `14656.7`, `11928.6` |
| `pop_total` | integer | `scale` | `printed_agg_rate` | Population total (numeric value) | 0 | `1209562`, `873905`, `981274` |
| `pop_urban` | integer | `scale` | `printed_primary` | Population urban (numeric value) | 0 | `1154774`, `578229`, `675246` |
| `pop_rural` | integer | `scale` | `printed_primary` | Population rural (numeric value) | 0 | `54788`, `295676`, `306028` |
| `pop_density_per_km2` | numeric | `scale` | `printed_agg_rate` | Population density per (sq. km) | 0 | `922.8`, `59.6`, `82.3` |
| `marriages_per_1000` | numeric | `scale` | `printed_agg_rate` | Marriages per 1000 (numeric value) | 0 | `7.5`, `7.3`, `7.7` |
| `birth_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | Birth rate per 1000 (numeric value) | 0 | `12.2`, `14.0`, `13.7` |
| `death_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | Death rate per 1000 (numeric value) | 0 | `9.5`, `11.3`, `11.1` |
| `natural_increase_per_1000` | numeric | `scale` | `printed_agg_rate` | Natural increase per 1000 (numeric value) | 0 | `2.7`, `2.6`, `-3.9` |
| `infant_mortality_per_1000` | numeric | `scale` | `printed_agg_rate` | Infant mortality per 1000 (numeric value) | 0 | `12.6`, `15.8`, `15.2` |
| `employed_total_n` | integer | `scale` | `printed_agg_rate` | Employed total (count) | 0 | `573534`, `403270`, `444767` |
| `employed_industry_n` | integer | `scale` | `printed_primary` | Employed industry (count) | 0 | `165568`, `135183`, `139824` |
| `unemployed_registered_n` | numeric | `scale` | `printed_primary` | Unemployed registered (count) | 36 | `43736`, `39285`, `40904` |
| `avg_annual_wage_leva` | integer | `scale` | `printed_agg_rate` | Avg annual wage (leva) | 0 | `3199`, `2762`, `2713` |
| `retail_trade_mln_leva` | numeric | `scale` | `printed_primary` | Retail trade (millions) (leva) | 0 | `3117.607`, `1736.310`, `1908.503` |
| `hospital_beds_n` | integer | `scale` | `printed_primary` | Hospital beds (harmonized bed-fund series) | 0 | `13429`, `6993`, `9048` |
| `physicians_per_10000` | numeric | `scale` | `printed_agg_rate` | Physicians per 10000 (numeric value) | 9 | `28`, `20`, `23` |
| `students_general_n` | integer | `scale` | `printed_primary` | Students general (count) | 0 | `162695`, `130007`, `149053` |
| `source_ref` | string | `nominal` | `structural_key` | Primary archival source citation (NSI ID, printed page & PDF page) | 0 | `NSI010004118_p448_pdf502;NSI010004`, `NSI010004248_p440_pdf501;NSI010004`, `NSI010004298_p406_pdf452;NSI010004` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 0 | `End-of-year permanent population (`, `End-of-year permanent population (`, `End-of-year permanent population (` |

### 25. `03_regions/tables/okruzi_01_28_okruzi_panel_1960_1986.csv` (196 rows × 25 columns)
- **Title:** PRB Regional Panel: 28 Okruzi Socioeconomic & Demographic Series (1960-1986)
- **SPSS file:** `03_regions/spss/okruzi_01_28_okruzi_panel_1960_1986.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1960`, `1965`, `1970` |
| `okrug_code` | string | `nominal` | `structural_key` | Standardized 28-Okrug administrative identifier code (1959-1987) | 0 | `SOF_C`, `BLG`, `BGS` |
| `okrug_bg` | string | `nominal` | `structural_key` | Okrug administrative name (Bulgarian archival) | 0 | `Гр. София`, `Благоевград`, `Бургас` |
| `okrug_en` | string | `nominal` | `structural_key` | Okrug administrative name (English UNGEGN 2012) | 0 | `Sofia City`, `Blagoevgrad`, `Burgas` |
| `area_km2` | numeric | `scale` | `printed_primary` | Administrative land area (sq. km) | 0 | `1038.1`, `6464.3`, `7326.4` |
| `pop_total` | integer | `scale` | `printed_agg_rate` | Population total (numeric value) | 0 | `766386`, `295152`, `366511` |
| `pop_urban` | integer | `scale` | `printed_primary` | Population urban (numeric value) | 0 | `692377`, `88049`, `146936` |
| `pop_rural` | integer | `scale` | `printed_primary` | Population rural (numeric value) | 0 | `74009`, `207103`, `219575` |
| `pop_density_per_km2` | numeric | `scale` | `printed_agg_rate` | Population density per (sq. km) | 0 | `738.3`, `45.7`, `50.0` |
| `marriages_per_1000` | numeric | `scale` | `printed_agg_rate` | Marriages per 1000 (numeric value) | 0 | `8.2`, `9.2`, `8.9` |
| `birth_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | Birth rate per 1000 (numeric value) | 0 | `13.4`, `25.3`, `19.4` |
| `death_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | Death rate per 1000 (numeric value) | 0 | `6.3`, `6.7`, `7.9` |
| `natural_increase_per_1000` | numeric | `scale` | `printed_agg_rate` | Natural increase per 1000 (numeric value) | 0 | `7.1`, `18.6`, `11.5` |
| `infant_mortality_per_1000` | numeric | `scale` | `printed_agg_rate` | Infant mortality per 1000 (numeric value) | 0 | `31.2`, `39.9`, `51.9` |
| `workers_employees_total` | integer | `scale` | `printed_agg_rate` | Workers employees total (numeric value) | 0 | `323960`, `45632`, `77022` |
| `workers_employees_industry` | integer | `scale` | `printed_primary` | Workers employees industry (numeric value) | 0 | `141718`, `13666`, `29522` |
| `avg_annual_wage_leva` | integer | `scale` | `printed_agg_rate` | Avg annual wage (leva) | 0 | `999`, `883`, `967` |
| `retail_trade_mln_leva` | numeric | `scale` | `printed_primary` | Retail trade (millions) (leva) | 0 | `432.331`, `73.814`, `106.932` |
| `retail_trade_per_capita_leva` | integer | `scale` | `printed_agg_rate` | Retail trade per capita (leva) | 0 | `569`, `251`, `293` |
| `students_general_n` | integer | `scale` | `printed_primary` | Students general (count) | 0 | `123975`, `53014`, `59616` |
| `cinemas_n` | integer | `scale` | `printed_primary` | Cinemas (count) (numeric value) | 0 | `46`, `68`, `81` |
| `hospital_beds_n` | integer | `scale` | `printed_primary` | Hospital beds (harmonized bed-fund series) | 0 | `7025`, `1379`, `1698` |
| `pop_per_physician` | numeric | `scale` | `printed_agg_rate` | Inhabitants per physician (persons/physician) | 56 | `399`, `1134`, `909` |
| `source_ref` | string | `nominal` | `structural_key` | Primary archival source citation (NSI ID, printed page & PDF page) | 0 | `NSI010002762_p1_pdf015; NSI0100027`, `NSI010002762_p1_pdf015; NSI0100027`, `NSI010002762_p1_pdf015; NSI0100027` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 0 | `Harmonized to 28-Okrug boundaries `, `area_km2 per harmonized 1970 offic`, `area_km2 per harmonized 1970 offic` |

### 26. `03_regions/tables/region_crosswalk_1946_1991.csv` (28 rows × 16 columns)
- **Title:** PRB Administrative Boundary Crosswalk: 13 Okruzi -> 28 Okruzi -> 9 Oblasti (1946-1991)
- **SPSS file:** `03_regions/spss/region_crosswalk_1946_1991.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `okrug_code` | string | `nominal` | `structural_key` | Standardized 28-Okrug administrative identifier code (1959-1987) | 0 | `SOF_C`, `BLG`, `BGS` |
| `okrug_bg` | string | `nominal` | `structural_key` | Okrug administrative name (Bulgarian archival) | 0 | `Гр. София`, `Благоевград`, `Бургас` |
| `okrug_en` | string | `nominal` | `structural_key` | Okrug administrative name (English UNGEGN 2012) | 0 | `Sofia City`, `Blagoevgrad`, `Burgas` |
| `area_km2` | numeric | `scale` | `printed_primary` | Administrative land area (sq. km) | 0 | `1310.8`, `6484.2`, `7701.6` |
| `pop_1985_end` | integer | `scale` | `printed_primary` | Population 1985 end (count/value) | 0 | `1199405`, `346266`, `449314` |
| `pop_1986_end` | integer | `scale` | `printed_primary` | Population 1986 end (count/value) | 0 | `1203553`, `349546`, `450516` |
| `oblast_code_1987` | string | `nominal` | `structural_key` | Target 1987 Oblast administrative identifier code | 0 | `OBL_SOF_C`, `OBL_SOF`, `OBL_BGS` |
| `oblast_bg_1987` | string | `nominal` | `structural_key` | Target 1987 Oblast name (Bulgarian archival) | 0 | `Гр. София`, `Софийска`, `Бургаска` |
| `oblast_en_1987` | string | `nominal` | `structural_key` | Target 1987 Oblast name (English UNGEGN 2012) | 0 | `Sofia City`, `Sofia Oblast`, `Burgas Oblast` |
| `oblast_area_km2_1987` | numeric | `scale` | `printed_primary` | Oblast area (sq. km) 1987 | 0 | `1310.8`, `18978.5`, `14656.7` |
| `oblast_pop_1987_end` | integer | `scale` | `printed_primary` | Oblast population 1987 end (count/value) | 0 | `1209562`, `1017214`, `873905` |
| `mapping_type` | string | `nominal` | `structural_key` | 1987 boundary nesting type (exact_1to1_nesting vs split_minor) | 0 | `exact_1to1_nesting`, `split_minor` |
| `pre1959_okrug_bg` | string | `nominal` | `structural_key` | Pre1959 okrug (Bulgarian archival) | 0 | `София - града`, `Благоевград`, `Бургас` |
| `pre1959_okrug_en` | string | `nominal` | `structural_key` | Pre1959 okrug (English UNGEGN) | 0 | `Sofia City`, `Blagoevgrad`, `Burgas` |
| `source_ref` | string | `nominal` | `structural_key` | Primary archival source citation (NSI ID, printed page & PDF page) | 0 | `NSI010004058_p458_pdf516; NSI01000` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 0 | `Exact 1-to-1 nesting into Sofia Ci`, `Exact 1-to-1 nesting into Sofia Ob`, `Exact 1-to-1 nesting into Burgas O` |

### 27. `04_international/tables/intl_01_cmea_oecd_macro_living_standards_1960_1990.csv` (240 rows × 23 columns)
- **Title:** International Comparative Review: CMEA & OECD Output, Energy & Nutrition (1960-1990)
- **SPSS file:** `04_international/spss/intl_01_cmea_oecd_macro_living_standards_1960_1990.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `country_code_iso3` | string | `nominal` | `structural_key` | Standardized ISO-3 / historical country code (SUN, DDR, CSK, YUG, FRG) | 0 | `BGR`, `SUN`, `DDR` |
| `country_bg` | string | `nominal` | `structural_key` | Country name in original Bulgarian archival spelling | 0 | `България`, `СССР`, `ГДР` |
| `country_en` | string | `nominal` | `structural_key` | Country name in standardized English | 0 | `Bulgaria`, `USSR`, `East Germany (GDR)` |
| `bloc` | string | `nominal` | `structural_key` | Cold War geopolitical bloc classification (CMEA / OECD_West / Non_Aligned_Socialist / Other) | 0 | `CMEA`, `Non_Aligned_Socialist`, `OECD_West` |
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1960`, `1970`, `1975` |
| `population_mid_ths` | integer | `scale` | `printed_primary` | Population mid (thousands) | 0 | `7870`, `8490`, `8720` |
| `industrial_output_idx_1980` | numeric | `scale` | `printed_primary` | Industrial output index 1980 | 101 | `100`, `124`, `141` |
| `electricity_mln_kwh` | numeric | `scale` | `printed_primary` | Total electricity generation (million kWh) | 3 | `4657`, `19513`, `25235` |
| `electricity_per_capita_kwh` | numeric | `scale` | `printed_agg_rate` | Electricity per capita (kWh) | 3 | `592`, `2298`, `2894` |
| `steel_ths_t` | numeric | `scale` | `printed_primary` | Steel (thousands) (metric tonnes) | 49 | `253`, `1800`, `2265` |
| `steel_per_capita_kg` | numeric | `scale` | `printed_agg_rate` | Steel per capita (kg) | 49 | `32`, `212`, `260` |
| `cement_ths_t` | numeric | `scale` | `printed_primary` | Cement output (thousand metric tonnes) (thousand tonnes) | 4 | `1586`, `3668`, `4358` |
| `wheat_yield_kg_ha` | numeric | `scale` | `printed_primary` | Wheat yield (kg per hectare) (kg/ha) | 90 | `3290`, `3970`, `2870` |
| `meat_ths_t` | numeric | `scale` | `printed_primary` | Meat (thousands) (metric tonnes) | 60 | `553`, `651`, `723` |
| `meat_per_capita_kg` | numeric | `scale` | `printed_agg_rate` | Meat per capita (kg) | 60 | `63.4`, `73.5`, `80.7` |
| `milk_ths_t` | numeric | `scale` | `printed_primary` | Milk (thousands) (metric tonnes) | 73 | `1805`, `2217`, `2537` |
| `milk_per_capita_kg` | numeric | `scale` | `printed_agg_rate` | Milk per capita (kg) | 73 | `207.0`, `250.2`, `283.1` |
| `imports_mln_usd` | numeric | `scale` | `printed_primary` | Imports (millions) usd | 64 | `1831`, `5398`, `9631` |
| `exports_mln_usd` | numeric | `scale` | `printed_primary` | Exports (millions) usd | 64 | `2004`, `4682`, `10351` |
| `calories_per_capita_day` | numeric | `scale` | `printed_agg_rate` | Calories per capita day (numeric value) | 152 | `3630`, `3634`, `3683` |
| `animal_calories_per_capita_day` | numeric | `scale` | `printed_agg_rate` | Animal calories per capita day (numeric value) | 152 | `759`, `857`, `909` |
| `source_ref` | string | `nominal` | `structural_key` | Primary archival source citation (NSI ID, printed page & PDF page) | 0 | `NSI010003535_p595_pdf652; NSI01000`, `NSI010003535_p595_pdf652; NSI01000`, `NSI010003535_p595_pdf652; NSI01000` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 0 | `Secondary UN/FAO/CMEA compilation `, `Secondary UN/FAO/CMEA compilation `, `Secondary UN/FAO/CMEA compilation ` |

### 28. `04_international/tables/intl_02_world_vital_stats_comparative_1960_1990.csv` (396 rows × 17 columns)
- **Title:** International Comparative Review: World Vital Statistics & Life Expectancy (1960-1990)
- **SPSS file:** `04_international/spss/intl_02_world_vital_stats_comparative_1960_1990.sav`

| Column | Type | Measure | Origin | Description | Missing | Examples |
|---|---|---|---|---|---:|---|
| `country_code_iso3` | string | `nominal` | `structural_key` | Standardized ISO-3 / historical country code (SUN, DDR, CSK, YUG, FRG) | 0 | `AUS`, `AUT`, `ALB` |
| `country_bg` | string | `nominal` | `structural_key` | Country name in original Bulgarian archival spelling | 0 | `Австралия`, `Австрия`, `Албания` |
| `country_en` | string | `nominal` | `structural_key` | Country name in standardized English | 0 | `Australia`, `Austria`, `Albania` |
| `bloc` | string | `nominal` | `structural_key` | Cold War geopolitical bloc classification (CMEA / OECD_West / Non_Aligned_Socialist / Other) | 0 | `OECD_West`, `Non_Aligned_Socialist`, `CMEA` |
| `year` | integer | `scale` | `structural_key` | Calendar year (1943-1991) (calendar year) | 0 | `1960`, `1965`, `1970` |
| `pop_mid_ths` | numeric | `scale` | `printed_primary` | Population mid (thousands) | 9 | `10280`, `11390`, `12510` |
| `birth_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | Birth rate per 1000 (numeric value) | 16 | `22.4`, `19.7`, `20.6` |
| `death_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | Death rate per 1000 (numeric value) | 17 | `8.6`, `8.8`, `9.0` |
| `natural_increase_per_1000` | numeric | `scale` | `printed_agg_rate` | Natural increase per 1000 (numeric value) | 22 | `13.8`, `10.9`, `11.6` |
| `infant_mortality_per_1000` | numeric | `scale` | `printed_agg_rate` | Infant mortality per 1000 (numeric value) | 70 | `20.2`, `18.5`, `17.9` |
| `marriage_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | Marriage rate per 1000 (numeric value) | 93 | `7.3`, `8.3`, `9.3` |
| `divorce_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | Divorce rate per 1000 (numeric value) | 145 | `0.65`, `0.75`, `0.98` |
| `life_exp_period` | string | `nominal` | `structural_key` | Reference period for reported life expectancy | 258 | `1960-62`, `1965-67`, `1987` |
| `life_exp_male` | numeric | `scale` | `printed_primary` | Life exp male (numeric value) | 258 | `67.92`, `67.63`, `73.03` |
| `life_exp_female` | numeric | `scale` | `printed_primary` | Life exp female (numeric value) | 258 | `74.18`, `74.15`, `79.46` |
| `source_ref` | string | `nominal` | `structural_key` | Primary archival source citation (NSI ID, printed page & PDF page) | 0 | `NSI010003535_p595_pdf652; NSI01000`, `NSI010003535_p595_pdf652; NSI01000`, `NSI010004437_p372_pdf404; NSI01000` |
| `source_note` | string | `nominal` | `structural_key` | Archival footnote, scope caveat, or documented print quirk | 0 | `Secondary UN Demographic Yearbook `, `Secondary UN Demographic Yearbook `, `Secondary UN Demographic Yearbook ` |
