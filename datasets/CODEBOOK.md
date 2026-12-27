# Codebook & Complete Variable Dictionary (DOI #3: People's Republic of Bulgaria, 1943–1991, `v0.9.1-alpha`)

> **ALPHA PRE-RELEASE NOTICE (`v0.9.1-alpha` — AI-ASSISTED / UNAUDITED):** All `28` primary CSVs were visually transcribed (`0%` raw OCR for numeric cells) from `83` NSI Digital Library volumes and passed deterministic arithmetic/structural verification (`verify_all.py`, `2,408` checks, `0` errors) plus automated cross-artifact integrity checks (`audit_integrity.py`, `1,854` checks, `0` errors) and a `100%` visual footnote audit across all `583/583` unique cited PDF pages (documented in `METHODOLOGY_EN.md` and `METHODOLOGY_BG.md`). However, per-table prose and variable descriptions were drafted with AI assistance, and the curator's independent stratified blind visual audit (`n = 150` / DOI [`450` pooled], `seed = 2026`, Clopper–Pearson 95% CI) and manual line-by-line rewrite have **not yet been completed** ahead of the frozen `v1.0.0` release.

## Variable Provenance Taxonomy (`Origin` Column)

Every variable documented below carries an explicit `Origin` classification so zero derivations or curator-constructed helper keys are ever implicit:

| `Origin` Tag | Definition | Verification Method |
| :--- | :--- | :--- |
| `printed_primary` | Raw count, amount, wage, yield, or primary measure transcribed verbatim from the printed NSI scan (printed dash `—` → `0`). | Stratified blind visual audit (`sample_blind_audit.py`) + `verify_all.py` |
| `printed_agg_rate` | Printed NSI total, subtotal, difference, average, percentage, or vital rate copied verbatim from the source scan. | 100% deterministic arithmetic checks in `verify_all.py` (Tier 2 visual fallback only for rate-only tables) |
| `curator_derived` | Deterministic analytical variable computed by the curator from primary columns (e.g., `*_calc`, `trade_balance_*`, `enp_*`); never overwrites a printed NSI value. | Formula documented explicitly + verified in `verify_all.py` |
| `structural_key` | Curator-constructed or source-identifying key, flag, date/period plotting key (e.g., exact midpoint `period_midyear = (start + end) / 2`, `year_end`, `lower_leva`/`upper_leva`), or metadata citation. | Enforced by `audit_integrity.py` & documented with explicit rules |

## Diplomatic Codebook Standard & 4-Class Derivation Policy (D1–D4)

Every variable across all primary CSVs is governed by two strict archival standards enforced by `datasets/audit_integrity.py` and generated deterministically from [`codebook_master.csv`](codebook_master.csv) via [`build_codebooks.py`](build_codebooks.py):

1. **Zero-Semantic-Imputation Rule:** Variable names (`snake_case`) and `Literal EN Label` strings translate the verbatim Bulgarian (`Verbatim BG Header`) and French (`Verbatim FR Header`) printed column headers without injecting modern economic/sociological glosses or editorial operational definitions. The `Official Source Definition` field records a definition **only** where explicitly printed in the NSI volume preface, table header, or footnote (`—` otherwise).
2. **4-Class Exhaustive Derivation Policy (D1–D4):** No variable is derived ad hoc. Every `curator_derived` column belongs strictly to one of four explicit classes, carries its exact formula in [`codebook_master.csv`](codebook_master.csv) and its standalone per-table codebook (`codebooks/<layer>/<table_stem>_codebook.md`), never overwrites a printed NSI value, and is **100% excluded** from `datasets/audit/sample_blind_audit.py`:
   - **Class D1 — Exact Archival Margin Reconstruction (`A + B` or `Total − Subset`):** Reconstructs an unprinted exhaustive complement or sub-sector sum solely from printed cells on the same scan (e.g., `literate_female = total − male`, `urban = kingdom − rural`, `hospital_beds + sanatoria_beds`).
   - **Class D2 — Denominator-Safe Comparative Rate, Ratio, Share, or Index:** Computes standardized rates, shares, trade balances, or ratios from printed numerators and matching-scope denominators (never dividing WWII-territories counts `flag_includes_wwii_territories = 1` by pre-WWII `flag = 0` population).
   - **Class D3 — Diplomatic Verification Counterpart (`*_calc`):** Paired beside a printed NSI total, percentage, or index when authentic printer typos or rounding differences exist, preserving the original printed value verbatim.
   - **Class D4 — Analytical Typology, Multi-Period Bridge, or Denominator Join:** Explicit scholarly harmonizations across changing historical classifications (e.g., `party_family`, `wheat_primary_kgha`, `useful_area_m2` 1956 bridge, or joined mid-year population denominators).

## Conventions & Missing-Value Rules
- **Missing / Unavailable / Not Applicable (`...`, `.`, blank in NSI print):** Stored strictly as empty string `""` in CSV, system-missing in SPSS `.sav`, and true blank `None` in Excel `.xlsx`.
- **True Zero (`—` or `-` in a printed NSI count cell):** Stored strictly as numeric `0`.
- **Currency Regimes (`flag_currency_regime`):** `1` = pre-May 1952 lev (`1943–1951`), `2` = May 1952 reform lev (`1952–1961`), `3` = Jan 1962 10:1 redenominated lev (`1962–1991`). Retrospective NSI tables in post-1962 yearbooks generally scale historical monetary series to post-1962 leva; check each table's `source_note` before comparing nominal values across 1952, 1962, or the 1991 price-liberalization shock.
- **Accounting Regimes (`flag_accounting_regime`):** PRB macroeconomic series follow the Material Product System (MPS: Gross Social Product & Net Material Product) for `1948–1991`, bridged to the UN System of National Accounts (SNA GDP) for `1980–1991` in `macro_01_nmp_gdp_accumulation_1948_1991.csv`.
- **Transliteration:** All `*_en` columns follow the Bulgarian Law on Transliteration (2009) / UNGEGN Resolution X/6 (2012) / BGN-PCGN (2013) Streamlined System; original Bulgarian Cyrillic is preserved verbatim in `*_bg`.
- **No Double-Count Total Rows in Regional Panels:** `okruzi_01_28_okruzi_panel_1960_1986.csv` (28 Okruzi) and `oblasti_01_9_oblasti_panel_1987_1991.csv` (9 Oblasti) contain **only** individual regions (zero national total rows mixed in). In `census_01` and `housing_01`/`sociology_01`/`households_01`, always filter by `panel_section`, `universe_scope`, `residence`, and `item_level` before summing.

---

## Complete 1:1 Per-Table Variable Dictionary (All 28 Primary CSVs)

*(Generated deterministically from [`codebook_master.csv`](codebook_master.csv) via [`build_codebooks.py`](build_codebooks.py). Every table also has a standalone diplomatic codebook under `datasets/codebooks/<layer>/<table_stem>_codebook.md` with full source-page locations and D1–D4 derivation formulas. Zero auto-generated placeholder stubs.)*

### 1. `datasets/01_national_time_series/prb_master_panel_1943_1991.csv` (`49` rows × `127` columns)
- **Standalone Codebook:** [`prb_master_panel_1943_1991_codebook.md`](codebooks/01_national_time_series/prb_master_panel_1943_1991_codebook.md) | **BG Title:** Обобщен национален панел на НР България (1943–1991) | **FR Title:** Panel national synthétique de la RP de Bulgarie (1943–1991)

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Години | — | Year | — | 0 | `1943`, `1944`, `1945` |
| `flag_currency_regime` | string | `nominal` | `structural_key` | [not in printed source — currency reform flag] | — | Currency regime flag (pre-1962 vs post-1962 lev) | — | 0 | `pre_1952_old_lev`, `1952_1961_reform_lev`, `1962_1991_new_lev` |
| `flag_accounting_regime` | string | `nominal` | `structural_key` | — | — | Accounting regime flag (MPS NMP vs SNA GDP) | — | 0 | `pre_mps_transition`, `mps_nmp`, `mps_nmp_plus_sna_gdp_bridge` |
| `pop_end_total` | integer | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 p.33] | — | Year-end population, total | — | 0 | `6856000`, `6913300`, `6971100` |
| `pop_end_urban` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1990 p.33] | — | Year-end population, urban | — | 0 | `1634100`, `1665500`, `1702500` |
| `pop_end_rural` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1990 p.33] | — | Year-end population, rural | — | 0 | `5221900`, `5247800`, `5268600` |
| `urban_share_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 p.33] | — | Urban population share, percent | — | 0 | `23.8`, `24.1`, `24.4` |
| `marriages` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1990 pp.35-36] | — | Marriages | — | 0 | `68687`, `63050`, `82826` |
| `live_births` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1990 pp.35-36] | — | Live births | — | 0 | `148840`, `151013`, `166960` |
| `deaths` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1990 pp.35-36] | — | Deaths | — | 0 | `88386`, `94082`, `103591` |
| `natural_increase` | integer | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 pp.35-36] | — | Natural increase | — | 0 | `60454`, `56931`, `63369` |
| `divorces` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1990 pp.35-36] | — | Divorces | — | 18 | `1726`, `1545`, `2817` |
| `birth_rate_per1000` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 pp.35-36] | — | Birth rate, per 1,000 population | — | 0 | `21.8`, `21.9`, `24.0` |
| `death_rate_per1000` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 pp.35-36] | — | Death rate, per 1,000 population | — | 0 | `12.9`, `13.6`, `14.9` |
| `nat_increase_rate_per1000` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 pp.35-36] | — | Natural increase rate, per 1,000 population | — | 0 | `8.9`, `8.3`, `9.1` |
| `imr_per1000_live_births` | numeric | `scale` | `printed_agg_rate` | 14. Умирания на деца на възраст до 1 година (детска смъртност) — Общо — на 1 000 живородени [p.46] | — | Deaths of children under 1 year of age, per 1,000 live births | — | 0 | `130.0`, `120.6`, `144.5` |
| `divorce_rate_per1000` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 pp.35-36] | — | Divorce rate, per 1,000 population | — | 20 | `0.93`, `0.90`, `1.08` |
| `tfr` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Total fertility rate | — | 12 | `2.97`, `2.35`, `2.26` |
| `nrr` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Net reproduction rate | — | 12 | `1.11312`, `1.02399`, `0.99171` |
| `gsp_curr_mln_leva` | numeric | `scale` | `printed_agg_rate` | — | — | Global social product at current prices (million leva) | — | 9 | `2431.0`, `3124.4`, `4945.2` |
| `nmp_curr_mln_leva` | numeric | `scale` | `printed_agg_rate` | — | — | Net material product (national income) at current prices (million leva) | — | 9 | `1576.9`, `1876.6`, `2580.6` |
| `nmp_pc_curr_leva` | integer | `scale` | `printed_agg_rate` | — | — | Net material product per capita at current prices (leva) | — | 41 | `2314`, `2840`, `2998` |
| `nmp_real_idx_1939` | numeric | `scale` | `printed_agg_rate` | — | — | Net material product real volume index (1939 = 100) | — | 19 | `101.3`, `100`, `139.7` |
| `nmp_share_industry_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of industry in national income (%) | — | 9 | `23`, `33`, `29` |
| `nmp_share_agriculture_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of agriculture in national income (%) | — | 9 | `58`, `45`, `39` |
| `nmp_use_consumption_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of consumption fund in used national income (%) | — | 9 | `76.2`, `69.7`, `79.7` |
| `nmp_use_accumulation_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of accumulation fund in used national income (%) | — | 9 | `23.8`, `30.3`, `20.3` |
| `gdp_curr_mln_leva` | numeric | `scale` | `printed_agg_rate` | — | — | Gross domestic product at current prices (million leva) | — | 46 | `39579.2`, `45389.8`, `131058.0` |
| `gdp_pc_curr_leva` | integer | `scale` | `printed_agg_rate` | — | — | Gross domestic product per capita at current prices (leva) | — | 42 | `2910`, `3638`, `4072` |
| `gdp_real_growth_prev_yr_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Gross domestic product real change over previous year (%) | — | 47 | `-9.1`, `-11.7` |
| `capital_investments_mln_leva` | numeric | `scale` | `printed_primary` | — | — | Capital investments (million leva) | — | 6 | `365.2`, `371.2`, `464.3` |
| `ind_gross_output_idx_1939` | integer | `scale` | `printed_agg_rate` | 3. Обща продукция на цялата промишленост — Индекси при база 1939 г. = 100 — Общо [p.93] | — | Gross output of all industry, index (base 1939 = 100), total | — | 38 | `203`, `268`, `309` |
| `ind_group_a_means_prod_pct` | numeric | `scale` | `printed_agg_rate` | Относително тегло — Средства за производство (група „А“) [p.93] | — | Relative share in gross industrial output: means of production (Group A), percent | — | 19 | `36.7`, `37.0`, `38.2` |
| `ind_group_b_consumer_goods_pct` | numeric | `scale` | `printed_agg_rate` | Относително тегло — Предмети за потребление (група „Б“) [p.93] | — | Relative share in gross industrial output: consumer goods (Group B), percent | — | 19 | `63.3`, `63.0`, `61.8` |
| `electricity_mln_kwh` | integer | `scale` | `printed_primary` | Производство на електроенергия (млн. квч) [p.96] | — | Production of electric power, million kWh | — | 10 | `550`, `657`, `797` |
| `coal_extracted_ths_t` | integer | `scale` | `printed_primary` | Каменни въглища (изкопани) (хил. т) [p.96] | — | Coal (mined/extracted), thousand tons | — | 10 | `4266`, `5232`, `5928` |
| `steel_ths_t` | numeric | `scale` | `printed_primary` | Стомана (тона) [p.96] | — | Steel (printed in tons; scaled /1000 to thousand tons) | — | 10 | `5.0`, `5.8`, `5.1` |
| `cement_ths_t` | integer | `scale` | `printed_primary` | Цимент (марка над 200)... [p.97 bottom cutoff] | — | Cement, thousand tons | — | 10 | `378`, `491`, `602` |
| `cotton_fabrics_mln_m` | numeric | `scale` | `printed_primary` | Памучни тъкани (хил. м) [p.98] | — | Cotton fabrics (printed in thousand meters; scaled /1000 to million meters) | — | 10 | `58.3`, `65.8`, `83.1` |
| `sugar_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops; continuation of Table 8] | — | Sugar, thousand tons | — | 17 | `60.6`, `65.4`, `36.9` |
| `tobacco_products_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops; continuation of Table 8] | — | Tobacco products, thousand tons | — | 10 | `7.3`, `9.2`, `10.0` |
| `tkzs_count` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Number of TKZS (collective farms) | — | 41 | `2747`, `2744`, `2723` |
| `tkzs_collectivization_degree_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Degree of collectivization in TKZS, percent | — | 41 | `60.5`, `61.1`, `61.3` |
| `socialist_sector_arable_land_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Socialist sector share of arable land, percent | — | 21 | `52.5`, `53.8`, `55.0` |
| `personal_private_plots_arable_land_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Personal and private farms share of arable land, percent | — | 23 | `47.5`, `46.2`, `45.0` |
| `arable_land_ths_ha` | numeric | `scale` | `printed_agg_rate` | Обработваема земя — всичко (Хиляди декари) [p.168] | — | Arable land, total (printed in thousand decares; scaled /10 to thousand hectares) | — | 16 | `4689.8`, `4694.1`, `4859.9` |
| `wheat_prod_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops; SG_1960 p.185] | — | Wheat production, thousand tons | — | 10 | `1688.5`, `814.3`, `1757.1` |
| `wheat_yield_kg_ha` | integer | `scale` | `printed_agg_rate` | Всички категории стопанства — Пшеница¹) (Килограми от декар) [p.181] | — | Average wheat yield, all farm categories (printed in kg per decare; scaled x10 to kg per hectare) | — | 10 | `1155`, `642`, `1209` |
| `maize_prod_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops; SG_1960 p.185] | — | Maize production, thousand tons | — | 10 | `802.4`, `688.5`, `654.1` |
| `cattle_ths` | integer | `scale` | `printed_primary` | [not on inspected crops; SG_1960 p.189] | — | Cattle, thousands | — | 11 | `1783`, `1664`, `1625` |
| `tractors_physical_n` | integer | `scale` | `printed_primary` | [not on inspected crops; Table 17 starts at bottom of p.164] | — | Tractors (physical units), number | — | 18 | `5231`, `6630`, `8292` |
| `trade_turnover_mln_valuta_leva` | numeric | `scale` | `printed_agg_rate` | Общо — стойност (1000 лв.) | Total — valeur (1000 lv.) | Total trade turnover value (million leva / valuta leva) | — | 10 | `17834.989`, `18052.081`, `32456.019` |
| `exports_mln_valuta_leva` | numeric | `scale` | `printed_primary` | Износ — стойност (1000 лв.) | Exportation — valeur (1000 lv.) | Exports value (million leva / valuta leva) | — | 10 | `11356.702`, `12232.444`, `14941.736` |
| `imports_mln_valuta_leva` | numeric | `scale` | `printed_primary` | Внос — стойност (1000 лв.) | Importation — valeur (1000 lv.) | Imports value (million leva / valuta leva) | — | 10 | `6478.287`, `5819.637`, `17514.283` |
| `trade_balance_mln_valuta_leva` | numeric | `scale` | `curator_derived` | Превес (1000 лв.) | Balance du commerce (1000 lv.) | Balance of trade (million leva / valuta leva) [D2: exports_mln_valuta_leva - imports_mln_valuta_leva] | — | 10 | `4878.415`, `6412.807`, `-2572.547` |
| `share_socialist_bloc_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of socialist countries in total trade turnover (%) | — | 29 | `89.5`, `84.7`, `84.5` |
| `share_cmea_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of CMEA member countries in total trade turnover (%) | — | 23 | `81.9`, `81.0`, `74.9` |
| `share_ussr_pct` | numeric | `scale` | `printed_agg_rate` | Износ / Внос по държави: СССР — % от стойността | Exportations / Importations par pays: URSS — % de la valeur | Share of USSR in total trade turnover (%) | — | 20 | `0.6`, `90.1`, `74.6` |
| `share_developed_capitalist_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of developed capitalist countries in total trade turnover (%) | — | 33 | `12.2`, `13.2`, `19.1` |
| `share_developing_countries_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of developing countries in total trade turnover (%) | — | 33 | `3.1`, `2.9`, `4.1` |
| `employed_total_ths` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1980 pp.12-13] | — | Total employed persons, thousands | — | 40 | `4363.943`, `4459.484`, `4459.53` |
| `material_sphere_share_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Share employed in material production sphere, percent | — | 9 | `95.7`, `95.0`, `93.6` |
| `workers_employees_total_ths` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1970 p.66] | — | Workers and employees, total, thousands | — | 9 | `629`, `806`, `1016` |
| `female_workers_employees_total_pct` | numeric | `scale` | `printed_agg_rate` | Относително тегло на жените от общия брой на работниците и служещите: Общо (Проценти) | — | Relative share of women in total number of workers and employees: total (%) | — | 12 | `27.4`, `25.8`, `27.7` |
| `female_workers_employees_industry_pct` | numeric | `scale` | `printed_agg_rate` | Относително тегло на жените от общия брой на работниците и служещите: Промишленост (Проценти) | — | Relative share of women in total number of workers and employees: industry (%) | — | 17 | `27.8`, `30.3`, `32.8` |
| `emp_industry_persons` | integer | `scale` | `printed_primary` | [not on inspected crops; branch row on p.408 is Промишленост] | — | Workers and employees in industry, persons | — | 27 | `263172`, `359089`, `401659` |
| `emp_agriculture_persons` | integer | `scale` | `printed_primary` | [not on inspected crops; branch row on p.408 is Селско стопанство] | — | Workers and employees in agriculture, persons | — | 27 | `29985`, `37118`, `62853` |
| `avg_annual_wage_total_leva` | numeric | `scale` | `printed_agg_rate` | 4. Средна годишна заплата на работниците и служещите по отрасли — Левове — Работници и служещи — Общо [p.408] | — | Average annual wage of workers and employees, total, leva | — | 18 | `485`, `547`, `646` |
| `wage_industry_leva` | integer | `scale` | `printed_agg_rate` | 4. Средна годишна заплата на работниците и служещите по отрасли — Левове — Промишленост [p.408] | — | Average annual wage of workers and employees in industry, leva | — | 21 | `457`, `542`, `663` |
| `wage_agriculture_leva` | integer | `scale` | `printed_agg_rate` | 4. Средна годишна заплата на работниците и служещите по отрасли — Левове — Селско стопанство¹) [p.408] | — | Average annual wage of workers and employees in agriculture, leva | — | 21 | `383`, `424`, `472` |
| `real_wage_idx_1952` | integer | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Real wage index (base 1952 = 100) | — | 41 | `100`, `112`, `132` |
| `unemployed_registered_end_yr` | integer | `scale` | `printed_primary` | [not on inspected crops; 1990-1991 SG editions] | — | Registered unemployed at year-end, persons | — | 47 | `65079`, `419123` |
| `unemployment_rate_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; 1990-1991 SG editions] | — | Registered unemployment rate, percent | — | 47 | `1.56`, `10.52` |
| `total_pensions_ths` | integer | `scale` | `printed_agg_rate` | Пенсии (хиляди броя): Общо | — | Pensions: total (thousands) | — | 5 | `763`, `779`, `795` |
| `total_pension_expenditure_mln_leva` | numeric | `scale` | `printed_agg_rate` | Изплатени пенсии — милиони лева: Общо | — | Paid pensions: total (million leva) | — | 5 | `45.3`, `54.2`, `63.2` |
| `avg_annual_pension_leva` | integer | `scale` | `printed_agg_rate` | Изплатени пенсии, брой и среден годишен размер на пенсиите | — | Average annual amount of pensions (leva) | — | 10 | `59`, `85`, `98` |
| `real_income_pc_idx_1952` | integer | `scale` | `printed_agg_rate` | — | — | Real income per capita index (1952 = 100) | — | 13 | `100`, `122`, `124` |
| `cons_meat_kg` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of meat (kg) | — | 13 | `21.3`, `26.6`, `27.5` |
| `cons_milk_liters` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of milk (liters) | — | 13 | `80.2`, `81.0`, `84.9` |
| `cons_eggs_n` | integer | `scale` | `printed_agg_rate` | — | — | Per capita consumption of eggs (number) | — | 11 | `68`, `67`, `69` |
| `cons_sugar_kg` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of sugar (kg) | — | 13 | `6.5`, `11.6`, `14.2` |
| `cons_bread_flour_kg` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of bread and flour (kg) | — | 27 | `264.0`, `257.0`, `261.4` |
| `durables_tvs_per100hh` | integer | `scale` | `printed_agg_rate` | — | — | Televisions per 100 households | — | 33 | `8`, `42`, `66` |
| `durables_washers_per100hh` | integer | `scale` | `printed_agg_rate` | — | — | Washing machines per 100 households | — | 33 | `23`, `50`, `59` |
| `durables_fridges_per100hh` | integer | `scale` | `printed_agg_rate` | — | — | Refrigerators per 100 households | — | 33 | `5`, `29`, `59` |
| `durables_cars_per100hh` | integer | `scale` | `printed_agg_rate` | — | — | Passenger cars per 100 households | — | 33 | `2`, `6`, `15` |
| `savings_deposits_ths_n` | integer | `scale` | `printed_primary` | — | — | Number of savings deposits (thousands) | — | 31 | `4353`, `4837`, `4427` |
| `savings_total_mln_leva` | numeric | `scale` | `printed_agg_rate` | — | — | Total savings deposits (million leva) | — | 22 | `166.5`, `174.6`, `190.8` |
| `kindergarten_children_n` | integer | `scale` | `printed_primary` | Деца — Общо [p.330] | — | Kindergarten children, total | — | 2 | `11334`, `19435`, `28961` |
| `general_students_n` | integer | `scale` | `printed_primary` | Общообразователни трудово-политехн. училища — учащи се [p.343] | — | General labor-polytechnic schools, students | — | 2 | `1052566`, `1090633`, `1075506` |
| `vocational_tech_students_n` | integer | `scale` | `printed_primary` | Професион.-техн. училища — учащи се [p.343] | — | Vocational-technical schools, students | — | 5 | `28018`, `32561`, `35724` |
| `technicum_art_students_n` | integer | `scale` | `printed_primary` | Техникуми и училища по изкуствата — учащи се [p.343] | — | Technicums and art schools, students | — | 5 | `21212`, `52768`, `61594` |
| `higher_edu_students_total` | integer | `scale` | `printed_primary` | Висши учебни заведения — учащи се [p.343] | — | Higher educational establishments, students | — | 3 | `26412`, `42540`, `46579` |
| `higher_edu_graduates_total` | integer | `scale` | `printed_agg_rate` | 29. Студенти, завършили курса на образованието във висшите учебни заведения — Общо¹) [p.341] | — | Students who completed higher education course, total | SG 1965 p.341 fn.1: 'Без завършилите в чужбина.' (Excluding graduates abroad.) | 5 | `1989`, `3350`, `6145` |
| `total_students_excl_kindergartens` | integer | `scale` | `printed_agg_rate` | Общо — учащи се [Table 3, p.343] | — | Total students (excluding kindergarten children) | — | 3 | `1130113`, `1187120`, `1181239` |
| `hospital_beds_n` | integer | `scale` | `printed_agg_rate` | Болнични заведения — Общо — легла [Table 1, p.354] | — | Hospital establishments, total, beds | — | 4 | `11232`, `18717`, `20926` |
| `total_beds_n` | integer | `scale` | `curator_derived` | [not printed as combined total on pp.354-355; sum of hospital_beds_n + sanatoria_beds_n] | — | Total hospital and sanatorium beds [D1: Exact sum of printed component columns (Total hospital and sanatorium beds)] | — | 4 | `13366`, `21073`, `24931` |
| `beds_per_10k_pop` | integer | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1963/later Table 2] | — | Hospital and sanatorium beds per 10,000 population | — | 21 | `19`, `29`, `35` |
| `physicians_n` | integer | `scale` | `printed_primary` | 8. Обслуженост на населението с лекари и зъболекари — Абсолютен брой — Лекари [p.357] | — | Physicians, absolute number | — | 5 | `3516`, `4670`, `4906` |
| `dentists_stomatologists_n` | integer | `scale` | `printed_primary` | 8. Обслуженост на населението с лекари и зъболекари — Абсолютен брой — Зъболекари и стоматолози [p.357] | — | Dentists and stomatologists, absolute number | — | 5 | `824`, `1150`, `1294` |
| `pop_per_physician` | integer | `scale` | `printed_agg_rate` | 8. Обслуженост на населението с лекари и зъболекари — Обслуженост на населението — Население на един лекар [p.357] | — | Population per physician | — | 7 | `1966`, `1520`, `1460` |
| `creches_beds_places_n` | integer | `scale` | `printed_agg_rate` | 4. Детски ясли в градовете и селата — Общо — легла [p.356] | — | Creches (nurseries), total, beds (printed 'легла' on p.356) | — | 11 | `3425`, `3708`, `5256` |
| `deaths_circulatory_cardiovascular` | integer | `scale` | `printed_primary` | [not on inspected crops; p.60 shows Болести [на органите на кръвообращението]] | — | Deaths from diseases of the circulatory system | — | 17 | `24687`, `25796`, `29190` |
| `deaths_neoplasms_cancer` | integer | `scale` | `printed_primary` | [not on inspected crops; p.58 shows Незлокачествени новообразувания...] | — | Deaths from neoplasms | — | 17 | `9244`, `10113`, `10652` |
| `deaths_suicides` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Deaths from suicide | — | 34 | `595`, `688`, `638` |
| `rate_circulatory_cardiovascular_per100k` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; later SG editions] | — | Mortality rate from circulatory diseases, per 100,000 population | — | 30 | `489.7`, `517.5`, `530.2` |
| `rate_neoplasms_cancer_per100k` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; later SG editions] | — | Mortality rate from neoplasms, per 100,000 population | — | 30 | `142.3`, `142.9`, `141.3` |
| `retail_trade_total_mln_leva` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Retail trade turnover, total, million leva | — | 9 | `1155.1`, `1227.3`, `1348.7` |
| `retail_trade_turnover_idx_1952` | numeric | `scale` | `printed_agg_rate` | Индекси на стокооборота от хранителните и нехранителните стоки в търговията на дребно — Общо — Години, приети за база: 1952 [p.336] | — | Index of retail trade commodity turnover, total (base 1952 = 100) | — | 24 | `100.0`, `114.0`, `141.4` |
| `rpi_state_coop_total_idx_1960` | numeric | `scale` | `printed_agg_rate` | ... В ДЪРЖАВНАТА И КООПЕРАТИВНАТА ТЪРГОВИЯ [base 1960] | — | Retail price index in state and cooperative trade, total (base 1960 = 100) | — | 13 | `141.4`, `132.1`, `117.0` |
| `rpi_prev_yr_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Retail price index, previous year = 100 (percent) | — | 10 | `93.2`, `88.6`, `94.2` |
| `rpi_coop_market_total_idx_1960` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Price index on cooperative markets, total (base 1960 = 100) | — | 12 | `106.4`, `99.7`, `95.7` |
| `cinemas_n` | integer | `scale` | `printed_primary` | Кина [Table 7, p.349] | — | Cinemas, number | — | 4 | `165`, `448`, `650` |
| `cinema_attendance_ths` | integer | `scale` | `printed_primary` | Посещения — хиляди [Table 7, p.349] | — | Cinema attendances, thousands | — | 4 | `14925`, `32047`, `33958` |
| `chitalishta_n` | integer | `scale` | `printed_primary` | Читалища [Table 10, p.350] | — | Chitalishta (community cultural centers), number | SG 1965 p.350 fn.1: 'Не са включени читалищата, които не са развивали дейност.' (Chitalishta that did not carry out activity are excluded.) | 4 | `2425`, `3978`, `3984` |
| `books_titles_n` | integer | `scale` | `printed_primary` | Книги — Брой¹) [Table 14, p.351] | — | Published books, number of titles/editions | — | 4 | `737`, `2322`, `1925` |
| `books_copies_ths` | integer | `scale` | `printed_primary` | Книги — Годишен тираж — хил. броя [Table 14, p.351] | — | Published books, annual print run, thousand copies | — | 4 | `4140`, `19893`, `15672` |
| `newspapers_annual_circ_ths` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation of Table 14 below p.351 cutoff] | — | Published newspapers, annual circulation, thousand copies | — | 5 | `122003`, `345905`, `310931` |
| `radio_subscribers_ths` | numeric | `scale` | `printed_primary` | [not on inspected crops] | — | Radio subscribers, thousands | — | 5 | `210.366`, `228.489`, `227.455` |
| `tv_subscribers_ths` | numeric | `scale` | `printed_primary` | [not on inspected crops] | — | Television subscribers, thousands | — | 7 | `0.000`, `2.573`, `31.061` |
| `crimes_convicted_total` | integer | `scale` | `printed_agg_rate` | Престъпления завършили с осъждане — общо [Table 2, p.16; equals с осъждане + с условно осъждане on p.14] | — | Crimes ending in conviction (including suspended sentences), total | — | 1 | `19211`, `36712`, `26761` |
| `persons_convicted_total` | integer | `scale` | `printed_agg_rate` | Обвиняеми лица — осъдени лица — общо [Table 1, p.14] | — | Convicted persons, total | — | 1 | `19335`, `43685`, `26623` |
| `convicted_per_100k_total_pop` | integer | `scale` | `printed_agg_rate` | Осъдени лица на 100000 жители [Table 1, p.14] | — | Convicted persons per 100,000 inhabitants | — | 1 | `281`, `629`, `380` |
| `persons_convicted_juveniles_14_17` | integer | `scale` | `printed_primary` | [not on inspected crops; later tables in KS_19] | — | Convicted persons, juveniles (ages 14–17) | — | 16 | `2165`, `2227`, `1708` |
| `crimes_against_republic` | integer | `scale` | `printed_primary` | [not on inspected crops; Table 3 chapter breakdown] | — | Crimes against the People's Republic, convicted | — | 23 | `281`, `224`, `266` |
| `prison_sentences` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Sentences of imprisonment | — | 17 | `19523`, `19895`, `19796` |
| `death_sentences` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Death sentences | — | 17 | `15`, `7`, `8` |

