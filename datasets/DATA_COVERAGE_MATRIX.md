# Data Coverage Matrix — DOI #3: People's Republic of Bulgaria (`1943–1991`, `v0.9.1-alpha`)

Summary of thematic, temporal, and geographic coverage across all **`28` primary CSV tables** in `bulgaria-statistics-prb-1943-1991`. For the complete 83-volume NSI source inventory and variable-level Master Panel provenance, see [`PROVENANCE_AND_EXCLUSIONS.md`](PROVENANCE_AND_EXCLUSIONS.md) and [`master_panel_provenance.csv`](master_panel_provenance.csv).

| Layer | File | Theme | Years Covered | Geographic Unit | Rows | Cols | NSI Source Volumes |
| :--- | :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| **L01** | `prb_master_panel_1943_1991.csv` | National Master Panel | 1943–1991 | PRB (National) | 49 | 127 | Compiled from Layer 01 tables (`master_panel_provenance.csv`) |
| **L01** | `agriculture_01_collectivization_yields_1944_1991.csv` | Agriculture and Collectivization | 1944–1991 | PRB (National) | 39 | 24 | `5` volumes (`NSI010001934`–`NSI010004437`) |
| **L01** | `culture_01_press_books_cinemas_chitalishta_tv_1944_1991.csv` | Culture, Press and Media | 1944–1991 | PRB (National) | 45 | 24 | `13` volumes (`NSI010001774`–`NSI010004437`) |
| **L01** | `demography_01_population_vital_1943_1991.csv` | Demography and Vital Events | 1943–1991 | PRB (National, Urban/Rural) | 49 | 24 | `6` volumes (`NSI010001498`–`NSI010004437`) |
| **L01** | `demography_02_life_expectancy_fertility_1946_1991.csv` | Life Tables and Fertility | 1946–1991 | PRB (National, Urban/Rural) | 65 | 34 | `12` volumes (`NSI010002039`–`NSI010004445`) |
| **L01** | `economy_01_prices_retail_trade_1952_1991.csv` | Prices and Retail Trade | 1952–1991 | PRB (National) | 40 | 18 | `17` volumes (`NSI010001991`–`NSI010004437`) |
| **L01** | `education_01_schools_universities_1944_1991.csv` | Education and Universities | 1944–1991 | PRB (National) | 47 | 26 | `14` volumes (`NSI010001567`–`NSI010004437`) |
| **L01** | `health_01_hospitals_doctors_morbidity_1944_1991.csv` | Public Health and Morbidity | 1944–1991 | PRB (National) | 47 | 25 | `13` volumes (`NSI010001774`–`NSI010004437`) |
| **L01** | `health_02_causes_of_death_1960_1991.csv` | Causes of Death (ICD-5/7/8/9) | 1960–1991 | PRB (National) | 32 | 21 | `31` volumes (`NSI010001991`–`NSI010004448`) |
| **L01** | `industry_01_output_energy_physical_1944_1991.csv` | Industry and Energy | 1944–1991 | PRB (National) | 40 | 19 | `5` volumes (`NSI010001934`–`NSI010004437`) |
| **L01** | `justice_01_crime_convictions_juveniles_1944_1991.csv` | Crime and Criminal Justice | 1944–1991 | PRB (National) | 48 | 33 | `18` volumes (`NSI010002575`–`NSI010004443`) |
| **L01** | `labor_01_employment_wages_sectors_1948_1991.csv` | Employment and Wages | 1948–1991 | PRB (National) | 42 | 36 | `7` volumes (`NSI010001934`–`NSI010004437`) |
| **L01** | `labor_02_female_employment_pensions_1948_1991.csv` | Female Labor and Pensions | 1948–1991 | PRB (National) | 44 | 39 | `15` volumes (`NSI010001872`–`NSI010004437`) |
| **L01** | `living_standards_01_consumption_durables_savings_1952_1991.csv` | Living Standards and Durables | 1952–1991 | PRB (National) | 40 | 25 | `5` volumes (`NSI010001934`–`NSI010004437`) |
| **L01** | `macro_01_nmp_gdp_accumulation_1948_1991.csv` | Macroeconomy (NMP and SNA GDP) | 1948–1991 | PRB (National) | 44 | 24 | `6` volumes (`NSI010001934`–`NSI010004437`) |
| **L01** | `politics_01_elections_bkp_mass_orgs_1945_1991.csv` | Elections, BKP and Mass Orgs | 1945–1991 | PRB (National) | 323 | 13 | `11` volumes (`NSI010001498`–`NSI010004118`) |
| **L01** | `trade_01_foreign_trade_cmea_west_1944_1991.csv` | Foreign Trade (CMEA and West) | 1944–1991 | PRB (National) | 39 | 21 | `9` volumes (`NSI010001567`–`NSI010002204`) |
| **L02** | `census_01_population_ethnicity_education_1946_1985.csv` | Population Censuses (5 Waves) | 1946, 1956, 1965, 1975, 1985 | PRB (National / Cities) | 286 | 13 | `12` volumes (`NSI010001574`–`NSI010004361`) |
| **L02** | `households_01_budgets_social_groups_1965_1990.csv` | Household Budgets | 1965–1991 | PRB (3 Social Groups) | 942 | 13 | `NSI010004302`, `NSI010004365` |
| **L02** | `housing_01_dwellings_utilities_censuses_1956_1985.csv` | Housing and Utilities Censuses | 1956, 1965, 1975, 1985 | PRB (Urban/Rural) | 438 | 15 | `10` volumes (`NSI010001878`–`NSI010004437`) |
| **L02** | `living_standards_02_wage_income_inequality_1989.csv` | Wage and Income Inequality | 1989 | PRB (National) | 223 | 13 | `NSI010004298` |
| **L02** | `sociology_01_town_and_village_1986.csv` | Town and Village Survey (N=10,381) | 1962, 1968, 1986 | PRB (National Survey) | 625 | 12 | `NSI010004148` |
| **L03** | `cities_01_urban_population_1946_1991.csv` | Urban Population (52 Cities) | 1946–1991 | 52 Cities (>=20,000 in 1991) | 52 | 12 | `4` volumes (`NSI010001872`–`NSI010004445`) |
| **L03** | `oblasti_01_9_oblasti_panel_1987_1991.csv` | 9-Oblasti Regional Panel | 1987–1991 | 9 Oblasti | 45 | 25 | `5` volumes (`NSI010004118`–`NSI010004437`) |
| **L03** | `okruzi_01_28_okruzi_panel_1960_1986.csv` | 28-Okruzi Regional Panel | 1960–1986 (7 benchmarks) | 28 Okruzi | 196 | 25 | `8` volumes (`NSI010001991`–`NSI010004058`) |
| **L03** | `region_crosswalk_1946_1991.csv` | Administrative Crosswalk | 1946–1991 | 13 Okruzi → 28 Okruzi → 9 Oblasti | 28 | 16 | `4` volumes (`NSI010001872`–`NSI010004118`) |
| **L04** | `intl_01_cmea_oecd_macro_living_standards_1960_1990.csv` | CMEA/OECD Macro and Living Standards | 1960–1990 | 30 Countries (secondary compiled) | 240 | 23 | `NSI010003535`, `NSI010004361`, `NSI010004437` |
| **L04** | `intl_02_world_vital_stats_comparative_1960_1990.csv` | World Vital Statistics | 1960–1990 | 44 Countries (secondary compiled) | 396 | 17 | `NSI010003535`, `NSI010004361`, `NSI010004437` |

**Total:** `28` primary CSVs · `4,504` data rows · `80,342` cells · `83` distinct NSI source volumes.