### 2. `datasets/01_national_time_series/tables/agriculture_01_collectivization_yields_1944_1991.csv` (`39` rows × `24` columns)
- **Standalone Codebook:** [`agriculture_01_collectivization_yields_1944_1991_codebook.md`](codebooks/01_national_time_series/agriculture_01_collectivization_yields_1944_1991_codebook.md) | **BG Title:** VIII. СЕЛСКО СТОПАНСТВО — 26. Стопанисвана селскостопанска земя по категории стопанства; 36. Средни добиви от зърнените култури по категории стопанства [и др.] | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Години | — | Year | — | 0 | `1948`, `1949`, `1950` |
| `tkzs_count` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Number of TKZS (collective farms) | — | 31 | `2747`, `2744`, `2723` |
| `tkzs_households_ths` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | TKZS member households, thousands | — | 31 | `553`, `569`, `591` |
| `tkzs_collectivization_degree_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Degree of collectivization in TKZS, percent | — | 31 | `60.5`, `61.1`, `61.3` |
| `tkzs_share_arable_land_pct` | numeric | `scale` | `curator_derived` | [not printed as % on SG_1960 p.168; computed from printed TKZS arable land / total arable land per source_note] | — | TKZS share of arable land, percent [D2: 100 * tkzs_arable_land_ths_ha / arable_land_ths_ha (for years not printed directly as % on SG 1960 p. 168)] | — | 22 | `3.8`, `10.3`, `11.8` |
| `socialist_sector_arable_land_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Socialist sector share of arable land, percent | — | 11 | `52.5`, `53.8`, `55.0` |
| `personal_private_plots_arable_land_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Personal and private farms share of arable land, percent | — | 13 | `47.5`, `46.2`, `45.0` |
| `arable_land_ths_ha` | numeric | `scale` | `printed_agg_rate` | Обработваема земя — всичко (Хиляди декари) [p.168] | — | Arable land, total (printed in thousand decares; scaled /10 to thousand hectares) | — | 6 | `4689.8`, `4694.1`, `4859.9` |
| `wheat_prod_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops; SG_1960 p.185] | — | Wheat production, thousand tons | — | 0 | `1688.5`, `814.3`, `1757.1` |
| `wheat_yield_kg_ha` | integer | `scale` | `printed_agg_rate` | Всички категории стопанства — Пшеница¹) (Килограми от декар) [p.181] | — | Average wheat yield, all farm categories (printed in kg per decare; scaled x10 to kg per hectare) | — | 0 | `1155`, `642`, `1209` |
| `maize_prod_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops; SG_1960 p.185] | — | Maize production, thousand tons | — | 0 | `802.4`, `688.5`, `654.1` |
| `maize_grain_yield_kg_ha` | integer | `scale` | `printed_agg_rate` | Всички категории стопанства — Царевица за зърно (Килограми от декар) [p.181] | — | Average maize for grain yield, all farm categories (printed in kg per decare; scaled x10 to kg per hectare) | — | 0 | `1118`, `898`, `865` |
| `sunflower_prod_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops; SG_1960 pp.185-187] | — | Sunflower production, thousand tons | — | 0 | `166.5`, `131.9`, `161.9` |
| `tobacco_oriental_prod_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops; SG_1960 pp.185-187] | — | Oriental tobacco production, thousand tons | — | 0 | `27.8`, `45.4`, `40.3` |
| `tomatoes_prod_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops; SG_1960 pp.185-187] | — | Tomatoes production, thousand tons | — | 0 | `95.1`, `95.7`, `95.5` |
| `cattle_ths` | integer | `scale` | `printed_primary` | [not on inspected crops; SG_1960 p.189] | — | Cattle, thousands | — | 1 | `1783`, `1664`, `1625` |
| `pigs_ths` | integer | `scale` | `printed_primary` | [not on inspected crops; SG_1960 p.189] | — | Pigs, thousands | — | 1 | `1078`, `818`, `1058` |
| `sheep_ths` | integer | `scale` | `printed_primary` | [not on inspected crops; SG_1960 p.189] | — | Sheep, thousands | — | 1 | `9266`, `7820`, `7569` |
| `tractors_physical_n` | integer | `scale` | `printed_primary` | [not on inspected crops; Table 17 starts at bottom of p.164] | — | Tractors (physical units), number | — | 8 | `5231`, `6630`, `8292` |
| `tractors_15hp_units_n` | integer | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Tractors in 15-hp equivalent units, number | — | 7 | `7494`, `8657`, `11318` |
| `chem_fertilizers_active_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops] | — | Chemical fertilizers in active substance, thousand tons | — | 12 | `4.564`, `19.943`, `35.427` |
| `source_nsi_id` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | NSI digital archive identifier | — | 0 | `NSI010001934;NSI010002657`, `NSI010001934`, `NSI010004298;NSI010002657;NS...` |
| `source_pages` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | Source page numbers | — | 0 | `SG_1960:164,167-168,181,185-...`, `SG_1960:164,168,181,185-187`, `SG_1960:164,168,181,185-187,...` |
| `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | — | Curator source note | — | 0 | `TKZS arable share 3.8% compu...`, `Severe 1949 drought (wheat y...`, `TKZS arable share 11.8% from...` |

### 3. `datasets/01_national_time_series/tables/culture_01_press_books_cinemas_chitalishta_tv_1944_1991.csv` (`45` rows × `24` columns)
- **Standalone Codebook:** [`culture_01_press_books_cinemas_chitalishta_tv_1944_1991_codebook.md`](codebooks/01_national_time_series/culture_01_press_books_cinemas_chitalishta_tv_1944_1991_codebook.md) | **BG Title:** XVI. КУЛТУРА — 1. Театри; 7. Кина в градовете и селата; 10. Читалища в градовете и селата; 11. Библиотеки в градовете и селата; 14. Издадени книги, списания и вестници | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | [column headers by year: 1939, 1944, 1948, ...] | — | Year | — | 0 | `1944`, `1948`, `1949` |
| `theaters_n` | integer | `scale` | `printed_primary` | Театри [p.346] | — | Theaters, number | — | 0 | `17`, `21`, `23` |
| `theater_attendance_ths` | integer | `scale` | `printed_primary` | Посещения — хиляди [Table 1, p.346] | — | Theater attendances, thousands | — | 0 | `1167`, `1851`, `1758` |
| `cinemas_n` | integer | `scale` | `printed_primary` | Кина [Table 7, p.349] | — | Cinemas, number | — | 0 | `165`, `448`, `650` |
| `cinema_attendance_ths` | integer | `scale` | `printed_primary` | Посещения — хиляди [Table 7, p.349] | — | Cinema attendances, thousands | — | 0 | `14925`, `32047`, `33958` |
| `chitalishta_n` | integer | `scale` | `printed_primary` | Читалища [Table 10, p.350] | — | Chitalishta (community cultural centers), number | SG 1965 p.350 fn.1: 'Не са включени читалищата, които не са развивали дейност.' (Chitalishta that did not carry out activity are excluded.) | 0 | `2425`, `3978`, `3984` |
| `chitalishta_members_ths` | integer | `scale` | `printed_primary` | Членове — хиляди [Table 10, p.350] | — | Chitalishta members, thousands | — | 0 | `202`, `460`, `500` |
| `libraries_n` | integer | `scale` | `printed_primary` | Библиотеки [Table 11, p.350] | — | Libraries, number | SG 1965 p.350 fn.1 (1964): 'Включително библиотеките с книжен фонд над 300 тома.' (Including libraries with book stock over 300 volumes.) | 4 | `4024`, `4434`, `4841` |
| `library_volumes_ths` | integer | `scale` | `printed_primary` | Книжен фонд — хил. тома [Table 11, p.350] | — | Library book stock, thousand volumes | — | 4 | `6566`, `8138`, `9024` |
| `library_holdings_total_ths` | integer | `scale` | `printed_primary` | [not on inspected crops; later SG editions] | — | Total library holdings, thousand units | — | 30 | `82675`, `86408`, `89606` |
| `books_titles_n` | integer | `scale` | `printed_primary` | Книги — Брой¹) [Table 14, p.351] | — | Published books, number of titles/editions | — | 0 | `737`, `2322`, `1925` |
| `books_copies_ths` | integer | `scale` | `printed_primary` | Книги — Годишен тираж — хил. броя [Table 14, p.351] | — | Published books, annual print run, thousand copies | — | 0 | `4140`, `19893`, `15672` |
| `newspapers_titles_n` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation of Table 14 below p.351 cutoff] | — | Published newspapers, number of titles | — | 0 | `302`, `92`, `86` |
| `newspapers_annual_circ_ths` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation of Table 14 below p.351 cutoff] | — | Published newspapers, annual circulation, thousand copies | — | 1 | `122003`, `345905`, `310931` |
| `magazines_titles_n` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation of Table 14 below p.351 cutoff] | — | Published magazines, number of titles | — | 0 | `121`, `246`, `211` |
| `magazines_annual_circ_ths` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation of Table 14 below p.351 cutoff] | — | Published magazines, annual circulation, thousand copies | — | 0 | `4102`, `10421`, `11337` |
| `radio_subscribers_ths` | numeric | `scale` | `printed_primary` | [not on inspected crops] | — | Radio subscribers, thousands | — | 1 | `210.366`, `228.489`, `227.455` |
| `radio_broadcast_hours` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Radio broadcasting hours | — | 28 | `37051`, `39040`, `39872` |
| `tv_subscribers_ths` | numeric | `scale` | `printed_primary` | [not on inspected crops] | — | Television subscribers, thousands | — | 3 | `0.000`, `2.573`, `31.061` |
| `tv_broadcast_hours` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Television broadcasting hours | — | 28 | `3887`, `4397`, `4924` |
| `museums_n` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Museums, number | — | 0 | `73`, `68`, `70` |
| `museum_exhibits_ths` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Museum exhibits, thousands | — | 14 | `1800`, `2006`, `2109` |
| `source_ref` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | Source reference identifier and pages | — | 0 | `NSI010002202_p346_pdf398; NS...`, `NSI010003087_p364_pdf406; NS...`, `NSI010001774_p118_pdf130; NS...` |
| `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | — | Curator source note | — | 30 | `1945-1947 not published in S...`, `Through 1954 museums_n inclu...`, `Libraries series begins 1951...` |

### 4. `datasets/01_national_time_series/tables/demography_01_population_vital_1943_1991.csv` (`49` rows × `24` columns)
- **Standalone Codebook:** [`demography_01_population_vital_1943_1991_codebook.md`](codebooks/01_national_time_series/demography_01_population_vital_1943_1991_codebook.md) | **BG Title:** IV. ДВИЖЕНИЕ НА НАСЕЛЕНИЕТО — 14. Умирания на деца на възраст до 1 година (детска смъртност) [SG 1960 p.46; SG 1990 crops pp.61,63,64 show monthly and age-specific deaths] | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Години / Периоди [p.46] | — | Year | — | 0 | `1943`, `1944`, `1945` |
| `pop_end_total` | integer | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 p.33] | — | Year-end population, total | — | 0 | `6856000`, `6913300`, `6971100` |
| `pop_end_male` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1990 p.33] | — | Year-end population, male | — | 0 | `3434600`, `3461800`, `3489200` |
| `pop_end_female` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1990 p.33] | — | Year-end population, female | — | 0 | `3421400`, `3451500`, `3481900` |
| `pop_end_urban` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1990 p.33] | — | Year-end population, urban | — | 0 | `1634100`, `1665500`, `1702500` |
| `pop_end_rural` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1990 p.33] | — | Year-end population, rural | — | 0 | `5221900`, `5247800`, `5268600` |
| `urban_share_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 p.33] | — | Urban population share, percent | — | 0 | `23.8`, `24.1`, `24.4` |
| `marriages` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1990 pp.35-36] | — | Marriages | — | 0 | `68687`, `63050`, `82826` |
| `live_births` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1990 pp.35-36] | — | Live births | — | 0 | `148840`, `151013`, `166960` |
| `deaths` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1990 pp.35-36] | — | Deaths | — | 0 | `88386`, `94082`, `103591` |
| `natural_increase` | integer | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 pp.35-36] | — | Natural increase | — | 0 | `60454`, `56931`, `63369` |
| `divorces` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1990 pp.35-36] | — | Divorces | — | 18 | `1726`, `1545`, `2817` |
| `marriage_rate_per1000` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 pp.35-36] | — | Marriage rate, per 1,000 population | — | 0 | `10.1`, `9.2`, `11.9` |
| `birth_rate_per1000` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 pp.35-36] | — | Birth rate, per 1,000 population | — | 0 | `21.8`, `21.9`, `24.0` |
| `death_rate_per1000` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 pp.35-36] | — | Death rate, per 1,000 population | — | 0 | `12.9`, `13.6`, `14.9` |
| `nat_increase_rate_per1000` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 pp.35-36] | — | Natural increase rate, per 1,000 population | — | 0 | `8.9`, `8.3`, `9.1` |
| `infant_deaths_under1` | integer | `scale` | `printed_primary` | 14. Умирания на деца на възраст до 1 година (детска смъртност) — Общо — абсолютен брой [p.46] | — | Deaths of children under 1 year of age, absolute number | — | 0 | `19354`, `18206`, `24129` |
| `imr_per1000_live_births` | numeric | `scale` | `printed_agg_rate` | 14. Умирания на деца на възраст до 1 година (детска смъртност) — Общо — на 1 000 живородени [p.46] | — | Deaths of children under 1 year of age, per 1,000 live births | — | 0 | `130.0`, `120.6`, `144.5` |
| `divorce_rate_per1000` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 pp.35-36] | — | Divorce rate, per 1,000 population | — | 20 | `0.93`, `0.90`, `1.08` |
| `life_exp_male_period` | numeric | `scale` | `structural_key` | [not on table's 4 crops; verified on SG_1962 p.66 & SG_1965 p.56: Средна продължителност на живота на населението през отделните периоди — Мъже (Години)] | — | Average life expectancy, males (period), years | — | 40 | `64.17`, `67.82`, `68.81` |
| `life_exp_female_period` | numeric | `scale` | `structural_key` | [not on table's 4 crops; verified on SG_1962 p.66 & SG_1965 p.56: Средна продължителност на живота на населението през отделните периоди — Жени (Години)] | — | Average life expectancy, females (period), years | — | 40 | `67.65`, `71.35`, `72.67` |
| `source_nsi_id` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | NSI digital archive identifier | — | 0 | `NSI010004298; NSI010001934; ...`, `NSI010004298; NSI010001934`, `NSI010004298` |
| `source_pages` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | Source page numbers | — | 0 | `NSI010004298:pp.33,35-36; NS...`, `NSI010004437:pp.23,26; NSI01...` |
| `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | — | Curator source note | — | 13 | `Divorces cover Eastern Ortho...`, `Census 31.12.1946 exact tota...`, `Population dip reflects 1950...` |

### 5. `datasets/01_national_time_series/tables/demography_02_life_expectancy_fertility_1946_1991.csv` (`65` rows × `34` columns)
- **Standalone Codebook:** [`demography_02_life_expectancy_fertility_1946_1991_codebook.md`](codebooks/01_national_time_series/demography_02_life_expectancy_fertility_1946_1991_codebook.md) | **BG Title:** 18/26. Средна продължителност на живота на населението през отделните периоди (Години); 19/27. Средна продължителност на живота [предстоящия живот] на населението през периода ... | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `record_type` | string | `nominal` | `structural_key` | [not in printed source — curator record discriminator] | — | Record type | — | 0 | `period_life_table`, `annual_fertility`, `period_asfr_residence` |
| `period_label` | string | `nominal` | `structural_key` | Периоди [Table 18 p.66 / Table 26 p.56] | — | Period label | — | 0 | `1956-1957`, `1960-1962`, `1965-1967` |
| `period_midyear` | numeric | `scale` | `structural_key` | [not in printed source — derived midpoint of period_label] | — | Period midpoint year | — | 0 | `1956.5`, `1961`, `1966` |
| `residence` | string | `nominal` | `structural_key` | [not on inspected crops; urban/rural from fertility/life tables] | — | Place of residence (total / urban / rural) | — | 0 | `total`, `urban`, `rural` |
| `e0_total` | numeric | `scale` | `printed_agg_rate` | Средна продължителност на живота на населението през отделните периоди — Общо (Години) [p.66, p.56] | — | Average life expectancy at birth, total, years | SG 1962 p.66 fn.1 / SG 1965 p.56 fn.1: 'Изчисленията са направени от БАН.' (Calculations made by the Bulgarian Academy of Sciences.) | 55 | `65.89`, `69.59`, `70.66` |
| `e0_male` | numeric | `scale` | `printed_agg_rate` | Мъже — средна продължителност на предстоящия живот в години (e°x) [age 0, p.66, p.56] / Общо-Мъже [Table 18/26] | — | Average life expectancy of remaining life at age 0, males, years | — | 55 | `64.17`, `67.82`, `68.81` |
| `e0_female` | numeric | `scale` | `printed_agg_rate` | Жени — средна продължителност на предстоящия живот в години (e°x) [age 0, p.66, p.56] / Общо-Жени [Table 18/26] | — | Average life expectancy of remaining life at age 0, females, years | — | 55 | `67.65`, `71.35`, `72.67` |
| `e1_male` | numeric | `scale` | `printed_agg_rate` | Мъже — средна продължителност на предстоящия живот в години (e°x) [age 1, p.66, p.56] | — | Average life expectancy of remaining life at age 1, males, years | — | 57 | `68.65`, `69.91`, `70.28` |
| `e1_female` | numeric | `scale` | `printed_agg_rate` | Жени — средна продължителност на предстоящия живот в години (e°x) [age 1, p.66, p.56] | — | Average life expectancy of remaining life at age 1, females, years | — | 57 | `71.38`, `73.04`, `73.81` |
| `e20_male` | numeric | `scale` | `printed_agg_rate` | Мъже — средна продължителност на предстоящия живот в години (e°x) [age 20] | — | Average life expectancy of remaining life at age 20, males, years | — | 57 | `51.85`, `52.32`, `52.40` |
| `e20_female` | numeric | `scale` | `printed_agg_rate` | Жени — средна продължителност на предстоящия живот в години (e°x) [age 20] | — | Average life expectancy of remaining life at age 20, females, years | — | 57 | `54.47`, `55.16`, `55.64` |
| `e60_male` | numeric | `scale` | `printed_agg_rate` | Мъже — средна продължителност на предстоящия живот в години (e°x) [age 60, p.67, p.57] | — | Average life expectancy of remaining life at age 60, males, years | — | 57 | `16.74`, `16.91`, `16.83` |
| `e60_female` | numeric | `scale` | `printed_agg_rate` | Жени — средна продължителност на предстоящия живот в години (e°x) [age 60, p.67, p.57] | — | Average life expectancy of remaining life at age 60, females, years | — | 57 | `18.23`, `18.54`, `18.64` |
| `q0_male` | numeric | `scale` | `printed_agg_rate` | Мъже — вероятност за умиране в течение на предстоящата година от живота (qx) [age 0, p.66, p.56] | — | Probability of dying within the forthcoming year of life at age 0 (q0), males | — | 57 | `0.078976`, `0.04371`, `0.03473` |
| `q0_female` | numeric | `scale` | `printed_agg_rate` | Жени — вероятност за умиране в течение на предстоящата година от живота (qx) [age 0, p.66, p.56] | — | Probability of dying within the forthcoming year of life at age 0 (q0), females | — | 57 | `0.065596`, `0.03643`, `0.02865` |
| `tfr` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Total fertility rate | — | 28 | `2.97`, `2.35`, `2.26` |
| `nrr` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Net reproduction rate | — | 28 | `1.11312`, `1.02399`, `0.99171` |
| `gfr_15_49_per1000` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | General fertility rate (ages 15–49), per 1,000 women | — | 50 | `69.7`, `62.8`, `59.9` |
| `asfr_15_19` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Age-specific fertility rate, ages 15–19 | — | 56 | `50.1`, `47.3`, `51.0` |
| `asfr_20_24` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Age-specific fertility rate, ages 20–24 | — | 56 | `188.4`, `164.9`, `196.6` |
| `asfr_25_29` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Age-specific fertility rate, ages 25–29 | — | 56 | `175.1`, `160.7`, `180.6` |
| `asfr_30_34` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Age-specific fertility rate, ages 30–34 | — | 56 | `99.0`, `95.0`, `100.5` |
| `asfr_35_39` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Age-specific fertility rate, ages 35–39 | — | 56 | `52.4`, `49.1`, `53.4` |
| `asfr_40_44` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Age-specific fertility rate, ages 40–44 | — | 56 | `16.2`, `13.0`, `17.3` |
| `asfr_45_plus` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Age-specific fertility rate, ages 45 and over | — | 56 | `4.0`, `2.4`, `4.6` |
| `mean_age_mother_all` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Mean age of mother, all births | — | 60 | `25.3`, `24.4`, `24.0` |
| `mean_age_mother_first` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Mean age of mother, first births | — | 60 | `22.2`, `21.9`, `22.0` |
| `extramarital_births_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Extramarital births, percent | — | 60 | `8.0`, `9.4`, `10.9` |
| `abortions_per_100_births` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Abortions per 100 births | — | 60 | `52.3`, `101.7`, `120.8` |
| `abortion_rate_per1000` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Abortion rate, per 1,000 women | — | 60 | `36.9`, `64.5`, `72.9` |
| `sex_ratio_births_m_per_1000f` | integer | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Sex ratio of births, males per 1,000 females | — | 19 | `1066`, `1065`, `1071` |
| `sex_ratio_deaths_m_per_1000f` | integer | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Sex ratio of deaths, males per 1,000 females | — | 19 | `1144`, `1137`, `1124` |
| `source_ref` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | Source reference identifier and pages | — | 0 | `NSI010002039_p66-67_pdf082-0...`, `NSI010002202_p56-57_pdf072-0...`, `NSI010002657_p58-59_pdf072-0...` |
| `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | — | Curator source note | — | 0 | `First postwar official PRB l...`, `Full age schedule from SG 19...`, `Rolling 3-year official life...` |

### 6. `datasets/01_national_time_series/tables/economy_01_prices_retail_trade_1952_1991.csv` (`40` rows × `18` columns)
- **Standalone Codebook:** [`economy_01_prices_retail_trade_1952_1991_codebook.md`](codebooks/01_national_time_series/economy_01_prices_retail_trade_1952_1991_codebook.md) | **BG Title:** XVI. ВЪТРЕШНА ТЪРГОВИЯ И ЦЕНИ — 18. Индекси на стокооборота от хранителните и нехранителните стоки в търговията на дребно [p.336]; [Ceni_3_1952-70_1971.pdf pp.1-2]: ... В ДЪРЖАВНАТА И КООПЕРАТИВНАТА ТЪРГОВИЯ | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Години [p.336, Ceni_3 p.1] | — | Year | — | 0 | `1952`, `1953`, `1954` |
| `flag_currency_regime` | string | `nominal` | `structural_key` | [not in printed source — currency reform flag] | — | Currency regime flag (pre-1962 vs post-1962 lev) | — | 0 | `1952_1961_reform_lev`, `1962_1991_new_lev` |
| `retail_trade_total_mln_leva` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Retail trade turnover, total, million leva | — | 0 | `1155.1`, `1227.3`, `1348.7` |
| `retail_trade_food_mln_leva` | numeric | `scale` | `printed_primary` | [not on inspected crops] | — | Retail trade turnover, food goods, million leva | — | 0 | `530.3`, `573.0`, `591.3` |
| `retail_trade_nonfood_mln_leva` | numeric | `scale` | `printed_primary` | [not on inspected crops] | — | Retail trade turnover, non-food goods, million leva | — | 0 | `624.8`, `654.3`, `757.4` |
| `retail_trade_turnover_idx_1952` | numeric | `scale` | `printed_agg_rate` | Индекси на стокооборота от хранителните и нехранителните стоки в търговията на дребно — Общо — Години, приети за база: 1952 [p.336] | — | Index of retail trade commodity turnover, total (base 1952 = 100) | — | 15 | `100.0`, `114.0`, `141.4` |
| `retail_trade_turnover_idx_1980` | numeric | `scale` | `printed_agg_rate` | Индекси на стокооборота от хранителните и нехранителните стоки в търговията на дребно — Общо — Години, приети за база: 1980 [p.336] | — | Index of retail trade commodity turnover, total (base 1980 = 100) | — | 17 | `9.1`, `16.7`, `26.8` |
| `retail_trade_turnover_idx_1985` | numeric | `scale` | `printed_agg_rate` | [not on 1985 SG crop; later SG edition] | — | Index of retail trade commodity turnover, total (base 1985 = 100) | — | 28 | `83.4`, `87.2`, `91.2` |
| `rpi_state_coop_total_idx_1952` | numeric | `scale` | `printed_agg_rate` | ... В ДЪРЖАВНАТА И КООПЕРАТИВНАТА ТЪРГОВИЯ [Ceni_3 p.1; base 1952] | — | Retail price index in state and cooperative trade, total (base 1952 = 100) | — | 19 | `100.0`, `93.2`, `82.6` |
| `rpi_state_coop_food_idx_1952` | numeric | `scale` | `printed_agg_rate` | ... В ДЪРЖАВНАТА И КООПЕРАТИВНАТА ТЪРГОВИЯ [Ceni_3 p.1-2; food, base 1952] | — | Retail price index in state and cooperative trade, food goods (base 1952 = 100) | — | 19 | `100.0`, `96.1`, `84.1` |
| `rpi_state_coop_nonfood_idx_1952` | numeric | `scale` | `printed_agg_rate` | ... В ДЪРЖАВНАТА И КООПЕРАТИВНАТА ТЪРГОВИЯ — ... стоки [нехранителни] [Ceni_3 p.2; base 1952] | — | Retail price index in state and cooperative trade, non-food goods (base 1952 = 100) | — | 19 | `100.0`, `89.9`, `80.5` |
| `rpi_state_coop_total_idx_1960` | numeric | `scale` | `printed_agg_rate` | ... В ДЪРЖАВНАТА И КООПЕРАТИВНАТА ТЪРГОВИЯ [base 1960] | — | Retail price index in state and cooperative trade, total (base 1960 = 100) | — | 4 | `141.4`, `132.1`, `117.0` |
| `rpi_state_coop_total_idx_1980` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; later SG edition] | — | Retail price index in state and cooperative trade, total (base 1980 = 100) | — | 22 | `75.1`, `74.1`, `78.7` |
| `rpi_prev_yr_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Retail price index, previous year = 100 (percent) | — | 1 | `93.2`, `88.6`, `94.2` |
| `rpi_coop_market_total_idx_1960` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Price index on cooperative markets, total (base 1960 = 100) | — | 3 | `106.4`, `99.7`, `95.7` |
| `rpi_coop_market_prev_yr_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Price index on cooperative markets, previous year = 100 (percent) | — | 2 | `93.7`, `96.1`, `98.2` |
| `source_ref` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | Source reference identifier and pages | — | 0 | `NSI010002084_p272_pdf302; NS...`, `NSI010001991_p270_pdf298; NS...`, `NSI010003535_p348_pdf388; NS...` |
| `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | — | Curator source note | — | 25 | `Turnover harmonized by NSI t...`, `Turnover converted 10:1 from...`, `Turnover in post-1962 new le...` |

### 7. `datasets/01_national_time_series/tables/education_01_schools_universities_1944_1991.csv` (`47` rows × `26` columns)
- **Standalone Codebook:** [`education_01_schools_universities_1944_1991_codebook.md`](codebooks/01_national_time_series/education_01_schools_universities_1944_1991_codebook.md) | **BG Title:** XVI. ПРОСВЕТА — 3. Учебни заведения, преподаватели и учащи се [SG 1975 p.343]; XV. ПРОСВЕТА — 1. Детски градини и площадки [SG 1965 p.330]; 29. Студенти, завършили курса на образованието във висшите учебни заведения [SG 1965 p.341]; XVI. Образование — 1. Учебни заведения по години [SG 1949 p.294] | **FR Title:** XVI. Instruction — A. Aperçu général — 1. Etablissements d'enseignement par années — établissements, corps enseignant et élèves [SG 1949 p.294]

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | [not printed separately; derived from school_year start] | — | Start calendar year of school year | — | 0 | `1944`, `1945`, `1946` |
| `school_year` | string | `nominal` | `structural_key` | 1944/45 [Table 3 p.343, Table 1 p.330] / Години [p.294] | Années [p.294] | School year | — | 0 | `1944/45`, `1945/46`, `1946/47` |
| `kindergartens_n` | integer | `scale` | `printed_primary` | Детски градини и площадки — Общо [p.330] | Etablissements d'enseignement — Ecoles enfantines [p.294] | Kindergartens and playgrounds, total | SG 1965 p.330 fn.1: 'Не са включени детски градини, издържани от различни благотворителни дружества, чийто брой е незначителен.' (Excludes kindergartens maintained by charitable societies.) | 0 | `243`, `426`, `663` |
| `kindergarten_teachers_n` | integer | `scale` | `printed_primary` | Възпитатели — Общо [p.330] | — | Kindergarten educators, total | — | 0 | `292`, `477`, `741` |
| `kindergarten_children_n` | integer | `scale` | `printed_primary` | Деца — Общо [p.330] | — | Kindergarten children, total | — | 0 | `11334`, `19435`, `28961` |
| `general_schools_n` | integer | `scale` | `printed_primary` | Общообразователни трудово-политехн. училища — учебни заведения [p.343] | — | General labor-polytechnic schools, educational establishments | — | 0 | `7932`, `8464`, `8921` |
| `general_teachers_n` | integer | `scale` | `printed_primary` | Общообразователни трудово-политехн. училища — преподаватели [p.343] | — | General labor-polytechnic schools, teachers | — | 0 | `29697`, `30995`, `34523` |
| `general_students_n` | integer | `scale` | `printed_primary` | Общообразователни трудово-политехн. училища — учащи се [p.343] | — | General labor-polytechnic schools, students | — | 0 | `1052566`, `1090633`, `1075506` |
| `special_schools_n` | integer | `scale` | `printed_primary` | Училища за бавноразвиващи се, трудновъзпитаеми, глухонеми, слепи и с говорни недостатъци деца — учебни заведения [p.343] | Ecoles spéciales / Instituts pour enfants à infirmités physiques [p.294] | Schools for mentally handicapped, hard-to-educate, deaf-mute, blind, and speech-impaired children, establishments | — | 1 | `4`, `5`, `9` |
| `special_students_n` | integer | `scale` | `printed_primary` | Училища за бавноразвиващи се, трудновъзпитаеми, глухонеми, слепи и с говорни недостатъци деца — учащи се [p.343] | — | Schools for mentally handicapped, hard-to-educate, deaf-mute, blind, and speech-impaired children, students | — | 1 | `208`, `327`, `362` |
| `vocational_tech_schools_n` | integer | `scale` | `printed_primary` | Професион.-техн. училища — учебни заведения [p.343] | Ecoles professionnelles [p.294] | Vocational-technical schools, educational establishments | — | 3 | `323`, `131`, `187` |
| `vocational_tech_students_n` | integer | `scale` | `printed_primary` | Професион.-техн. училища — учащи се [p.343] | — | Vocational-technical schools, students | — | 3 | `28018`, `32561`, `35724` |
| `technicum_art_schools_n` | integer | `scale` | `printed_primary` | Техникуми и училища по изкуствата — учебни заведения [p.343] | — | Technicums and art schools, educational establishments | — | 3 | `62`, `205`, `175` |
| `technicum_art_students_n` | integer | `scale` | `printed_primary` | Техникуми и училища по изкуствата — учащи се [p.343] | — | Technicums and art schools, students | — | 3 | `21212`, `52768`, `61594` |
| `semi_higher_institutions_n` | integer | `scale` | `printed_primary` | Полувисши институти — учебни заведения [p.343] | Etablissements d'enseignement supérieur incomplet [p.294] | Semi-higher institutes, educational establishments | — | 0 | `9`, `11`, `20` |
| `semi_higher_students_n` | integer | `scale` | `printed_primary` | Полувисши институти — учащи се [p.343] | — | Semi-higher institutes, students | — | 0 | `1697`, `1839`, `3332` |
| `higher_edu_institutions_n` | integer | `scale` | `printed_primary` | Висши учебни заведения — учебни заведения [p.343] | Etablissements d'enseignement supérieur complet [p.294] | Higher educational establishments, number | — | 1 | `7`, `9`, `10` |
| `higher_edu_teachers_n` | integer | `scale` | `printed_primary` | Висши учебни заведения — преподаватели [p.343] | — | Higher educational establishments, teachers | — | 1 | `803`, `699`, `1012` |
| `higher_edu_students_total` | integer | `scale` | `printed_primary` | Висши учебни заведения — учащи се [p.343] | — | Higher educational establishments, students | — | 1 | `26412`, `42540`, `46579` |
| `higher_edu_students_female` | integer | `scale` | `printed_primary` | [not in Table 3 p.343; Table 30 p.341 shows Редовни студенти... жени; later SG shows Висши учебни заведения — в т.ч. жени] | — | Higher educational establishments, female students | — | 22 | `21834`, `25107`, `28356` |
| `higher_edu_graduates_total` | integer | `scale` | `printed_agg_rate` | 29. Студенти, завършили курса на образованието във висшите учебни заведения — Общо¹) [p.341] | — | Students who completed higher education course, total | SG 1965 p.341 fn.1: 'Без завършилите в чужбина.' (Excluding graduates abroad.) | 3 | `1989`, `3350`, `6145` |
| `total_schools_excl_kindergartens` | integer | `scale` | `printed_agg_rate` | Общо — учебни заведения [Table 3, p.343] | — | Total educational establishments (excluding kindergartens) | — | 1 | `8337`, `8869`, `9359` |
| `total_teachers_excl_kindergartens` | integer | `scale` | `printed_agg_rate` | Общо — преподаватели [Table 3, p.343] | — | Total teachers (excluding kindergarten educators) | — | 1 | `32565`, `33824`, `37931` |
| `total_students_excl_kindergartens` | integer | `scale` | `printed_agg_rate` | Общо — учащи се [Table 3, p.343] | — | Total students (excluding kindergarten children) | — | 1 | `1130113`, `1187120`, `1181239` |
| `source_ref` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | Source reference identifier and pages | — | 0 | `NSI010003087_p343_pdf385; NS...`, `NSI010001567_p294_pdf306`, `NSI010001934_p290_pdf324; NS...` |
| `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | — | Curator source note | — | 0 | `Kindergartens exclude minor ...`, `Pre-1948 classification: tea...`, `Category sums across SG1960 ...` |

### 8. `datasets/01_national_time_series/tables/health_01_hospitals_doctors_morbidity_1944_1991.csv` (`47` rows × `25` columns)
- **Standalone Codebook:** [`health_01_hospitals_doctors_morbidity_1944_1991_codebook.md`](codebooks/01_national_time_series/health_01_hospitals_doctors_morbidity_1944_1991_codebook.md) | **BG Title:** XVII. ЗДРАВЕОПАЗВАНЕ — 1. Здравна мрежа; 4. Детски ясли в градовете и селата; 8. Обслуженост на населението с лекари и зъболекари; 9. Регистрирани заболявания от заразни болести [SG 1965 pp.354-357] | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | 1939, 1944, 1948, ... [pp.354-357] | — | Year | — | 0 | `1944`, `1946`, `1947` |
| `hospital_establishments_n` | integer | `scale` | `printed_agg_rate` | Болнични заведения — Общо — брой [Table 1, p.354] | — | Hospital establishments, total, number | — | 14 | `175`, `475`, `908` |
| `hospital_beds_n` | integer | `scale` | `printed_agg_rate` | Болнични заведения — Общо — легла [Table 1, p.354] | — | Hospital establishments, total, beds | — | 2 | `11232`, `18717`, `20926` |
| `sanatoria_beds_n` | integer | `scale` | `printed_agg_rate` | Санаторно-курортни заведения — Общо — легла [Table 1, p.355] | — | Sanatorium-resort establishments, total, beds | — | 2 | `2134`, `2356`, `4005` |
| `total_beds_n` | integer | `scale` | `curator_derived` | [not printed as combined total on pp.354-355; sum of hospital_beds_n + sanatoria_beds_n] | — | Total hospital and sanatorium beds [D1: hospital_beds_n + sanatoria_beds_n] | — | 2 | `13366`, `21073`, `24931` |
| `beds_per_10k_pop` | integer | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1963/later Table 2] | — | Hospital and sanatorium beds per 10,000 population | — | 19 | `19`, `29`, `35` |
| `hospital_beds_per_10k_pop` | integer | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1963/later Table 2] | — | Hospital beds per 10,000 population | — | 4 | `16`, `26`, `29` |
| `sanatoria_beds_per_10k_pop` | integer | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1963/later Table 2] | — | Sanatorium beds per 10,000 population | — | 4 | `3`, `6`, `8` |
| `physicians_n` | integer | `scale` | `printed_primary` | 8. Обслуженост на населението с лекари и зъболекари — Абсолютен брой — Лекари [p.357] | — | Physicians, absolute number | — | 3 | `3516`, `4670`, `4906` |
| `dentists_stomatologists_n` | integer | `scale` | `printed_primary` | 8. Обслуженост на населението с лекари и зъболекари — Абсолютен брой — Зъболекари и стоматолози [p.357] | — | Dentists and stomatologists, absolute number | — | 3 | `824`, `1150`, `1294` |
| `pharmacists_n` | integer | `scale` | `printed_primary` | [not on inspected crops; SG medical personnel tables] | — | Pharmacists, number | — | 19 | `1113`, `1395`, `1725` |
| `nurses_n` | integer | `scale` | `printed_primary` | [not on inspected crops; SG medical personnel tables] | — | Nurses, number | — | 3 | `372`, `940`, `1558` |
| `midwives_n` | integer | `scale` | `printed_primary` | [not on inspected crops; SG medical personnel tables] | — | Midwives, number | — | 4 | `1070`, `1530`, `1797` |
| `feldshers_n` | integer | `scale` | `printed_primary` | [not on inspected crops; SG medical personnel tables] | — | Feldshers (medical assistants), number | — | 3 | `826`, `850`, `475` |
| `pop_per_physician` | integer | `scale` | `printed_agg_rate` | 8. Обслуженост на населението с лекари и зъболекари — Обслуженост на населението — Население на един лекар [p.357] | — | Population per physician | — | 5 | `1966`, `1520`, `1460` |
| `creches_beds_places_n` | integer | `scale` | `printed_agg_rate` | 4. Детски ясли в градовете и селата — Общо — легла [p.356] | — | Creches (nurseries), total, beds (printed 'легла' on p.356) | — | 9 | `3425`, `3708`, `5256` |
| `creches_beds_places_permanent_n` | integer | `scale` | `printed_primary` | 4. Детски ясли в градовете и селата — Постоянни — легла [p.356] | — | Creches (nurseries), permanent, beds (printed 'легла' on p.356) | SG 1965 p.356 fn.1: 'Включително постоянните детски ясли на издръжка на ТКЗС.' (Including permanent creches supported by TKZS.) | 8 | `0`, `1625`, `1774` |
| `diphtheria_cases` | integer | `scale` | `printed_primary` | 9. Регистрирани заболявания от заразни болести — Абсолютен брой — Дифтерия [p.357] | — | Registered infectious disease cases: diphtheria, absolute number | — | 10 | `3929`, `3897`, `3111` |
| `scarlet_fever_cases` | integer | `scale` | `printed_primary` | 9. Регистрирани заболявания от заразни болести — Абсолютен брой — Скарлатина [p.357] | — | Registered infectious disease cases: scarlet fever, absolute number | — | 10 | `1778`, `16906`, `23346` |
| `measles_cases` | integer | `scale` | `printed_primary` | 9. Регистрирани заболявания от заразни болести — Абсолютен брой — Брусница (морбили) [p.357] | — | Registered infectious disease cases: measles, absolute number | — | 10 | `1604`, `4880`, `12225` |
| `whooping_cough_cases` | integer | `scale` | `printed_primary` | 9. Регистрирани заболявания от заразни болести — Абсолютен брой — Лоша кашлица (коклюш) [p.357] | — | Registered infectious disease cases: whooping cough (pertussis), absolute number | — | 10 | `1053`, `2369`, `6643` |
| `dysentery_cases` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation of Table 9 below p.357 cutoff] | — | Registered infectious disease cases: dysentery, absolute number | — | 10 | `135`, `454`, `3043` |
| `viral_hepatitis_cases` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation of Table 9 below p.357 cutoff] | — | Registered infectious disease cases: viral hepatitis, absolute number | — | 10 | `0`, `2138`, `12221` |
| `source_ref` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | Source reference identifier and pages | — | 0 | `NSI010002202_p354_pdf410; NS...`, `NSI010002084_p364_pdf402`, `NSI010002084_p363_pdf401; NS...` |
| `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | — | Curator source note | — | 11 | `Includes private hospitals (...`, `Registered infectious diseas...`, `Medical personnel includes p...` |

### 9. `datasets/01_national_time_series/tables/health_02_causes_of_death_1960_1991.csv` (`32` rows × `21` columns)
- **Standalone Codebook:** [`health_02_causes_of_death_1960_1991_codebook.md`](codebooks/01_national_time_series/health_02_causes_of_death_1960_1991_codebook.md) | **BG Title:** IV. ДВИЖЕНИЕ НА НАСЕЛЕНИЕТО — 17. Умирания на населението през 1958—1960 година (Кратка международна [номенклатура]) [SG 1961 pp.54,56,58,60] | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | 1958, 1959, 1960 [p.54] | — | Year | — | 0 | `1960`, `1961`, `1962` |
| `icd_revision` | string | `nominal` | `structural_key` | [not in printed column header; table title mentions Кратка международна...] | — | ICD classification revision tag | — | 0 | `ICD-5_1938_short_Soviet1951`, `ICD-7_B_list`, `ICD-8_B_list` |
| `deaths_total` | integer | `scale` | `printed_agg_rate` | Общо — Всичко — общо¹) — всичко [p.54] | — | Total deaths, all causes | — | 0 | `63665`, `62562`, `69640` |
| `deaths_infectious_parasitic` | integer | `scale` | `printed_primary` | [not on inspected crops; aggregated across infectious/parasitic lines or later ICD-7/8 B-list tables] | — | Deaths from infectious and parasitic diseases | — | 0 | `2129`, `2100`, `2023` |
| `deaths_tb` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1961 p.54-55] | — | Deaths from tuberculosis | — | 17 | `1252`, `1345`, `1403` |
| `deaths_neoplasms_cancer` | integer | `scale` | `printed_primary` | [not on inspected crops; p.58 shows Незлокачествени новообразувания...] | — | Deaths from neoplasms | — | 0 | `9244`, `10113`, `10652` |
| `deaths_circulatory_cardiovascular` | integer | `scale` | `printed_primary` | [not on inspected crops; p.60 shows Болести [на органите на кръвообращението]] | — | Deaths from diseases of the circulatory system | — | 0 | `24687`, `25796`, `29190` |
| `deaths_respiratory` | integer | `scale` | `printed_primary` | [not on inspected crops; p.60 bottom starts Други болести на органите [на дишането]] | — | Deaths from diseases of the respiratory system | — | 0 | `9203`, `5535`, `9691` |
| `deaths_digestive` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Deaths from diseases of the digestive system | — | 0 | `2005`, `1457`, `1539` |
| `deaths_external_accidents_poisonings` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Deaths from external causes, accidents, and poisonings | — | 0 | `3603`, `3601`, `3897` |
| `deaths_suicides` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Deaths from suicide | — | 17 | `595`, `688`, `638` |
| `deaths_other` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Deaths from all other causes | — | 0 | `12794`, `13960`, `12648` |
| `rate_total_per100k` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; later SG editions] | — | Total mortality rate, per 100,000 population | — | 13 | `945.0`, `982.1`, `1031.7` |
| `rate_infectious_parasitic_per100k` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; later SG editions] | — | Mortality rate from infectious and parasitic diseases, per 100,000 population | — | 13 | `14.1`, `13.0`, `12.2` |
| `rate_neoplasms_cancer_per100k` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; later SG editions] | — | Mortality rate from neoplasms, per 100,000 population | — | 13 | `142.3`, `142.9`, `141.3` |
| `rate_circulatory_cardiovascular_per100k` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; later SG editions] | — | Mortality rate from circulatory diseases, per 100,000 population | — | 13 | `489.7`, `517.5`, `530.2` |
| `rate_respiratory_per100k` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; later SG editions] | — | Mortality rate from respiratory diseases, per 100,000 population | — | 13 | `108.3`, `107.5`, `139.5` |
| `rate_digestive_per100k` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; later SG editions] | — | Mortality rate from digestive diseases, per 100,000 population | — | 13 | `22.7`, `24.6`, `25.3` |
| `rate_external_accidents_poisonings_per100k` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; later SG editions] | — | Mortality rate from external causes, accidents, and poisonings, per 100,000 population | — | 13 | `54.2`, `54.3`, `57.2` |
| `source_ref` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | Source reference identifier and pages | — | 0 | `NSI010001991_p54_pdf070; NSI...`, `NSI010002084_p54_pdf070; NSI...`, `NSI010002149_p54_pdf070` |
| `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | — | Curator source note | — | 0 | `1938 Short International Nom...`, `First year of ICD-7 (1955 re...`, `ICD-7 B-list (B1-B50): infec...` |

### 10. `datasets/01_national_time_series/tables/industry_01_output_energy_physical_1944_1991.csv` (`40` rows × `19` columns)
- **Standalone Codebook:** [`industry_01_output_energy_physical_1944_1991_codebook.md`](codebooks/01_national_time_series/industry_01_output_energy_physical_1944_1991_codebook.md) | **BG Title:** VII. ПРОМИШЛЕНОСТ — 3. Обща продукция на цялата промишленост по икономически групи („А“ и „Б“); 8. Производство на по-важни видове промишлена продукция в натурално изражение [SG 1960 pp.93,96-98] | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | 1939, 1948, 1949, ... [pp.93,96-98] | — | Year | — | 0 | `1948`, `1949`, `1950` |
| `ind_gross_output_idx_1939` | integer | `scale` | `printed_agg_rate` | 3. Обща продукция на цялата промишленост — Индекси при база 1939 г. = 100 — Общо [p.93] | — | Gross output of all industry, index (base 1939 = 100), total | — | 29 | `203`, `268`, `309` |
| `ind_gross_output_idx_1985` | numeric | `scale` | `printed_agg_rate` | [not on SG 1960 crops; SG 1990 p.18] | — | Gross output of industry, index (base 1985 = 100) | — | 8 | `2.2`, `3.4`, `4.7` |
| `ind_group_a_means_prod_pct` | numeric | `scale` | `printed_agg_rate` | Относително тегло — Средства за производство (група „А“) [p.93] | — | Relative share in gross industrial output: means of production (Group A), percent | — | 10 | `36.7`, `37.0`, `38.2` |
| `ind_group_b_consumer_goods_pct` | numeric | `scale` | `printed_agg_rate` | Относително тегло — Предмети за потребление (група „Б“) [p.93] | — | Relative share in gross industrial output: consumer goods (Group B), percent | — | 10 | `63.3`, `63.0`, `61.8` |
| `electricity_mln_kwh` | integer | `scale` | `printed_primary` | Производство на електроенергия (млн. квч) [p.96] | — | Production of electric power, million kWh | — | 1 | `550`, `657`, `797` |
| `coal_extracted_ths_t` | integer | `scale` | `printed_primary` | Каменни въглища (изкопани) (хил. т) [p.96] | — | Coal (mined/extracted), thousand tons | — | 1 | `4266`, `5232`, `5928` |
| `steel_ths_t` | numeric | `scale` | `printed_primary` | Стомана (тона) [p.96] | — | Steel (printed in tons; scaled /1000 to thousand tons) | — | 1 | `5.0`, `5.8`, `5.1` |
| `rolled_ferrous_metals_ths_t` | numeric | `scale` | `printed_primary` | Валцовани черни метали (прокат) (тона) [p.96] | — | Rolled ferrous metals (prokat) (printed in tons; scaled /1000 to thousand tons) | — | 1 | `3.1`, `4.9`, `6.1` |
| `cement_ths_t` | integer | `scale` | `printed_primary` | Цимент (марка над 200)... [p.97 bottom cutoff] | — | Cement, thousand tons | — | 1 | `378`, `491`, `602` |
| `nitrogen_fertilizers_excl_urea_100n_ths_t` | numeric | `scale` | `printed_primary` | Азотни торове (без карбамид) в условна мярка 100% азот (тона) [p.97] | — | Nitrogen fertilizers (excluding urea) in 100% nitrogen equivalent (printed in tons; scaled /1000 to thousand tons) | — | 1 | `0.0`, `18.2`, `27.1` |
| `phosphate_fertilizers_100p2o5_ths_t` | numeric | `scale` | `printed_primary` | Фосфорни торове в условна мярка 100% P2O5 (тона) [p.97] | — | Phosphate fertilizers in 100% P2O5 equivalent (printed in tons; scaled /1000 to thousand tons) | — | 1 | `0.0`, `3.2`, `12.9` |
| `cotton_fabrics_mln_m` | numeric | `scale` | `printed_primary` | Памучни тъкани (хил. м) [p.98] | — | Cotton fabrics (printed in thousand meters; scaled /1000 to million meters) | — | 1 | `58.3`, `65.8`, `83.1` |
| `wool_fabrics_mln_m` | numeric | `scale` | `printed_primary` | Вълнени тъкани (хил. м) [p.98] | — | Wool fabrics (printed in thousand meters; scaled /1000 to million meters) | — | 1 | `5.4`, `6.5`, `8.9` |
| `sugar_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops; continuation of Table 8] | — | Sugar, thousand tons | — | 8 | `60.6`, `65.4`, `36.9` |
| `tobacco_products_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops; continuation of Table 8] | — | Tobacco products, thousand tons | — | 1 | `7.3`, `9.2`, `10.0` |
| `source_nsi_id` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | NSI digital archive identifier | — | 0 | `NSI010001934;NSI010004298`, `NSI010001934`, `NSI010004298;NSI010002657` |
| `source_pages` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | Source page numbers | — | 0 | `SG_1960:93,96-98;SG_1990:163`, `SG_1960:93,96-98`, `SG_1990:16,18,163;SG_1970:11...` |
| `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | — | Curator source note | — | 0 | `Physical series from SG_1960...`, `SG_1960 Tables 3 & 8; coal=g...`, `SG_1960 Tables 3 & 8; idx_19...` |

### 11. `datasets/01_national_time_series/tables/justice_01_crime_convictions_juveniles_1944_1991.csv` (`48` rows × `33` columns)
- **Standalone Codebook:** [`justice_01_crime_convictions_juveniles_1944_1991_codebook.md`](codebooks/01_national_time_series/justice_01_crime_convictions_juveniles_1944_1991_codebook.md) | **BG Title:** 1. ПРЕСТЪПЛЕНИЯ И ОБВИНЯЕМИ ЛИЦА ПО ИЗХОД НА ДЕЛАТА; 2. ПРЕСТЪПЛЕНИЯ ЗАВЪРШИЛИ С ОСЪЖДАНЕ И ОСЪДЕНИ ЛИЦА ПО НЯКОИ ВИДОВЕ ПРЕСТЪПЛЕНИЯ; 3. ПРЕСТЪПЛЕНИЯ ПО ГЛАВИ И ЧЛЕНОВЕ ОТ НАКАЗАТЕЛНИЯ КОДЕКС ПО ИЗХОД НА ДЕЛАТА [KS_19_1_1967_1969 pp.14-16,20] | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Година на влизане присъдата в сила [pp.14-16,20] | — | Year in which sentence entered into force | — | 0 | `1944`, `1945`, `1946` |
| `penal_code_regime` | string | `nominal` | `structural_key` | [not in printed column header; derived from Наказателен кодекс regime] | — | Penal Code regime | — | 0 | `1896_criminal_law`, `1951_penal_code`, `1968_penal_code` |
| `crimes_convicted_total` | integer | `scale` | `printed_agg_rate` | Престъпления завършили с осъждане — общо [Table 2, p.16; equals с осъждане + с условно осъждане on p.14] | — | Crimes ending in conviction (including suspended sentences), total | — | 0 | `19211`, `36712`, `26761` |
| `persons_convicted_total` | integer | `scale` | `printed_agg_rate` | Обвиняеми лица — осъдени лица — общо [Table 1, p.14] | — | Convicted persons, total | — | 0 | `19335`, `43685`, `26623` |
| `persons_convicted_male` | integer | `scale` | `printed_primary` | [not on inspected crops; later tables in KS_19] | — | Convicted persons, male | — | 16 | `29198`, `29794`, `27496` |
| `persons_convicted_female` | integer | `scale` | `printed_primary` | [not on inspected crops; later tables in KS_19] | — | Convicted persons, female | — | 16 | `5334`, `5962`, `4498` |
| `persons_convicted_juveniles_14_17` | integer | `scale` | `printed_primary` | [not on inspected crops; later tables in KS_19] | — | Convicted persons, juveniles (ages 14–17) | — | 15 | `2165`, `2227`, `1708` |
| `persons_convicted_prior_convictions` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Convicted persons with prior convictions | — | 21 | `5150`, `7101`, `6835` |
| `persons_convicted_recidivists` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Convicted persons, recidivists | — | 21 | `1026`, `1888`, `1850` |
| `convicted_per_100k_total_pop` | integer | `scale` | `printed_agg_rate` | Осъдени лица на 100000 жители [Table 1, p.14] | — | Convicted persons per 100,000 inhabitants | — | 0 | `281`, `629`, `380` |
| `convicted_per_100k_liable_pop` | integer | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Convicted persons per 100,000 criminally liable population | — | 24 | `418`, `455`, `437` |
| `crimes_against_republic` | integer | `scale` | `printed_primary` | [not on inspected crops; Table 3 chapter breakdown] | — | Crimes against the People's Republic, convicted | — | 22 | `281`, `224`, `266` |
| `crimes_against_person` | integer | `scale` | `printed_primary` | [not on inspected crops; Table 3 chapter breakdown] | — | Crimes against the person, convicted | — | 20 | `10990`, `11923`, `10257` |
| `crimes_against_socialist_property` | integer | `scale` | `printed_primary` | [not on inspected crops; Table 3 chapter breakdown] | — | Crimes against socialist property, convicted | — | 20 | `6173`, `5592`, `5537` |
| `crimes_against_personal_property` | integer | `scale` | `printed_primary` | [not on inspected crops; Table 3 chapter breakdown] | — | Crimes against personal property, convicted | — | 19 | `5227`, `5189`, `4766` |
| `economic_crimes_convicted` | integer | `scale` | `printed_primary` | [not on inspected crops; Table 3 chapter breakdown] | — | Crimes against the national economy, convicted | — | 20 | `1739`, `1184`, `1214` |
| `intentional_homicide_convicted` | integer | `scale` | `printed_primary` | Престъпления завършили с осъждане — умишлени убийства [Table 2, p.16] | — | Crimes ending in conviction: intentional homicides (murders) | — | 0 | `495`, `815`, `731` |
| `rape_convicted` | integer | `scale` | `printed_primary` | [not on inspected crops; p.16 prints 'разврат' with different values] | — | Crimes ending in conviction: rape | — | 24 | `408`, `397`, `436` |
| `theft_socialist_property_convicted` | integer | `scale` | `printed_primary` | [not on inspected crops; Table 3] | — | Theft of socialist property, convicted | — | 24 | `2475`, `2769`, `2719` |
| `theft_personal_property_convicted` | integer | `scale` | `printed_primary` | [not on inspected crops; Table 3] | — | Theft of personal property, convicted | — | 24 | `3261`, `3164`, `3131` |
| `theft_convicted` | integer | `scale` | `printed_primary` | Престъпления завършили с осъждане — кражби [Table 2, p.16] | — | Crimes ending in conviction: thefts | — | 0 | `6025`, `11397`, `9385` |
| `robbery_convicted` | integer | `scale` | `printed_primary` | Престъпления завършили с осъждане — грабежи [Table 2, p.16] | — | Crimes ending in conviction: robberies | — | 0 | `23`, `52`, `65` |
| `misappropriation_prisvoyavania_convicted` | integer | `scale` | `printed_primary` | Престъпления завършили с осъждане — присвоявания [Table 2, p.16] | — | Crimes ending in conviction: misappropriations (prisvoyavania) | — | 0 | `380`, `572`, `374` |
| `hooliganism_convicted` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Hooliganism, convicted | — | 24 | `924`, `858`, `1121` |
| `transport_crimes_convicted` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Transport crimes, convicted | — | 24 | `2868`, `2069`, `2337` |
| `prison_sentences` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Sentences of imprisonment | — | 16 | `19523`, `19895`, `19796` |
| `death_sentences` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Death sentences | — | 16 | `15`, `7`, `8` |
| `corrective_labor_sentences` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Sentences of corrective labor | — | 16 | `8693`, `8659`, `6470` |
| `fine_sentences` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Sentences of fine | — | 16 | `5192`, `6197`, `4937` |
| `mandatory_settlement_sentences` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Sentences of mandatory settlement | — | 25 | `46`, `113`, `176` |
| `juvenile_reform_school_tvu` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Placements in labor-educational schools (TVU) for juveniles | — | 16 | `615`, `511`, `418` |
| `source_ref` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | Source reference identifier and pages | — | 0 | `NSI010002575_pp14-16_pdf014-...`, `NSI010004443_pp25-28_pdf029-...` |
| `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | — | Curator source note | — | 31 | `1951 Penal Code enacted (Feb...`, `1951 Penal Code chapters: so...`, `NSI010002575 p.200 prints ty...` |

### 12. `datasets/01_national_time_series/tables/labor_01_employment_wages_sectors_1948_1991.csv` (`42` rows × `36` columns)
- **Standalone Codebook:** [`labor_01_employment_wages_sectors_1948_1991_codebook.md`](codebooks/01_national_time_series/labor_01_employment_wages_sectors_1948_1991_codebook.md) | **BG Title:** XX. ЖИЗНЕНО РАВНИЩЕ НА НАСЕЛЕНИЕТО — 4. Средна годишна заплата на работниците и служещите по отрасли [SG 1970 p.408; other crops show p.91 investment indices and pp.43-44 mortality] | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | 1948, 1952, 1956, ... [p.408] | — | Year | — | 0 | `1948`, `1950`, `1952` |
| `flag_currency_regime` | string | `nominal` | `structural_key` | [not in printed source — currency reform flag] | — | Currency regime flag | — | 0 | `pre_1952_old_lev`, `1952_1961_reform_lev`, `1962_1991_new_lev` |
| `employed_total_ths` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1980 pp.12-13] | — | Total employed persons, thousands | — | 33 | `4363.943`, `4459.484`, `4459.53` |
| `material_sphere_share_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Share employed in material production sphere, percent | — | 2 | `95.7`, `95.0`, `93.6` |
| `non_material_sphere_share_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Share employed in non-material sphere, percent | — | 2 | `4.3`, `5.0`, `6.4` |
| `workers_employees_total_ths` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1970 p.66] | — | Workers and employees, total, thousands | — | 2 | `629`, `806`, `1016` |
| `workers_employees_total_persons` | integer | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1970 p.66] | — | Workers and employees, total, persons | — | 19 | `629204`, `805928`, `1016008` |
| `workers_employees_female_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Female share of workers and employees, percent | — | 17 | `25.8`, `27.7`, `30.5` |
| `emp_industry_persons` | integer | `scale` | `printed_primary` | [not on inspected crops; branch row on p.408 is Промишленост] | — | Workers and employees in industry, persons | — | 20 | `263172`, `359089`, `401659` |
| `emp_construction_persons` | integer | `scale` | `printed_primary` | [not on inspected crops; branch row on p.408 is Строителство] | — | Workers and employees in construction, persons | — | 20 | `64736`, `64160`, `106406` |
| `emp_agriculture_persons` | integer | `scale` | `printed_primary` | [not on inspected crops; branch row on p.408 is Селско стопанство] | — | Workers and employees in agriculture, persons | — | 20 | `29985`, `37118`, `62853` |
| `emp_transport_persons` | integer | `scale` | `printed_primary` | [not on inspected crops; branch row on p.408 is Транспорт] | — | Workers and employees in transport, persons | — | 20 | `41425`, `54565`, `69143` |
| `emp_trade_persons` | integer | `scale` | `printed_primary` | [not on inspected crops; branch row on p.408 is Търговия, материално-техническо снабдяване и изкупуване] | — | Workers and employees in trade, material-technical supply, and procurement, persons | — | 20 | `60400`, `85358`, `109426` |
| `emp_science_persons` | integer | `scale` | `printed_primary` | [not on inspected crops; branch row on p.408 is Наука и научно обслужване] | — | Workers and employees in science and scientific services, persons | — | 20 | `1551`, `2383`, `5945` |
| `emp_education_persons` | integer | `scale` | `printed_primary` | [not on inspected crops; branch row on p.408 is Просвета, култура и изкуство] | — | Workers and employees in education, culture, and art, persons | — | 20 | `54161`, `63535`, `82770` |
| `emp_health_persons` | integer | `scale` | `printed_primary` | [not on inspected crops; branch row on p.408 is Здравеопазване, социално осигуряване и физкултура] | — | Workers and employees in health, social security, and physical culture, persons | — | 20 | `15620`, `21179`, `30878` |
| `emp_admin_persons` | integer | `scale` | `printed_primary` | [not on inspected crops; branch row on p.408 is Управление] | — | Workers and employees in administration, persons | — | 20 | `57756`, `59710`, `62885` |
| `emp_other_persons` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Workers and employees in other branches, persons | — | 20 | `40398`, `58831`, `84043` |
| `avg_annual_wage_total_leva` | numeric | `scale` | `printed_agg_rate` | 4. Средна годишна заплата на работниците и служещите по отрасли — Левове — Работници и служещи — Общо [p.408] | — | Average annual wage of workers and employees, total, leva | — | 11 | `485`, `547`, `646` |
| `wage_industry_leva` | integer | `scale` | `printed_agg_rate` | 4. Средна годишна заплата на работниците и служещите по отрасли — Левове — Промишленост [p.408] | — | Average annual wage of workers and employees in industry, leva | — | 14 | `457`, `542`, `663` |
| `wage_construction_leva` | integer | `scale` | `printed_agg_rate` | 4. Средна годишна заплата на работниците и служещите по отрасли — Левове — Строителство [p.408] | — | Average annual wage of workers and employees in construction, leva | — | 14 | `640`, `639`, `812` |
| `wage_agriculture_leva` | integer | `scale` | `printed_agg_rate` | 4. Средна годишна заплата на работниците и служещите по отрасли — Левове — Селско стопанство¹) [p.408] | — | Average annual wage of workers and employees in agriculture, leva | — | 14 | `383`, `424`, `472` |
| `wage_transport_leva` | integer | `scale` | `printed_agg_rate` | 4. Средна годишна заплата на работниците и служещите по отрасли — Левове — Транспорт [p.408] | — | Average annual wage of workers and employees in transport, leva | — | 14 | `641`, `632`, `730` |
| `wage_trade_supply_procurement_leva` | integer | `scale` | `printed_agg_rate` | 4. Средна годишна заплата на работниците и служещите по отрасли — Левове — Търговия, материално-техническо снабдяване и изкупуване [p.408] | — | Average annual wage of workers and employees in trade, material-technical supply, and procurement, leva | — | 14 | `436`, `502`, `598` |
| `wage_education_culture_art_leva` | integer | `scale` | `printed_agg_rate` | 4. Средна годишна заплата на работниците и служещите по отрасли — Левове — Просвета, култура и изкуство [p.408] | — | Average annual wage of workers and employees in education, culture, and art, leva | — | 14 | `478`, `580`, `600` |
| `wage_health_social_security_sports_leva` | integer | `scale` | `printed_agg_rate` | 4. Средна годишна заплата на работниците и служещите по отрасли — Левове — Здравеопазване, социално осигуряване и физкултура [p.408] | — | Average annual wage of workers and employees in health, social security, and physical culture, leva | — | 14 | `401`, `468`, `573` |
| `wage_admin_leva` | integer | `scale` | `printed_agg_rate` | 4. Средна годишна заплата на работниците и служещите по отрасли — Левове — Управление [p.408] | — | Average annual wage of workers and employees in administration, leva | — | 14 | `465`, `548`, `613` |
| `real_wage_idx_1952` | integer | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Real wage index (base 1952 = 100) | — | 34 | `100`, `112`, `132` |
| `real_wage_idx_1960` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Real wage index (base 1960 = 100) | — | 34 | `100.0`, `110.4`, `142.6` |
| `real_wage_idx_1980` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Real wage index (base 1980 = 100) | — | 32 | `100.0`, `106.8`, `110.2` |
| `min_monthly_wage_leva` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Minimum monthly wage, leva | — | 36 | `100`, `120`, `140` |
| `unemployed_registered_end_yr` | integer | `scale` | `printed_primary` | [not on inspected crops; 1990-1991 SG editions] | — | Registered unemployed at year-end, persons | — | 40 | `65079`, `419123` |
| `unemployment_rate_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; 1990-1991 SG editions] | — | Registered unemployment rate, percent | — | 40 | `1.56`, `10.52` |
| `source_nsi_id` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | NSI digital archive identifier | — | 0 | `NSI010002657;NSI010003535`, `NSI010002039;NSI010002084;NS...`, `NSI010002657;NSI010001934;NS...` |
| `source_pages` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | Source page numbers | — | 0 | `SG_1970 p.66,p.408; SG_1980 ...`, `SG_1962:81,84;SG_1963:83,86;...`, `SG_1970 p.66,p.408; SG_1960 ...` |
| `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | — | Curator source note | — | 0 | `wages retroactively expresse...`, `Harmonized post-1961 branch ...`, `Wages from SG_1960 p.322 div...` |

### 13. `datasets/01_national_time_series/tables/labor_02_female_employment_pensions_1948_1991.csv` (`44` rows × `39` columns)
- **Standalone Codebook:** [`labor_02_female_employment_pensions_1948_1991_codebook.md`](codebooks/01_national_time_series/labor_02_female_employment_pensions_1948_1991_codebook.md) | **BG Title:** 2. Пенсии (SG 1959, p. 226); 4. Изплатени пенсии, брой и среден годишен размер на пенсиите (SG 1962, p. 325); 2. Относително тегло на жените от общия брой на работниците и служещите по отрасли (SG 1960, p. 71); 3. Жени — работници и служещи на 1. VIII. по отрасли (SG 1970, p. 68) | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Години | — | Years | — | 0 | `1948`, `1949`, `1950` |
| `flag_currency_regime` | string | `nominal` | `structural_key` | — | — | Currency regime flag (curator-assigned) | — | 0 | `pre_1952_old_lev`, `1952_1961_reform_lev`, `1962_1991_new_lev` |
| `female_workers_employees_total_n` | integer | `scale` | `printed_agg_rate` | Жени — работници и служещи на 1. VIII.: Общо | — | Women — workers and employees as of 1 August: total (persons) | — | 14 | `237172`, `329238`, `437268` |
| `female_workers_employees_total_pct` | numeric | `scale` | `printed_agg_rate` | Относително тегло на жените от общия брой на работниците и служещите: Общо (Проценти) | — | Relative share of women in total number of workers and employees: total (%) | — | 7 | `27.4`, `25.8`, `27.7` |
| `female_workers_employees_industry_n` | integer | `scale` | `printed_primary` | Жени — работници и служещи на 1. VIII.: Промишленост | — | Women — workers and employees as of 1 August: industry (persons) | — | 19 | `199336`, `290208`, `378306` |
| `female_workers_employees_industry_pct` | numeric | `scale` | `printed_agg_rate` | Относително тегло на жените от общия брой на работниците и служещите: Промишленост (Проценти) | — | Relative share of women in total number of workers and employees: industry (%) | — | 12 | `27.8`, `30.3`, `32.8` |
| `female_workers_employees_construction_n` | integer | `scale` | `printed_primary` | Жени — работници и служещи на 1. VIII.: Строителство | — | Women — workers and employees as of 1 August: construction (persons) | — | 19 | `6607`, `13602`, `27547` |
| `female_workers_employees_construction_pct` | numeric | `scale` | `printed_agg_rate` | Относително тегло на жените от общия брой на работниците и служещите: Строителство (Проценти) | — | Relative share of women in total number of workers and employees: construction (%) | — | 12 | `4.2`, `4.5`, `6.1` |
| `female_workers_employees_agriculture_n` | integer | `scale` | `printed_primary` | Жени — работници и служещи на 1. VIII.: Селско стопанство | — | Women — workers and employees as of 1 August: agriculture (persons) | — | 19 | `26803`, `66017`, `144220` |
| `female_workers_employees_agri_forestry_pct` | numeric | `scale` | `printed_agg_rate` | Относително тегло на жените от общия брой на работниците и служещите: Селско и горско стопанство (Проценти) | — | Relative share of women in total number of workers and employees: agriculture and forestry (%) | — | 12 | `23.2`, `18.9`, `19.7` |
| `female_workers_employees_transport_n` | integer | `scale` | `printed_primary` | Жени — работници и служещи на 1. VIII.: Транспорт | — | Women — workers and employees as of 1 August: transport (persons) | — | 19 | `7901`, `10873`, `19563` |
| `female_workers_employees_transport_pct` | numeric | `scale` | `printed_agg_rate` | Относително тегло на жените от общия брой на работниците и служещите: Транспорт (Проценти) | — | Relative share of women in total number of workers and employees: transport (%) | — | 12 | `13.8`, `9.7`, `6.9` |
| `female_workers_employees_trade_supply_n` | integer | `scale` | `printed_primary` | Жени — работници и служещи на 1. VIII.: Търговия, материално-техническо снабдяване и изкупуване | — | Women — workers and employees as of 1 August: trade, material-technical supply and procurement (persons) | — | 19 | `44423`, `61918`, `97881` |
| `female_workers_employees_trade_supply_pct` | numeric | `scale` | `printed_agg_rate` | Относително тегло на жените от общия брой на работниците и служещите: Търговия, изкупуване и мат.-техн. снабдяване (Проценти) | — | Relative share of women in total number of workers and employees: trade, procurement and material-technical supply (%) | — | 12 | `23.0`, `33.8`, `33.9` |
| `female_workers_employees_education_culture_n` | integer | `scale` | `printed_primary` | Жени — работници и служещи на 1. VIII.: Просвета, култура и изкуство | — | Women — workers and employees as of 1 August: education, culture and arts (persons) | — | 19 | `66251`, `79390`, `112748` |
| `female_workers_employees_educ_sci_culture_pct` | numeric | `scale` | `printed_agg_rate` | Относително тегло на жените от общия брой на работниците и служещите: Просвета, наука, изкуство и култура (Проценти) | — | Relative share of women in total number of workers and employees: education, science, arts and culture (%) | — | 21 | `51.6`, `54.3`, `56.8` |
| `female_workers_employees_education_only_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of women in workers and employees: education only (%) | — | 32 | `68.9`, `72.0`, `74.5` |
| `female_workers_employees_culture_only_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of women in workers and employees: culture only (%) | — | 32 | `47.0`, `53.2`, `56.6` |
| `female_workers_employees_health_social_n` | integer | `scale` | `printed_primary` | Жени — работници и служещи на 1. VIII.: Здравеопазване, социално осигуряване и физкултура | — | Women — workers and employees as of 1 August: healthcare, social insurance and physical culture (persons) | — | 19 | `32972`, `41837`, `61587` |
| `female_workers_employees_health_social_pct` | numeric | `scale` | `printed_agg_rate` | Относително тегло на жените от общия брой на работниците и служещите: Здравеопазване, физкултура и социално осигуряване (Проценти) | — | Relative share of women in total number of workers and employees: healthcare, physical culture and social insurance (%) | — | 12 | `57.9`, `60.6`, `61.2` |
| `female_workers_employees_admin_n` | integer | `scale` | `printed_primary` | Жени — работници и служещи на 1. VIII.: Управление | — | Women — workers and employees as of 1 August: administration (persons) | — | 19 | `14879`, `13407`, `13395` |
| `female_workers_employees_admin_pct` | numeric | `scale` | `printed_agg_rate` | Относително тегло на жените от общия брой на работниците и служещите: Управление (Проценти) | — | Relative share of women in total number of workers and employees: administration (%) | — | 12 | `24.5`, `26.2`, `25.6` |
| `total_pensions_ths` | integer | `scale` | `printed_agg_rate` | Пенсии (хиляди броя): Общо | — | Pensions: total (thousands) | — | 0 | `763`, `779`, `795` |
| `work_service_old_age_disability_pensions_ths` | integer | `scale` | `printed_primary` | Изслужено време, инвалидност поради общо заболяване и трудова злополука | — | Length of service, disability due to general illness and occupational injury pensions (thousands) | — | 0 | `85`, `91`, `99` |
| `old_age_only_pensions_ths` | integer | `scale` | `printed_primary` | — | — | Old-age only pensions (thousands) | — | 34 | `67`, `71`, `76` |
| `general_work_disability_pensions_ths` | integer | `scale` | `printed_primary` | — | — | General and work disability pensions (thousands) | — | 34 | `18`, `20`, `23` |
| `agricultural_tkzs_pensions_ths` | integer | `scale` | `printed_primary` | Земеделски | — | Agricultural pensions (thousands) | — | 0 | `585`, `594`, `601` |
| `war_civil_disability_pensions_ths` | integer | `scale` | `curator_derived` | Военноинвалидни; Гражданскоинвалидни | — | War-disabled and civil-disabled pensions (thousands) [D1: Sum of printed war-disabled (Военноинвалидни) + civil-disabled (Гражданскоинвалидни) pension series] | — | 0 | `84`, `83`, `75` |
| `peoples_merit_pensions_ths` | integer | `scale` | `printed_primary` | Народни и за особени заслуги | — | People's and special merit pensions (thousands) | — | 0 | `8`, `9`, `10` |
| `social_pensions_ths` | integer | `scale` | `printed_primary` | — | — | Social pensions (thousands) | — | 25 | `13`, `33`, `36` |
| `total_pension_expenditure_mln_leva` | numeric | `scale` | `printed_agg_rate` | Изплатени пенсии — милиони лева: Общо | — | Paid pensions: total (million leva) | — | 0 | `45.3`, `54.2`, `63.2` |
| `work_service_pension_exp_mln_leva` | numeric | `scale` | `printed_primary` | Изплатени пенсии — милиони лева: Изслужено време, инвалидност поради общо заболяване и трудова злополука | — | Paid pensions: length of service, disability due to general illness and occupational injury (million leva) | — | 0 | `12.5`, `18.2`, `23.8` |
| `agricultural_pension_exp_mln_leva` | numeric | `scale` | `printed_primary` | Изплатени пенсии — милиони лева: Земеделски | — | Paid pensions: agricultural (million leva) | — | 0 | `22.5`, `22.8`, `23.1` |
| `avg_annual_pension_leva` | integer | `scale` | `printed_agg_rate` | Изплатени пенсии, брой и среден годишен размер на пенсиите | — | Average annual amount of pensions (leva) | — | 5 | `59`, `85`, `98` |
| `avg_annual_pension_incl_comp_leva` | integer | `scale` | `printed_agg_rate` | — | — | Average annual amount of pensions including compensations (leva) | — | 42 | `1680`, `5157` |
| `avg_annual_pension_work_service_leva` | integer | `scale` | `printed_agg_rate` | — | — | Average annual amount of length-of-service/old-age/disability pensions (leva) | — | 6 | `147`, `247`, `345` |
| `avg_annual_pension_agricultural_leva` | integer | `scale` | `printed_agg_rate` | — | — | Average annual amount of agricultural pensions (leva) | — | 6 | `38`, `24`, `64` |
| `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier | — | 0 | `NSI010001872_p226_pdf256; NS...`, `NSI010001872_p226_pdf256`, `NSI010001934_p71_pdf089; NSI...` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | 0 | `[Pensions] SG 1959 breaks ou...`, `[Pensions] SG 1959 old-age=7...`, `[Female emp] Female total as...` |

### 14. `datasets/01_national_time_series/tables/living_standards_01_consumption_durables_savings_1952_1991.csv` (`40` rows × `25` columns)
- **Standalone Codebook:** [`living_standards_01_consumption_durables_savings_1952_1991_codebook.md`](codebooks/01_national_time_series/living_standards_01_consumption_durables_savings_1952_1991_codebook.md) | **BG Title:** 10. Пенсии (SG 1970, p. 410; remaining crops off-page or blank) | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | — | — | Year | — | 0 | `1952`, `1953`, `1954` |
| `flag_currency_regime` | string | `nominal` | `structural_key` | — | — | Currency regime flag (curator-assigned) | — | 0 | `1952_1961_reform_lev`, `1962_1991_new_lev` |
| `real_income_pc_idx_1952` | integer | `scale` | `printed_agg_rate` | — | — | Real income per capita index (1952 = 100) | — | 4 | `100`, `122`, `124` |
| `real_income_pc_idx_1985` | numeric | `scale` | `printed_agg_rate` | — | — | Real income per capita index (1985 = 100) | — | 34 | `100.0`, `106.9`, `110.4` |
| `cons_meat_kg` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of meat (kg) | — | 4 | `21.3`, `26.6`, `27.5` |
| `cons_milk_liters` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of milk (liters) | — | 4 | `80.2`, `81.0`, `84.9` |
| `cons_eggs_n` | integer | `scale` | `printed_agg_rate` | — | — | Per capita consumption of eggs (number) | — | 2 | `68`, `67`, `69` |
| `cons_sugar_kg` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of sugar (kg) | — | 4 | `6.5`, `11.6`, `14.2` |
| `cons_bread_flour_kg` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of bread and flour (kg) | — | 18 | `264.0`, `257.0`, `261.4` |
| `cons_vegetables_kg` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of vegetables (kg) | — | 4 | `79.6`, `73.3`, `90.7` |
| `cons_fruits_kg` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of fruits (kg) | — | 4 | `91.8`, `83.5`, `102.0` |
| `cons_cotton_fabrics_m2` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of cotton fabrics (m2) | — | 4 | `8.6`, `13.4`, `13.1` |
| `cons_footwear_pairs` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of footwear (pairs) | — | 2 | `0.3`, `0.6`, `0.7` |
| `durables_radios_per100hh` | integer | `scale` | `printed_agg_rate` | — | — | Radios per 100 households | — | 24 | `59`, `62`, `76` |
| `durables_tvs_per100hh` | integer | `scale` | `printed_agg_rate` | — | — | Televisions per 100 households | — | 24 | `8`, `42`, `66` |
| `durables_washers_per100hh` | integer | `scale` | `printed_agg_rate` | — | — | Washing machines per 100 households | — | 24 | `23`, `50`, `59` |
| `durables_fridges_per100hh` | integer | `scale` | `printed_agg_rate` | — | — | Refrigerators per 100 households | — | 24 | `5`, `29`, `59` |
| `durables_cars_per100hh` | integer | `scale` | `printed_agg_rate` | — | — | Passenger cars per 100 households | — | 24 | `2`, `6`, `15` |
| `pensions_total_ths` | integer | `scale` | `printed_agg_rate` | Брой на пенсиите към 31. XII. — хиляди | — | Number of pensions as of 31 December (thousands) | — | 12 | `794`, `786`, `770` |
| `pension_avg_annual_leva` | integer | `scale` | `printed_agg_rate` | — | — | Average annual pension (leva) | — | 12 | `85`, `81`, `94` |
| `savings_deposits_ths_n` | integer | `scale` | `printed_primary` | — | — | Number of savings deposits (thousands) | — | 22 | `4353`, `4837`, `4427` |
| `savings_total_mln_leva` | numeric | `scale` | `printed_agg_rate` | — | — | Total savings deposits (million leva) | — | 13 | `166.5`, `174.6`, `190.8` |
| `source_nsi_id` | string | `nominal` | `structural_key` | — | — | NSI source publication identifier | — | 0 | `NSI010004298; NSI010002657`, `NSI010001934`, `NSI010003535; NSI010001934` |
| `source_pages` | string | `nominal` | `structural_key` | — | — | Source page numbers | — | 0 | `NSI010004298:p.22; NSI010002...`, `NSI010001934:p.283; NSI01000...`, `NSI010003535:p.20; NSI010003...` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | 19 | `Pensions in 1962 new leva (S...`, `SG_1960 p.283 pre-reform avg...`, `SG_1980 revised avg pension=...` |

### 15. `datasets/01_national_time_series/tables/macro_01_nmp_gdp_accumulation_1948_1991.csv` (`44` rows × `24` columns)
- **Standalone Codebook:** [`macro_01_nmp_gdp_accumulation_1948_1991_codebook.md`](codebooks/01_national_time_series/macro_01_nmp_gdp_accumulation_1948_1991_codebook.md) | **BG Title:** — (provided crops off-page) | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | — | — | Year | — | 0 | `1948`, `1949`, `1950` |
| `flag_accounting_regime` | string | `nominal` | `structural_key` | — | — | Accounting regime flag (MPS NMP vs SNA GDP) | — | 0 | `MPS_NMP_only`, `MPS_and_SNA_GDP_bridge` |
| `flag_currency_regime` | string | `nominal` | `structural_key` | — | — | Currency regime flag (curator-assigned) | — | 0 | `pre_1952_old_lev`, `1952_1961_reform_lev`, `1962_1991_new_lev` |
| `gsp_curr_mln_leva` | numeric | `scale` | `printed_agg_rate` | — | — | Global social product at current prices (million leva) | — | 4 | `2431.0`, `3124.4`, `4945.2` |
| `nmp_curr_mln_leva` | numeric | `scale` | `printed_agg_rate` | — | — | Net material product (national income) at current prices (million leva) | — | 4 | `1576.9`, `1876.6`, `2580.6` |
| `nmp_pc_curr_leva` | integer | `scale` | `printed_agg_rate` | — | — | Net material product per capita at current prices (leva) | — | 36 | `2314`, `2840`, `2998` |
| `nmp_real_idx_1939` | numeric | `scale` | `printed_agg_rate` | — | — | Net material product real volume index (1939 = 100) | — | 14 | `101.3`, `100`, `139.7` |
| `nmp_real_idx_1980` | numeric | `scale` | `printed_agg_rate` | — | — | Net material product real volume index (1980 = 100) | — | 24 | `8.7`, `12.1`, `17.5` |
| `nmp_share_industry_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of industry in national income (%) | — | 4 | `23`, `33`, `29` |
| `nmp_share_construction_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of construction in national income (%) | — | 4 | `4`, `6`, `7` |
| `nmp_share_agriculture_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of agriculture in national income (%) | — | 4 | `58`, `45`, `39` |
| `nmp_share_forestry_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of forestry in national income (%) | — | 4 | `1`, `0`, `0.7` |
| `nmp_share_transport_comms_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of transport and communications in national income (%) | — | 4 | `2`, `3`, `4` |
| `nmp_share_trade_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of trade in national income (%) | — | 4 | `8`, `19`, `17` |
| `nmp_share_other_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of other branches of material production in national income (%) | — | 4 | `4`, `5`, `3` |
| `nmp_use_consumption_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of consumption fund in used national income (%) | — | 4 | `76.2`, `69.7`, `79.7` |
| `nmp_use_accumulation_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of accumulation fund in used national income (%) | — | 4 | `23.8`, `30.3`, `20.3` |
| `gdp_curr_mln_leva` | numeric | `scale` | `printed_agg_rate` | — | — | Gross domestic product at current prices (million leva) | — | 41 | `39579.2`, `45389.8`, `131058.0` |
| `gdp_pc_curr_leva` | integer | `scale` | `printed_agg_rate` | — | — | Gross domestic product per capita at current prices (leva) | — | 37 | `2910`, `3638`, `4072` |
| `gdp_real_growth_prev_yr_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Gross domestic product real change over previous year (%) | — | 42 | `-9.1`, `-11.7` |
| `capital_investments_mln_leva` | numeric | `scale` | `printed_primary` | — | — | Capital investments (million leva) | — | 1 | `365.2`, `371.2`, `464.3` |
| `source_nsi_id` | string | `nominal` | `structural_key` | — | — | NSI source publication identifier | — | 0 | `NSI010003535;NSI010004298;NS...`, `NSI010002657`, `NSI010003535;NSI010004361` |
| `source_pages` | string | `nominal` | `structural_key` | — | — | Source page numbers | — | 0 | `SG_1980 pp.12,138; SG_1990 p...`, `SG_1970 p.88`, `SG_1980 p.12; SG_1991 p.12` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | 0 | `1948 GSP/NMP estimated by St...`, `Only capital investments pub...`, `Retroactively expressed in p...` |

### 16. `datasets/01_national_time_series/tables/politics_01_elections_bkp_mass_orgs_1945_1991.csv` (`323` rows × `13` columns)
- **Standalone Codebook:** [`politics_01_elections_bkp_mass_orgs_1945_1991_codebook.md`](codebooks/01_national_time_series/politics_01_elections_bkp_mass_orgs_1945_1991_codebook.md) | **BG Title:** XXI. Обществено организиране и подпомагане. А. Законодателни избори (SG 1947, pp. 434-437) | **FR Title:** Organisation et assistance publiques. Elections législatives (SG 1947, pp. 434-437)

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `panel_section` | string | `nominal` | `structural_key` | — | — | Panel section identifier | — | 0 | `legislative_elections`, `elected_organs_composition`, `state_organs_and_councils` |
| `year` | integer | `scale` | `structural_key` | — | — | Year | — | 0 | `1945`, `1946`, `1986` |
| `ref_date` | string | `nominal` | `structural_key` | Дата на изборите | Date des élections | Date of elections | — | 0 | `1945-11-18`, `1946-10-27`, `1986-06-08` |
| `entity_code` | string | `nominal` | `structural_key` | — | — | Entity code | — | 0 | `xxvi_national_assembly`, `vi_grand_national_assembly`, `ix_national_assembly` |
| `entity_label_en` | string | `nominal` | `structural_key` | — | — | Entity label in English | — | 0 | `XXVI Ordinary National Assem...`, `VI Grand National Assembly`, `IX National Assembly deputie...` |
| `entity_label_bg` | string | `nominal` | `structural_key` | Народни събрания; Области; Партийна принадлежност | Assemblées Nationales; Régions administratives; Appartenance politique | Entity label in Bulgarian (National Assemblies / Administrative regions / Party affiliation) | — | 0 | `XXVI Обикновено народно събр...`, `VI Велико народно събрание`, `Народни представители (IX НС...` |
| `indicator_code` | string | `nominal` | `structural_key` | — | — | Indicator code | — | 0 | `registered_voters_total`, `registered_voters_urban`, `registered_voters_rural` |
| `indicator_label_en` | string | `nominal` | `structural_key` | — | — | Indicator label in English | — | 0 | `Registered voters (total)`, `Registered voters (urban)`, `Registered voters (rural)` |
| `value` | integer | `scale` | `printed_primary` | Избиратели; Гласували лица; Народни представители | Electeurs; Votants; Députés | Numeric indicator value (electors, voters, deputies) | SG 1947, p. 435: 1) Тук са включени 249 743 гласували неразпределени по пол от гр. София; 2) Тук са включени 313 968 избиратели неразпределени по пол от гр. София. | 0 | `4558332`, `1375384`, `3182948` |
| `unit` | string | `nominal` | `structural_key` | — | — | Unit of measurement | — | 0 | `persons`, `count` |
| `share_pct` | numeric | `scale` | `curator_derived` | Гласували на 100 избиратели (и изчислени дялове) | Votants pour 100 électeurs | Percentage share (%) [D2: Printed turnout/vote percentage where tabulated; exact 100 * count / total_votes where only raw counts are printed] | — | 172 | `30.2`, `69.8`, `54.3` |
| `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier | — | 0 | `NSI010001498_p434-438_pdf452...`, `NSI010001567_p316-319_pdf328...`, `NSI010004058_p14-16_pdf032-0...` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | 258 | `XXVI Ordinary National Assem...`, `Includes 313,968 voters of S...`, `Excludes 313,968 Sofia City ...` |

### 17. `datasets/01_national_time_series/tables/trade_01_foreign_trade_cmea_west_1944_1991.csv` (`39` rows × `21` columns)
- **Standalone Codebook:** [`trade_01_foreign_trade_cmea_west_1944_1991_codebook.md`](codebooks/01_national_time_series/trade_01_foreign_trade_cmea_west_1944_1991_codebook.md) | **BG Title:** X. Външна търговия. 1. Външната търговия на България по години; 2. Внос и износ по държави (SG 1949, pp. 171-173) | **FR Title:** Commerce extérieur. 1. Commerce extérieur de la Bulgarie par années; 2. Importations et exportations par pays (SG 1949, pp. 171-173)

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Години | Années | Years | — | 0 | `1944`, `1945`, `1946` |
| `flag_currency_regime` | string | `nominal` | `structural_key` | — | — | Currency regime flag (curator-assigned) | — | 0 | `pre_1952_lev`, `post_1962_valuta_lev`, `post_1991_floating_lev` |
| `trade_turnover_mln_valuta_leva` | numeric | `scale` | `printed_agg_rate` | Общо — стойност (1000 лв.) | Total — valeur (1000 lv.) | Total trade turnover value (million leva / valuta leva) | — | 0 | `17834.989`, `18052.081`, `32456.019` |
| `exports_mln_valuta_leva` | numeric | `scale` | `printed_primary` | Износ — стойност (1000 лв.) | Exportation — valeur (1000 lv.) | Exports value (million leva / valuta leva) | — | 0 | `11356.702`, `12232.444`, `14941.736` |
| `imports_mln_valuta_leva` | numeric | `scale` | `printed_primary` | Внос — стойност (1000 лв.) | Importation — valeur (1000 lv.) | Imports value (million leva / valuta leva) | — | 0 | `6478.287`, `5819.637`, `17514.283` |
| `trade_balance_mln_valuta_leva` | numeric | `scale` | `curator_derived` | Превес (1000 лв.) | Balance du commerce (1000 lv.) | Balance of trade (million leva / valuta leva) [D2: exports_mln_valuta_leva - imports_mln_valuta_leva] | — | 0 | `4878.415`, `6412.807`, `-2572.547` |
| `bloc_share_basis` | string | `nominal` | `structural_key` | — | — | Denominator basis for country/bloc shares | — | 3 | `total_turnover_pct` |
| `share_socialist_bloc_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of socialist countries in total trade turnover (%) | — | 19 | `89.5`, `84.7`, `84.5` |
| `share_cmea_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of CMEA member countries in total trade turnover (%) | — | 12 | `87.3`, `81.9`, `81.0` |
| `share_ussr_pct` | numeric | `scale` | `printed_agg_rate` | Износ / Внос по държави: СССР — % от стойността | Exportations / Importations par pays: URSS — % de la valeur | Share of USSR in total trade turnover (%) | — | 10 | `0.6`, `90.1`, `74.6` |
| `share_developed_capitalist_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of developed capitalist countries in total trade turnover (%) | — | 22 | `8.8`, `12.2`, `13.2` |
| `share_developing_countries_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of developing countries in total trade turnover (%) | — | 22 | `1.7`, `3.1`, `2.9` |
| `share_eec_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of EEC countries in total trade turnover (%) | — | 23 | `11.8`, `12.3`, `10.2` |
| `share_other_non_cmea_eec_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of other non-CMEA, non-EEC countries in total trade turnover (%) | — | 23 | `12.0`, `13.8`, `13.0` |
| `exports_ussr_mln_lv` | numeric | `scale` | `printed_primary` | Износ: СССР — хиляди лева | Exportations: URSS — milliers de leva | Exports to USSR (million leva) | — | 10 | `112.006`, `11625.766`, `9865.249` |
| `imports_ussr_mln_lv` | numeric | `scale` | `printed_primary` | Внос: СССР — хиляди лева | Importations: URSS — milliers de leva | Imports from USSR (million leva) | — | 10 | `1.093`, `4631.870`, `14341.404` |
| `exports_germany_or_frg_mln_lv` | numeric | `scale` | `printed_primary` | Износ: Германия — хиляди лева | Exportations: Allemagne — milliers de leva | Exports to Germany / FRG (million leva) | — | 10 | `9965.135`, `59.665`, `24.311` |
| `imports_germany_or_frg_mln_lv` | numeric | `scale` | `printed_primary` | Внос: Германия — хиляди лева | Importations: Allemagne — milliers de leva | Imports from Germany / FRG (million leva) | — | 10 | `4675.658`, `368.562`, `63.208` |
| `source_nsi_id` | string | `nominal` | `structural_key` | — | — | NSI source publication identifier | — | 0 | `NSI010001567`, `NSI010004298`, `NSI010002042;NSI010002204` |
| `source_pages` | string | `nominal` | `structural_key` | — | — | Source page numbers | — | 0 | `SG_1947_48:171-173`, `SG_1990:22`, `VT_1962:9,15-17;VT_1965:9,20...` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | 0 | `Pre-1952 old leva (converted...`, `Pre-1952 old leva; geopoliti...`, `Pre-1952 old leva; USSR=74.6...` |

### 18. `datasets/02_censuses_and_surveys/tables/census_01_population_ethnicity_education_1946_1985.csv` (`286` rows × `13` columns)
- **Standalone Codebook:** [`census_01_population_ethnicity_education_1946_1985_codebook.md`](codebooks/02_censuses_and_surveys/census_01_population_ethnicity_education_1946_1985_codebook.md) | **BG Title:** 1. Население според преброяванията (SG 1991, p. 27); Таблица 1. Налично население в Републиката, разпределено по възраст във връзка със семейното положение и вярата (P_22_1946_1949_Kn1, pp. 2-4) | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `census_year` | integer | `scale` | `structural_key` | Години | — | Census years | — | 0 | `1946`, `1956`, `1965` |
| `panel_section` | string | `nominal` | `structural_key` | — | — | Panel section identifier | — | 0 | `sex_residence`, `age_group`, `education_level_age8plus` |
| `universe_scope` | string | `nominal` | `structural_key` | — | — | Population universe scope | — | 0 | `all_population`, `age_8_plus`, `cities_only_population` |
| `category_bg` | string | `nominal` | `structural_key` | В градовете; В селата; Възраст; Семейно положение; Вяра | — | Category label in Bulgarian | — | 0 | `В градовете`, `В селата`, `0-4` |
| `category_en` | string | `nominal` | `structural_key` | — | — | Category label in English | — | 0 | `Urban`, `Rural`, `0-4 years` |
| `total` | integer | `scale` | `printed_agg_rate` | всичко; общо | — | Total population (persons) | — | 0 | `1735188`, `5294161`, `2556071` |
| `male` | integer | `scale` | `printed_primary` | мъже; м | — | Male population (persons) | — | 8 | `888538`, `2628236`, `1276670` |
| `female` | integer | `scale` | `printed_primary` | жени; ж | — | Female population (persons) | — | 8 | `846650`, `2665925`, `1279401` |
| `urban` | integer | `scale` | `printed_primary` | В градовете; Градско | — | Urban population (persons) | — | 73 | `1735188`, `2556071`, `3822824` |
| `rural` | integer | `scale` | `printed_primary` | В селата | — | Rural population (persons) | — | 126 | `5294161`, `5057638`, `4405042` |
| `share_pct` | numeric | `scale` | `printed_agg_rate` | Относителен дял на градското население от общото население на страната | — | Relative share (%) | — | 238 | `24.7`, `33.6`, `46.5` |
| `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier | — | 0 | `NSI010004361_p27_pdf051`, `NSI010001574_p2-7_pdf006-011`, `NSI010001872_p26-27_pdf040-0...` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | 0 | `Census date 31.XII.1946 (de ...`, `Census date 1.XII.1956 (de f...`, `Census date 1.XII.1965 (perm...` |

### 19. `datasets/02_censuses_and_surveys/tables/households_01_budgets_social_groups_1965_1990.csv` (`942` rows × `13` columns)
- **Standalone Codebook:** [`households_01_budgets_social_groups_1965_1990_codebook.md`](codebooks/02_censuses_and_surveys/households_01_budgets_social_groups_1965_1990_codebook.md) | **BG Title:** 39-41. Паричен разход на домакинствата (общо, на работниците, на интелигенцията и служещите) през 1990 г. по видове и месеци (BD_BD_61_1_1965-90_1991, PDF pp. 41-43) | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | — | — | Year | — | 0 | `1965`, `1970`, `1975` |
| `social_group_bg` | string | `nominal` | `structural_key` | домакинствата (общо / на работниците / на интелигенцията и служещите) | — | Social group in Bulgarian | — | 0 | `Общо`, `Работници`, `Интелигенция и служещи` |
| `social_group_en` | string | `nominal` | `structural_key` | — | — | Social group in English | — | 0 | `total_households`, `workers`, `intelligentsia_employees` |
| `budget_side` | string | `nominal` | `structural_key` | — | — | Budget side (income or expenditure) | — | 0 | `income`, `expenditure` |
| `item_level` | string | `nominal` | `structural_key` | — | — | Hierarchy level of budget item | — | 0 | `grand_total`, `subtotal`, `component` |
| `item_bg` | string | `nominal` | `structural_key` | Видове разходи | — | Budget item in Bulgarian | — | 0 | `ОБЩО`, `ОБЩ ДОХОД`, `Работна заплата` |
| `item_en` | string | `nominal` | `structural_key` | — | — | Budget item in English | — | 0 | `Grand total (total income pl...`, `Total income`, `Wages and salaries` |
| `leva_per_household` | integer | `scale` | `printed_agg_rate` | СРЕДНО НА ДОМАКИНСТВО — ЛЕВОВЕ | — | Average per household (leva) | — | 0 | `2486`, `2246`, `1453` |
| `leva_per_capita` | integer | `scale` | `printed_agg_rate` | СРЕДНО НА ЛИЦЕ — ЛЕВОВЕ | — | Average per person (leva) | — | 0 | `691`, `624`, `403` |
| `pct_share` | numeric | `scale` | `printed_agg_rate` | — | — | Percentage share (%) | — | 234 | `100.0`, `64.6`, `0` |
| `source_nsi_id` | string | `nominal` | `structural_key` | — | — | NSI source publication identifier | — | 0 | `NSI010004302`, `NSI010004365` |
| `source_pages` | string | `nominal` | `structural_key` | — | — | Source page numbers | — | 0 | `p. 21 (Tables 11-12)`, `p. 20 (Tables 9-10)`, `p. 22 (Tables 13-14)` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | 0 | `In cash and kind; up to 1981...`, `In cash and kind; 1991 price...`, `In cash and kind; comparable...` |

### 20. `datasets/02_censuses_and_surveys/tables/housing_01_dwellings_utilities_censuses_1956_1985.csv` (`438` rows × `15` columns)
- **Standalone Codebook:** [`housing_01_dwellings_utilities_censuses_1956_1985_codebook.md`](codebooks/02_censuses_and_surveys/housing_01_dwellings_utilities_censuses_1956_1985_codebook.md) | **BG Title:** 1. Жилищни сгради — общ брой и разпределение по вид (конструкция) (p. 1); 2. Жилищни сгради по вид (конструкция) и години на построяване (p. 5); 3. Брой на жилищата, жилищните стаи, жилищната площ, спомагателната площ и живущите... (p. 126); 4. Жилищни сгради по вид благоустройство (p. 19) [P_22_1_1956_1959] | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `census_year` | integer | `scale` | `structural_key` | — | — | Census year | — | 0 | `1956`, `1965`, `1975` |
| `residence` | string | `nominal` | `structural_key` | градове; села; Градове; Села | — | Residence type (total / urban / rural) | — | 0 | `total`, `urban`, `rural` |
| `panel_section` | string | `nominal` | `structural_key` | — | — | Panel section identifier | — | 0 | `housing_stock_summary`, `construction_material`, `period_of_construction` |
| `category_bg` | string | `nominal` | `structural_key` | железобетонни; масивни; паянтови; години на построяване; вид благоустройство | — | Category label in Bulgarian | — | 0 | `Жилищни сгради — общо`, `Общо`, `Железобетонни` |
| `category_en` | string | `nominal` | `structural_key` | — | — | Category label in English | — | 0 | `Residential buildings — tota...`, `Total residential buildings`, `Reinforced concrete` |
| `buildings_n` | integer | `scale` | `printed_primary` | Жилищни сгради — брой | — | Residential buildings (number) | — | 248 | `1533507`, `15330`, `711960` |
| `dwellings_n` | integer | `scale` | `printed_primary` | жилища | — | Dwellings (number) | — | 211 | `540582`, `2063240`, `2002968` |
| `useful_area_m2` | numeric | `scale` | `curator_derived` | жилищна площ — кв. м + спомагателна площ — кв. м (за 1956 г.) | — | Useful area (m2) [D4: Printed useful area (1965-1985); for 1956 bridged via D1 exact sum living_area_m2 + auxiliary_area_m2] | — | 255 | `20604366.4`, `101450112`, `99033764` |
| `living_area_m2` | numeric | `scale` | `printed_primary` | жилищна площ — кв. м | — | Living floor area (m2) | — | 255 | `14438054.6`, `85636346`, `83567757` |
| `inhabitants_n` | integer | `scale` | `printed_primary` | живущи лица | — | Inhabitants (persons) | — | 233 | `2419609`, `8078094`, `8000443` |
| `share_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Percentage share (%) | — | 376 | `95.4`, `99.8`, `100.0` |
| `per_capita_or_rate` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita area or occupancy rate | — | 401 | `10.1`, `1.7`, `3.9` |
| `rate_unit` | string | `nominal` | `structural_key` | — | — | Unit for per capita area or occupancy rate | — | 401 | `m2_per_capita`, `persons_per_room`, `persons_per_dwelling` |
| `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier | — | 0 | `NSI010001878_p1_pdf013`, `NSI010001878_p126_pdf138`, `NSI010001878_p5_pdf017` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | 0 | `1 Dec 1956 Housing Census, T...`, `1 Dec 1965 Housing Census (S...`, `1 Dec 1965 Census (1975 Cens...` |

### 21. `datasets/02_censuses_and_surveys/tables/living_standards_02_wage_income_inequality_1989.csv` (`223` rows × `13` columns)
- **Standalone Codebook:** [`living_standards_02_wage_income_inequality_1989_codebook.md`](codebooks/02_censuses_and_surveys/living_standards_02_wage_income_inequality_1989_codebook.md) | **BG Title:** — (provided crops off-page or blank) | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | — | — | Year | — | 0 | `1989`, `1980`, `1984` |
| `panel` | string | `nominal` | `structural_key` | — | — | Panel identifier | — | 0 | `A_monthly_wage_brackets_dec1...`, `B_social_minimum_1989`, `C_monthly_pension_brackets_1...` |
| `subgroup_en` | string | `nominal` | `structural_key` | — | — | Subgroup label in English | — | 0 | `total_personnel`, `workers`, `specialists` |
| `bracket_bg` | string | `nominal` | `structural_key` | — | — | Wage, income, or pension bracket in Bulgarian | — | 0 | `Общо`, `До 160`, `161-180` |
| `bracket_en` | string | `nominal` | `structural_key` | — | — | Wage, income, or pension bracket in English | — | 0 | `Total`, `Up to 160 leva`, `161-180 leva` |
| `lower_leva` | integer | `scale` | `structural_key` | — | — | Lower bound of bracket (leva) | — | 52 | `0`, `161`, `181` |
| `upper_leva` | integer | `scale` | `structural_key` | — | — | Upper bound of bracket (leva) | — | 75 | `160`, `180`, `200` |
| `count_or_share_value` | numeric | `scale` | `printed_agg_rate` | — | — | Distribution share or leva amount | — | 0 | `100.0`, `9.3`, `6.8` |
| `value_unit` | string | `nominal` | `structural_key` | — | — | Unit of measurement | — | 0 | `percent`, `leva_per_capita_per_month`, `leva_per_household_per_month` |
| `pct_share` | numeric | `scale` | `printed_agg_rate` | — | — | Percentage share (%) | — | 28 | `100.0`, `9.3`, `6.8` |
| `source_nsi_id` | string | `nominal` | `structural_key` | — | — | NSI source publication identifier | — | 0 | `NSI010004298` |
| `source_pages` | string | `nominal` | `structural_key` | — | — | Source page numbers | — | 0 | `p. 81 (PDF p. 103)`, `p. 84 (PDF p. 106)`, `p. 85 (PDF p. 109)` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | 0 | `SG 1990 Ch. IV Table 6 (p. 8...`, `SG 1990 Ch. IV Table 8 (p. 8...`, `SG 1990 Ch. IV Table 13 (p. ...` |

### 22. `datasets/02_censuses_and_surveys/tables/sociology_01_town_and_village_1986.csv` (`625` rows × `12` columns)
- **Standalone Codebook:** [`sociology_01_town_and_village_1986_codebook.md`](codebooks/02_censuses_and_surveys/sociology_01_town_and_village_1986_codebook.md) | **BG Title:** Таблица 1. Разпределение на изследваните лица по социални групи (p. 288); Степен на образование (p. 60); Разпределение на заетите лица по сфери на обществена дейност и според занятието (pp. 35-36) [P_22_1985_III_1988] | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `survey_year` | integer | `scale` | `structural_key` | 1968 г.; 1986 г. | — | Survey year | — | 0 | `1986`, `1968`, `1962` |
| `panel_section` | string | `nominal` | `structural_key` | — | — | Panel section identifier | — | 0 | `social_class_structure`, `education_attainment`, `employment_spheres_and_occup...` |
| `row_group_bg` | string | `nominal` | `structural_key` | Социални групи; Степен на образование; Изследвани лица | — | Row group label in Bulgarian | — | 0 | `Основни социални групи`, `Подгрупи по квалификация`, `Изследвани лица (16+ г.)` |
| `row_group_en` | string | `nominal` | `structural_key` | — | — | Row group label in English | — | 0 | `Main social groups`, `Qualification subgroups`, `All respondents (aged 16+)` |
| `category_bg` | string | `nominal` | `structural_key` | Социални групи; Степен на образование; Материално производство / Социално управление | — | Category label in Bulgarian | — | 0 | `Общо`, `1. Работници`, `2. Селскостопански работници` |
| `category_en` | string | `nominal` | `structural_key` | — | — | Category label in English | — | 0 | `Total respondents`, `1. Workers`, `2. Agricultural and forestry...` |
| `subgroup_bg` | string | `nominal` | `structural_key` | общо; град; село; мъже; жени | — | Subgroup label in Bulgarian (total / urban / rural / men / women) | — | 0 | `Общо`, `Град`, `Село` |
| `subgroup_en` | string | `nominal` | `structural_key` | — | — | Subgroup label in English | — | 0 | `Total`, `Urban`, `Rural` |
| `share_pct` | numeric | `scale` | `printed_agg_rate` | Проценти; (в проценти) | — | Share (in percent) | — | 4 | `100.0`, `50.38`, `23.28` |
| `unit` | string | `nominal` | `structural_key` | Проценти; (в проценти) | — | Unit of measurement | — | 0 | `percent` |
| `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier | — | 0 | `NSI010004148_p288_pdf289`, `NSI010004148_p60_pdf061`, `NSI010004148_p35_pdf036` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | 0 | `Town and Village 86 empirica...`, `Town and Village 68 vs 86 co...` |

### 23. `datasets/03_regions/tables/cities_01_urban_population_1946_1991.csv` (`52` rows × `12` columns)
- **Standalone Codebook:** [`cities_01_urban_population_1946_1991_codebook.md`](codebooks/03_regions/cities_01_urban_population_1946_1991_codebook.md) | **BG Title:** 6. Население на градовете 1920–1956 г. (SG 1959, p. 24); 6. НАСЕЛЕНИЕ НА 31.12.1991 Г. ПО ГРАДОВЕ И ПОЛ (DN_21_2_1991_1993, PDF p. 195) | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `city_bg` | string | `nominal` | `structural_key` | Градове | — | City name in Bulgarian | — | 0 | `София`, `Пловдив`, `Варна` |
| `city_en` | string | `nominal` | `structural_key` | — | — | City name in English | — | 0 | `Sofia`, `Plovdiv`, `Varna` |
| `oblast_1987_en` | string | `nominal` | `structural_key` | ОБЛАСТ ГРАД СОФИЯ; БУРГАСКА ОБЛАСТ | — | 1987 oblast name in English | — | 0 | `Sofia City`, `Plovdiv`, `Varna` |
| `pop_1946` | integer | `scale` | `printed_primary` | Налично население според преброяванията на фактическа територия: 1946 | — | De facto census population on actual territory: 1946 | — | 0 | `366801`, `126563`, `76954` |
| `pop_1956` | integer | `scale` | `printed_primary` | Население на 31.12.1991 г.: 1956 (общо) | — | Population: 1956 (total) | — | 0 | `644727`, `161836`, `120345` |
| `pop_1965` | integer | `scale` | `printed_primary` | Население на 31.12.1991 г.: 1965 (общо) | — | Population: 1965 (total) | — | 0 | `802388`, `222947`, `180633` |
| `pop_1975` | integer | `scale` | `printed_primary` | Население на 31.12.1991 г.: 1975 (общо) | — | Population: 1975 (total) | — | 0 | `968211`, `300185`, `253039` |
| `pop_1985` | integer | `scale` | `printed_primary` | Население на 31.12.1991 г.: 1985 (общо) | — | Population: 1985 (total) | — | 0 | `1121763`, `343064`, `302816` |
| `pop_1990` | integer | `scale` | `printed_primary` | Население на 31.12.1991 г.: 1990 (общо) | — | Population: 1990 (total) | — | 0 | `1141142`, `379083`, `314913` |
| `pop_1991` | integer | `scale` | `printed_primary` | Население на 31.12.1991 г.: 1991 (общо) | — | Population as of 31.12.1991 (total) | — | 0 | `1140795`, `379112`, `316231` |
| `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier | — | 0 | `NSI010001872_p24_pdf038;NSI0...`, `NSI010001872_p23_pdf037;NSI0...` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | 0 | `All cities with end-of-year ...` |

### 24. `datasets/03_regions/tables/oblasti_01_9_oblasti_panel_1987_1991.csv` (`45` rows × `25` columns)
- **Standalone Codebook:** [`oblasti_01_9_oblasti_panel_1987_1991_codebook.md`](codebooks/03_regions/oblasti_01_9_oblasti_panel_1987_1991_codebook.md) | **BG Title:** 1. Общини и населени места на 31.12.1987 година (p. 448); ...и естествен прираст на населението през 1987 година (p. 457); 1. Средна годишна заплата на работниците и служещите през 1987 г. по отрасли (p. 465) [SG 1988] | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | — | — | Year | — | 0 | `1987`, `1988`, `1989` |
| `oblast_code` | string | `nominal` | `structural_key` | — | — | Oblast code (curator-assigned) | — | 0 | `OBL01`, `OBL02`, `OBL03` |
| `oblast_bg` | string | `nominal` | `structural_key` | Области | — | Oblasts (Bulgarian) | — | 0 | `Гр. София`, `Бургаска`, `Варненска` |
| `oblast_en` | string | `nominal` | `structural_key` | — | — | Oblasts (English) | — | 0 | `Sofia City`, `Burgas`, `Varna` |
| `municipalities_n` | integer | `scale` | `printed_primary` | Общини | — | Municipalities (number) | — | 0 | `24`, `21`, `30` |
| `area_km2` | numeric | `scale` | `printed_primary` | — | — | Territory area (km2) | — | 0 | `1310.8`, `14656.7`, `11928.6` |
| `pop_total` | integer | `scale` | `printed_agg_rate` | — | — | Total population (persons) | — | 0 | `1209562`, `873905`, `981274` |
| `pop_urban` | integer | `scale` | `printed_primary` | — | — | Urban population (persons) | — | 0 | `1154774`, `578229`, `675246` |
| `pop_rural` | integer | `scale` | `printed_primary` | — | — | Rural population (persons) | — | 0 | `54788`, `295676`, `306028` |
| `pop_density_per_km2` | numeric | `scale` | `printed_agg_rate` | — | — | Population density (persons per km2) | — | 0 | `922.8`, `59.6`, `82.3` |
| `marriages_per_1000` | numeric | `scale` | `printed_agg_rate` | Брачност на 1000 човека от населението | — | Marriage rate per 1,000 population | — | 0 | `7.5`, `7.3`, `7.7` |
| `birth_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | Раждаемост на 1000 човека от населението | — | Birth rate per 1,000 population | — | 0 | `12.2`, `14.0`, `13.7` |
| `death_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | Смъртност на 1000 човека от населението | — | Death rate per 1,000 population | — | 0 | `9.5`, `11.3`, `11.1` |
| `natural_increase_per_1000` | numeric | `scale` | `printed_agg_rate` | Естествен прираст на 1000 човека от населението | — | Natural increase per 1,000 population | — | 0 | `2.7`, `2.6`, `-3.9` |
| `infant_mortality_per_1000` | numeric | `scale` | `printed_agg_rate` | Детска смъртност на 1000 живородени деца | — | Infant mortality per 1,000 live-born children | — | 0 | `12.6`, `15.8`, `15.2` |
| `employed_total_n` | integer | `scale` | `printed_primary` | — | — | Employed persons / workers and employees: total (persons) | — | 0 | `573534`, `403270`, `444767` |
| `employed_industry_n` | integer | `scale` | `printed_primary` | — | — | Employed persons / workers and employees: industry (persons) | — | 0 | `165568`, `135183`, `139824` |
| `unemployed_registered_n` | integer | `scale` | `printed_primary` | — | — | Registered unemployed (persons) | — | 36 | `43736`, `39285`, `40904` |
| `avg_annual_wage_workers_employees_leva` | integer | `scale` | `printed_agg_rate` | Средна годишна заплата на работниците и служещите (Левове): Общо | — | Average annual wage of workers and employees: total (leva) | — | 0 | `3199`, `2762`, `2713` |
| `retail_trade_mln_leva` | numeric | `scale` | `printed_primary` | — | — | Retail trade turnover (million leva) | — | 0 | `3117.607`, `1736.310`, `1908.503` |
| `hospital_beds_n` | integer | `scale` | `printed_primary` | — | — | Hospital beds (number) | — | 0 | `13429`, `6993`, `9048` |
| `physicians_per_10000` | integer | `scale` | `printed_agg_rate` | — | — | Physicians per 10,000 population | — | 9 | `28`, `20`, `23` |
| `students_general_n` | integer | `scale` | `printed_primary` | — | — | Students in general education schools (number) | — | 0 | `162695`, `130007`, `149053` |
| `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier | — | 0 | `NSI010004118_p448_pdf502;NSI...`, `NSI010004248_p440_pdf501;NSI...`, `NSI010004298_p406_pdf452;NSI...` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | 0 | `End-of-year permanent popula...` |

### 25. `datasets/03_regions/tables/okruzi_01_28_okruzi_panel_1960_1986.csv` (`196` rows × `25` columns)
- **Standalone Codebook:** [`okruzi_01_28_okruzi_panel_1960_1986_codebook.md`](codebooks/03_regions/okruzi_01_28_okruzi_panel_1960_1986_codebook.md) | **BG Title:** 1. ТЕРИТОРИЯ, ОБЩИНИ И НАСЕЛЕНИ МЕСТА НА 31.XII.1970 ГОДИНА (p. 1); 5. НАСЕЛЕНИЕ В ГРАДОВЕТЕ И СЕЛАТА КЪМ КРАЯ НА ГОДИНАТА (pp. 6-7); 7. БРАЧНОСТ, РАЖДАЕМОСТ, СМЪРТНОСТ И ЕСТЕСТВЕН ПРИРАСТ НА НАСЕЛЕНИЕТО (p. 10) [Ok_115_1960-70_1971] | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `year` | integer | `scale` | `structural_key` | Години | — | Years | — | 0 | `1960`, `1965`, `1970` |
| `okrug_code` | string | `nominal` | `structural_key` | — | — | Okrug code (curator-assigned) | — | 0 | `SOF_C`, `BLG`, `BGS` |
| `okrug_bg` | string | `nominal` | `structural_key` | Окръзи | — | Okrugs (Bulgarian) | — | 0 | `Гр. София`, `Благоевград`, `Бургас` |
| `okrug_en` | string | `nominal` | `structural_key` | — | — | Okrugs (English) | — | 0 | `Sofia City`, `Blagoevgrad`, `Burgas` |
| `area_km2` | numeric | `scale` | `printed_primary` | Територия — км2 | — | Territory (km2) | — | 0 | `1038.1`, `6464.3`, `7326.4` |
| `pop_total` | integer | `scale` | `printed_agg_rate` | — | — | Total population (persons) | — | 0 | `766386`, `295152`, `366511` |
| `pop_urban` | integer | `scale` | `printed_agg_rate` | В градовете: общо | — | Population in towns: total (persons) | — | 0 | `692377`, `88049`, `146936` |
| `pop_rural` | integer | `scale` | `printed_agg_rate` | В селата: общо | — | Population in villages: total (persons) | — | 0 | `74009`, `207103`, `219575` |
| `pop_density_per_km2` | numeric | `scale` | `printed_agg_rate` | — | — | Population density (persons per km2) | — | 0 | `738.3`, `45.7`, `50.0` |
| `marriages_per_1000` | numeric | `scale` | `printed_agg_rate` | Брачност на 1000 души от населението | — | Marriage rate per 1,000 population | — | 0 | `8.2`, `9.2`, `8.9` |
| `birth_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | Раждаемост на 1000 души от населението | — | Birth rate per 1,000 population | — | 0 | `13.4`, `25.3`, `19.4` |
| `death_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | Смъртност на 1000 души от населението | — | Death rate per 1,000 population | — | 0 | `6.3`, `6.7`, `7.9` |
| `natural_increase_per_1000` | numeric | `scale` | `printed_agg_rate` | Естествен прираст на 1000 души от населението | — | Natural increase per 1,000 population | — | 0 | `7.1`, `18.6`, `11.5` |
| `infant_mortality_per_1000` | numeric | `scale` | `printed_agg_rate` | Детска смъртност на 1000 живородени деца | — | Infant mortality per 1,000 live-born children | — | 0 | `31.2`, `39.9`, `51.9` |
| `workers_employees_total` | integer | `scale` | `printed_primary` | — | — | Workers and employees: total (persons) | — | 0 | `323960`, `45632`, `77022` |
| `workers_employees_industry` | integer | `scale` | `printed_primary` | — | — | Workers and employees: industry (persons) | — | 0 | `141718`, `13666`, `29522` |
| `avg_annual_wage_leva` | integer | `scale` | `printed_agg_rate` | — | — | Average annual wage of workers and employees (leva) | — | 0 | `999`, `883`, `967` |
| `retail_trade_mln_leva` | numeric | `scale` | `printed_primary` | — | — | Retail trade turnover (million leva) | — | 0 | `432.331`, `73.814`, `106.932` |
| `retail_trade_per_capita_leva` | integer | `scale` | `printed_agg_rate` | — | — | Retail trade turnover per capita (leva) | — | 0 | `569`, `251`, `293` |
| `students_general_n` | integer | `scale` | `printed_primary` | — | — | Students in general education schools (number) | — | 0 | `123975`, `53014`, `59616` |
| `cinemas_n` | integer | `scale` | `printed_primary` | — | — | Cinemas (number) | — | 0 | `46`, `68`, `81` |
| `hospital_beds_n` | integer | `scale` | `printed_primary` | — | — | Hospital beds (number) | — | 0 | `7025`, `1379`, `1698` |
| `pop_per_physician` | integer | `scale` | `printed_agg_rate` | — | — | Population per physician (persons) | — | 56 | `399`, `1134`, `909` |
| `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier | — | 0 | `NSI010002762_p1_pdf015; NSI0...`, `NSI010003176_p433_pdf489; NS...`, `NSI010003618_p458_pdf514; NS...` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | 0 | `Harmonized to 28-Okrug bound...`, `area_km2 per harmonized 1970...`, `End-year population and terr...` |

### 26. `datasets/03_regions/tables/region_crosswalk_1946_1991.csv` (`28` rows × `16` columns)
- **Standalone Codebook:** [`region_crosswalk_1946_1991_codebook.md`](codebooks/03_regions/region_crosswalk_1946_1991_codebook.md) | **BG Title:** 1. Общини и населени места на 31.12.1985 / 31.12.1986 / 31.12.1987 година (SG 1986 p. 450; SG 1987 p. 458; SG 1988 p. 448); 5. Общини, населени места и налично население към 1. XII. 1956 г. по окръзи и околии (SG 1959 p. 21) | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `okrug_code` | string | `nominal` | `structural_key` | — | — | Okrug code (curator-assigned) | — | 0 | `SOF_C`, `BLG`, `BGS` |
| `okrug_bg` | string | `nominal` | `structural_key` | Окръзи | — | Okrugs (Bulgarian) | — | 0 | `Гр. София`, `Благоевград`, `Бургас` |
| `okrug_en` | string | `nominal` | `structural_key` | — | — | Okrugs (English) | — | 0 | `Sofia City`, `Blagoevgrad`, `Burgas` |
| `area_km2` | numeric | `scale` | `structural_key` | — | — | Okrug area (km2) | — | 0 | `1310.8`, `6484.2`, `7701.6` |
| `pop_1985_end` | integer | `scale` | `structural_key` | — | — | End-of-1985 population (persons) | — | 0 | `1199405`, `346266`, `449314` |
| `pop_1986_end` | integer | `scale` | `structural_key` | — | — | End-of-1986 population (persons) | — | 0 | `1203553`, `349546`, `450516` |
| `oblast_code_1987` | string | `nominal` | `structural_key` | — | — | 1987 oblast code (curator-assigned) | — | 0 | `OBL_SOF_C`, `OBL_SOF`, `OBL_BGS` |
| `oblast_bg_1987` | string | `nominal` | `structural_key` | Области | — | 1987 oblasts (Bulgarian) | — | 0 | `Гр. София`, `Софийска`, `Бургаска` |
| `oblast_en_1987` | string | `nominal` | `structural_key` | — | — | 1987 oblasts (English) | — | 0 | `Sofia City`, `Sofia Oblast`, `Burgas Oblast` |
| `oblast_area_km2_1987` | numeric | `scale` | `structural_key` | — | — | 1987 oblast area (km2) | — | 0 | `1310.8`, `18978.5`, `14656.7` |
| `oblast_pop_1987_end` | integer | `scale` | `structural_key` | — | — | 1987 oblast end-of-year population (persons) | — | 0 | `1209562`, `1017214`, `873905` |
| `mapping_type` | string | `nominal` | `structural_key` | — | — | Okrug-to-oblast nesting mapping type (curator-assigned) | — | 0 | `exact_1to1_nesting`, `split_minor` |
| `pre1959_okrug_bg` | string | `nominal` | `structural_key` | Окръзи (към 1. XII. 1956 г.) | — | Pre-1959 okrug name in Bulgarian | — | 0 | `София - града`, `Благоевград`, `Бургас` |
| `pre1959_okrug_en` | string | `nominal` | `structural_key` | — | — | Pre-1959 okrug name in English | — | 0 | `Sofia City`, `Blagoevgrad`, `Burgas` |
| `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier | — | 0 | `NSI010004058_p458_pdf516; NS...` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | 0 | `Exact 1-to-1 nesting into So...`, `Exact 1-to-1 nesting into Bu...`, `Exact 1-to-1 nesting into Va...` |

### 27. `datasets/04_international/tables/intl_01_cmea_oecd_macro_living_standards_1960_1990.csv` (`240` rows × `23` columns)
- **Standalone Codebook:** [`intl_01_cmea_oecd_macro_living_standards_1960_1990_codebook.md`](codebooks/04_international/intl_01_cmea_oecd_macro_living_standards_1960_1990_codebook.md) | **BG Title:** I. ТЕРИТОРИЯ И НАСЕЛЕНИЕ. 3. Население към средата на годината (p. 595); II. ПРОМИШЛЕНОСТ. 2. Електроенергия (p. 608); 10. Стомана (p. 614); 17. Цимент (p. 618) [SG 1980] | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `country_code_iso3` | string | `nominal` | `structural_key` | — | — | ISO 3166-1 alpha-3 country code (curator-assigned) | — | 0 | `BGR`, `SUN`, `DDR` |
| `country_bg` | string | `nominal` | `structural_key` | Страни | — | Countries (Bulgarian) | — | 0 | `България`, `СССР`, `ГДР` |
| `country_en` | string | `nominal` | `structural_key` | — | — | Countries (English) | — | 0 | `Bulgaria`, `USSR`, `East Germany (GDR)` |
| `bloc` | string | `nominal` | `structural_key` | — | — | Geopolitical / economic bloc (curator-assigned) | — | 0 | `CMEA`, `Non_Aligned_Socialist`, `OECD_West` |
| `year` | integer | `scale` | `structural_key` | 1960; 1965; 1970; 1975; ... | — | Year | — | 0 | `1960`, `1970`, `1975` |
| `population_mid_ths` | integer | `scale` | `printed_primary` | Население към средата на годината (Милиони) | — | Mid-year population (thousands, scaled from printed millions) | — | 0 | `7870`, `8490`, `8720` |
| `industrial_output_idx_1980` | integer | `scale` | `printed_agg_rate` | — | — | Industrial output index (1980 = 100) | — | 101 | `100`, `124`, `141` |
| `electricity_mln_kwh` | integer | `scale` | `printed_primary` | Електроенергия (Милиони киловатчасове) | — | Electricity production (million kWh) | — | 3 | `4657`, `19513`, `25235` |
| `electricity_per_capita_kwh` | integer | `scale` | `curator_derived` | — | — | Electricity production per capita (kWh, derived from total and mid-year population) [D2: 1000 * electricity_mln_kwh / pop_mid_ths] | — | 3 | `592`, `2298`, `2894` |
| `steel_ths_t` | integer | `scale` | `printed_primary` | Стомана (Хиляди тонове) | — | Steel production (thousand tonnes) | — | 49 | `253`, `1800`, `2265` |
| `steel_per_capita_kg` | integer | `scale` | `curator_derived` | — | — | Steel production per capita (kg, derived from total and mid-year population) [D2: 1000 * steel_ths_t / pop_mid_ths] | — | 49 | `32`, `212`, `260` |
| `cement_ths_t` | integer | `scale` | `printed_primary` | Цимент (Хиляди тонове) | — | Cement production (thousand tonnes) | — | 4 | `1586`, `3668`, `4358` |
| `wheat_yield_kg_ha` | integer | `scale` | `printed_agg_rate` | — | — | Wheat yield (kg per hectare) | — | 90 | `3290`, `3970`, `2870` |
| `meat_ths_t` | integer | `scale` | `printed_primary` | — | — | Meat production (thousand tonnes) | — | 60 | `553`, `651`, `723` |
| `meat_per_capita_kg` | numeric | `scale` | `curator_derived` | — | — | Meat production per capita (kg, derived from total and mid-year population) [D2: 1000 * meat_ths_t / pop_mid_ths] | — | 60 | `63.4`, `73.5`, `80.7` |
| `milk_ths_t` | integer | `scale` | `printed_primary` | — | — | Milk production (thousand tonnes) | — | 73 | `1805`, `2217`, `2537` |
| `milk_per_capita_kg` | numeric | `scale` | `curator_derived` | — | — | Milk production per capita (kg, derived from total and mid-year population) [D2: 1000 * milk_ths_t / pop_mid_ths] | — | 73 | `207.0`, `250.2`, `283.1` |
| `imports_mln_usd` | integer | `scale` | `printed_primary` | — | — | Imports (million USD) | — | 64 | `1831`, `5398`, `9631` |
| `exports_mln_usd` | integer | `scale` | `printed_primary` | — | — | Exports (million USD) | — | 64 | `2004`, `4682`, `10351` |
| `calories_per_capita_day` | integer | `scale` | `printed_agg_rate` | — | — | Calories per capita per day | — | 152 | `3630`, `3634`, `3683` |
| `animal_calories_per_capita_day` | integer | `scale` | `printed_agg_rate` | — | — | Animal-origin calories per capita per day | — | 152 | `759`, `857`, `909` |
| `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier | — | 0 | `NSI010003535_p595_pdf652; NS...`, `NSI010004437_p372_pdf404; NS...`, `NSI010003535_p596_pdf653; NS...` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | 0 | `Secondary UN/FAO/CMEA compil...` |

### 28. `datasets/04_international/tables/intl_02_world_vital_stats_comparative_1960_1990.csv` (`396` rows × `17` columns)
- **Standalone Codebook:** [`intl_02_world_vital_stats_comparative_1960_1990_codebook.md`](codebooks/04_international/intl_02_world_vital_stats_comparative_1960_1990_codebook.md) | **BG Title:** I. ТЕРИТОРИЯ И НАСЕЛЕНИЕ. 3. Население към средата на годината (p. 595); 6. Раждаемост (p. 601); 7. Смъртност (p. 602); 8. Детска смъртност (p. 603) [SG 1980] | **FR Title:** —

| Column | Type | Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Official Source Definition | Missing | Examples |
|---|---|---|---|---|---|---|---|---:|---|
| `country_code_iso3` | string | `nominal` | `structural_key` | — | — | ISO 3166-1 alpha-3 country code (curator-assigned) | — | 0 | `AUS`, `AUT`, `ALB` |
| `country_bg` | string | `nominal` | `structural_key` | Страни | — | Countries (Bulgarian) | — | 0 | `Австралия`, `Австрия`, `Албания` |
| `country_en` | string | `nominal` | `structural_key` | — | — | Countries (English) | — | 0 | `Australia`, `Austria`, `Albania` |
| `bloc` | string | `nominal` | `structural_key` | — | — | Geopolitical / economic bloc (curator-assigned) | — | 0 | `OECD_West`, `Non_Aligned_Socialist`, `CMEA` |
| `year` | integer | `scale` | `structural_key` | 1960; 1965; 1970; 1975; ... | — | Year | — | 0 | `1960`, `1965`, `1970` |
| `pop_mid_ths` | integer | `scale` | `printed_primary` | Население към средата на годината (Милиони) | — | Mid-year population (thousands, scaled from printed millions) | — | 9 | `10280`, `11390`, `12510` |
| `birth_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | Живородени на 1 000 души от населението | — | Live births per 1,000 population | — | 16 | `22.4`, `19.7`, `20.6` |
| `death_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | Умрели на 1 000 души от населението | — | Deaths per 1,000 population | — | 17 | `8.6`, `8.8`, `9.0` |
| `natural_increase_per_1000` | numeric | `scale` | `curator_derived` | — | — | Natural increase per 1,000 population (birth rate minus death rate) [D2: birth_rate_per_1000 - death_rate_per_1000] | — | 22 | `13.8`, `10.9`, `11.6` |
| `infant_mortality_per_1000` | numeric | `scale` | `printed_agg_rate` | Умрели деца на възраст до 1 година на 1 000 живородени | — | Deaths of children under age 1 year per 1,000 live births | — | 70 | `20.2`, `18.5`, `17.9` |
| `marriage_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | — | — | Marriage rate per 1,000 population | — | 93 | `7.3`, `8.3`, `9.3` |
| `divorce_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | — | — | Divorce rate per 1,000 population | — | 145 | `0.65`, `0.75`, `0.98` |
| `life_exp_period` | string | `nominal` | `structural_key` | — | — | Life expectancy reference period | — | 258 | `1960-62`, `1965-67`, `1987` |
| `life_exp_male` | numeric | `scale` | `printed_agg_rate` | — | — | Life expectancy at birth, male (years) | — | 258 | `67.92`, `67.63`, `73.03` |
| `life_exp_female` | numeric | `scale` | `printed_agg_rate` | — | — | Life expectancy at birth, female (years) | — | 258 | `74.18`, `74.15`, `79.46` |
| `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier | — | 0 | `NSI010003535_p595_pdf652; NS...`, `NSI010004437_p372_pdf404; NS...`, `NSI010004437_p372_pdf404` |
| `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | 0 | `Secondary UN Demographic Yea...` |
