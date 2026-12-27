# Per-Table Diplomatic Codebook: `prb_master_panel_1943_1991.csv`

- **Primary CSV:** [`datasets/01_national_time_series/prb_master_panel_1943_1991.csv`](../../01_national_time_series/prb_master_panel_1943_1991.csv) (`49` rows × `127` columns)
- **Layer:** `01_national_time_series`
- **Printed Title (BG):** Обобщен национален панел на НР България (1943–1991)
- **Printed Title (FR):** Panel national synthétique de la RP de Bulgarie (1943–1991)
- **Source Volume / Pages:** Synthesized from Layer 01 PRB national tables (see PROVENANCE_AND_EXCLUSIONS.md)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | Години | — | Year | — | — | 0 | `1943`, `1944`, `1945` |
| 2 | `flag_currency_regime` | string | `nominal` | `structural_key` | [not in printed source — currency reform flag] | — | Currency regime flag (pre-1962 vs post-1962 lev) | — | — | 0 | `pre_1952_old_lev`, `1952_1961_reform_lev`, `1962_1991_new_lev` |
| 3 | `flag_accounting_regime` | string | `nominal` | `structural_key` | — | — | Accounting regime flag (MPS NMP vs SNA GDP) | — | — | 0 | `pre_mps_transition`, `mps_nmp`, `mps_nmp_plus_sna_gdp_bridge` |
| 4 | `pop_end_total` | integer | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 p.33] | — | Year-end population, total | — | — | 0 | `6856000`, `6913300`, `6971100` |
| 5 | `pop_end_urban` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1990 p.33] | — | Year-end population, urban | — | — | 0 | `1634100`, `1665500`, `1702500` |
| 6 | `pop_end_rural` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1990 p.33] | — | Year-end population, rural | — | — | 0 | `5221900`, `5247800`, `5268600` |
| 7 | `urban_share_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 p.33] | — | Urban population share, percent | — | — | 0 | `23.8`, `24.1`, `24.4` |
| 8 | `marriages` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1990 pp.35-36] | — | Marriages | — | — | 0 | `68687`, `63050`, `82826` |
| 9 | `live_births` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1990 pp.35-36] | — | Live births | — | — | 0 | `148840`, `151013`, `166960` |
| 10 | `deaths` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1990 pp.35-36] | — | Deaths | — | — | 0 | `88386`, `94082`, `103591` |
| 11 | `natural_increase` | integer | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 pp.35-36] | — | Natural increase | — | — | 0 | `60454`, `56931`, `63369` |
| 12 | `divorces` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1990 pp.35-36] | — | Divorces | — | — | 18 | `1726`, `1545`, `2817` |
| 13 | `birth_rate_per1000` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 pp.35-36] | — | Birth rate, per 1,000 population | — | — | 0 | `21.8`, `21.9`, `24.0` |
| 14 | `death_rate_per1000` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 pp.35-36] | — | Death rate, per 1,000 population | — | — | 0 | `12.9`, `13.6`, `14.9` |
| 15 | `nat_increase_rate_per1000` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 pp.35-36] | — | Natural increase rate, per 1,000 population | — | — | 0 | `8.9`, `8.3`, `9.1` |
| 16 | `imr_per1000_live_births` | numeric | `scale` | `printed_agg_rate` | 14. Умирания на деца на възраст до 1 година (детска смъртност) — Общо — на 1 000 живородени [p.46] | — | Deaths of children under 1 year of age, per 1,000 live births | — | — | 0 | `130.0`, `120.6`, `144.5` |
| 17 | `divorce_rate_per1000` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1990 pp.35-36] | — | Divorce rate, per 1,000 population | — | — | 20 | `0.93`, `0.90`, `1.08` |
| 18 | `tfr` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Total fertility rate | — | — | 12 | `2.97`, `2.35`, `2.26` |
| 19 | `nrr` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Net reproduction rate | — | — | 12 | `1.11312`, `1.02399`, `0.99171` |
| 20 | `gsp_curr_mln_leva` | numeric | `scale` | `printed_agg_rate` | — | — | Global social product at current prices (million leva) | — | — | 9 | `2431.0`, `3124.4`, `4945.2` |
| 21 | `nmp_curr_mln_leva` | numeric | `scale` | `printed_agg_rate` | — | — | Net material product (national income) at current prices (million leva) | — | — | 9 | `1576.9`, `1876.6`, `2580.6` |
| 22 | `nmp_pc_curr_leva` | integer | `scale` | `printed_agg_rate` | — | — | Net material product per capita at current prices (leva) | — | — | 41 | `2314`, `2840`, `2998` |
| 23 | `nmp_real_idx_1939` | numeric | `scale` | `printed_agg_rate` | — | — | Net material product real volume index (1939 = 100) | — | — | 19 | `101.3`, `100`, `139.7` |
| 24 | `nmp_share_industry_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of industry in national income (%) | — | — | 9 | `23`, `33`, `29` |
| 25 | `nmp_share_agriculture_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of agriculture in national income (%) | — | — | 9 | `58`, `45`, `39` |
| 26 | `nmp_use_consumption_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of consumption fund in used national income (%) | — | — | 9 | `76.2`, `69.7`, `79.7` |
| 27 | `nmp_use_accumulation_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of accumulation fund in used national income (%) | — | — | 9 | `23.8`, `30.3`, `20.3` |
| 28 | `gdp_curr_mln_leva` | numeric | `scale` | `printed_agg_rate` | — | — | Gross domestic product at current prices (million leva) | — | — | 46 | `39579.2`, `45389.8`, `131058.0` |
| 29 | `gdp_pc_curr_leva` | integer | `scale` | `printed_agg_rate` | — | — | Gross domestic product per capita at current prices (leva) | — | — | 42 | `2910`, `3638`, `4072` |
| 30 | `gdp_real_growth_prev_yr_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Gross domestic product real change over previous year (%) | — | — | 47 | `-9.1`, `-11.7` |
| 31 | `capital_investments_mln_leva` | numeric | `scale` | `printed_primary` | — | — | Capital investments (million leva) | — | — | 6 | `365.2`, `371.2`, `464.3` |
| 32 | `ind_gross_output_idx_1939` | integer | `scale` | `printed_agg_rate` | 3. Обща продукция на цялата промишленост — Индекси при база 1939 г. = 100 — Общо [p.93] | — | Gross output of all industry, index (base 1939 = 100), total | — | — | 38 | `203`, `268`, `309` |
| 33 | `ind_group_a_means_prod_pct` | numeric | `scale` | `printed_agg_rate` | Относително тегло — Средства за производство (група „А“) [p.93] | — | Relative share in gross industrial output: means of production (Group A), percent | — | — | 19 | `36.7`, `37.0`, `38.2` |
| 34 | `ind_group_b_consumer_goods_pct` | numeric | `scale` | `printed_agg_rate` | Относително тегло — Предмети за потребление (група „Б“) [p.93] | — | Relative share in gross industrial output: consumer goods (Group B), percent | — | — | 19 | `63.3`, `63.0`, `61.8` |
| 35 | `electricity_mln_kwh` | integer | `scale` | `printed_primary` | Производство на електроенергия (млн. квч) [p.96] | — | Production of electric power, million kWh | — | — | 10 | `550`, `657`, `797` |
| 36 | `coal_extracted_ths_t` | integer | `scale` | `printed_primary` | Каменни въглища (изкопани) (хил. т) [p.96] | — | Coal (mined/extracted), thousand tons | — | — | 10 | `4266`, `5232`, `5928` |
| 37 | `steel_ths_t` | numeric | `scale` | `printed_primary` | Стомана (тона) [p.96] | — | Steel (printed in tons; scaled /1000 to thousand tons) | — | — | 10 | `5.0`, `5.8`, `5.1` |
| 38 | `cement_ths_t` | integer | `scale` | `printed_primary` | Цимент (марка над 200)... [p.97 bottom cutoff] | — | Cement, thousand tons | — | — | 10 | `378`, `491`, `602` |
| 39 | `cotton_fabrics_mln_m` | numeric | `scale` | `printed_primary` | Памучни тъкани (хил. м) [p.98] | — | Cotton fabrics (printed in thousand meters; scaled /1000 to million meters) | — | — | 10 | `58.3`, `65.8`, `83.1` |
| 40 | `sugar_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops; continuation of Table 8] | — | Sugar, thousand tons | — | — | 17 | `60.6`, `65.4`, `36.9` |
| 41 | `tobacco_products_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops; continuation of Table 8] | — | Tobacco products, thousand tons | — | — | 10 | `7.3`, `9.2`, `10.0` |
| 42 | `tkzs_count` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Number of TKZS (collective farms) | — | — | 41 | `2747`, `2744`, `2723` |
| 43 | `tkzs_collectivization_degree_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Degree of collectivization in TKZS, percent | — | — | 41 | `60.5`, `61.1`, `61.3` |
| 44 | `socialist_sector_arable_land_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Socialist sector share of arable land, percent | — | — | 21 | `52.5`, `53.8`, `55.0` |
| 45 | `personal_private_plots_arable_land_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Personal and private farms share of arable land, percent | — | — | 23 | `47.5`, `46.2`, `45.0` |
| 46 | `arable_land_ths_ha` | numeric | `scale` | `printed_agg_rate` | Обработваема земя — всичко (Хиляди декари) [p.168] | — | Arable land, total (printed in thousand decares; scaled /10 to thousand hectares) | — | — | 16 | `4689.8`, `4694.1`, `4859.9` |
| 47 | `wheat_prod_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops; SG_1960 p.185] | — | Wheat production, thousand tons | — | — | 10 | `1688.5`, `814.3`, `1757.1` |
| 48 | `wheat_yield_kg_ha` | integer | `scale` | `printed_agg_rate` | Всички категории стопанства — Пшеница¹) (Килограми от декар) [p.181] | — | Average wheat yield, all farm categories (printed in kg per decare; scaled x10 to kg per hectare) | — | — | 10 | `1155`, `642`, `1209` |
| 49 | `maize_prod_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops; SG_1960 p.185] | — | Maize production, thousand tons | — | — | 10 | `802.4`, `688.5`, `654.1` |
| 50 | `cattle_ths` | integer | `scale` | `printed_primary` | [not on inspected crops; SG_1960 p.189] | — | Cattle, thousands | — | — | 11 | `1783`, `1664`, `1625` |
| 51 | `tractors_physical_n` | integer | `scale` | `printed_primary` | [not on inspected crops; Table 17 starts at bottom of p.164] | — | Tractors (physical units), number | — | — | 18 | `5231`, `6630`, `8292` |
| 52 | `trade_turnover_mln_valuta_leva` | numeric | `scale` | `printed_agg_rate` | Общо — стойност (1000 лв.) | Total — valeur (1000 lv.) | Total trade turnover value (million leva / valuta leva) | — | — | 10 | `17834.989`, `18052.081`, `32456.019` |
| 53 | `exports_mln_valuta_leva` | numeric | `scale` | `printed_primary` | Износ — стойност (1000 лв.) | Exportation — valeur (1000 lv.) | Exports value (million leva / valuta leva) | — | — | 10 | `11356.702`, `12232.444`, `14941.736` |
| 54 | `imports_mln_valuta_leva` | numeric | `scale` | `printed_primary` | Внос — стойност (1000 лв.) | Importation — valeur (1000 lv.) | Imports value (million leva / valuta leva) | — | — | 10 | `6478.287`, `5819.637`, `17514.283` |
| 55 | `trade_balance_mln_valuta_leva` | numeric | `scale` | `curator_derived` | Превес (1000 лв.) | Balance du commerce (1000 lv.) | Balance of trade (million leva / valuta leva) | **D2:** exports_mln_valuta_leva - imports_mln_valuta_leva | — | 10 | `4878.415`, `6412.807`, `-2572.547` |
| 56 | `share_socialist_bloc_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of socialist countries in total trade turnover (%) | — | — | 29 | `89.5`, `84.7`, `84.5` |
| 57 | `share_cmea_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of CMEA member countries in total trade turnover (%) | — | — | 23 | `81.9`, `81.0`, `74.9` |
| 58 | `share_ussr_pct` | numeric | `scale` | `printed_agg_rate` | Износ / Внос по държави: СССР — % от стойността | Exportations / Importations par pays: URSS — % de la valeur | Share of USSR in total trade turnover (%) | — | — | 20 | `0.6`, `90.1`, `74.6` |
| 59 | `share_developed_capitalist_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of developed capitalist countries in total trade turnover (%) | — | — | 33 | `12.2`, `13.2`, `19.1` |
| 60 | `share_developing_countries_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of developing countries in total trade turnover (%) | — | — | 33 | `3.1`, `2.9`, `4.1` |
| 61 | `employed_total_ths` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1980 pp.12-13] | — | Total employed persons, thousands | — | — | 40 | `4363.943`, `4459.484`, `4459.53` |
| 62 | `material_sphere_share_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Share employed in material production sphere, percent | — | — | 9 | `95.7`, `95.0`, `93.6` |
| 63 | `workers_employees_total_ths` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1970 p.66] | — | Workers and employees, total, thousands | — | — | 9 | `629`, `806`, `1016` |
| 64 | `female_workers_employees_total_pct` | numeric | `scale` | `printed_agg_rate` | Относително тегло на жените от общия брой на работниците и служещите: Общо (Проценти) | — | Relative share of women in total number of workers and employees: total (%) | — | — | 12 | `27.4`, `25.8`, `27.7` |
| 65 | `female_workers_employees_industry_pct` | numeric | `scale` | `printed_agg_rate` | Относително тегло на жените от общия брой на работниците и служещите: Промишленост (Проценти) | — | Relative share of women in total number of workers and employees: industry (%) | — | — | 17 | `27.8`, `30.3`, `32.8` |
| 66 | `emp_industry_persons` | integer | `scale` | `printed_primary` | [not on inspected crops; branch row on p.408 is Промишленост] | — | Workers and employees in industry, persons | — | — | 27 | `263172`, `359089`, `401659` |
| 67 | `emp_agriculture_persons` | integer | `scale` | `printed_primary` | [not on inspected crops; branch row on p.408 is Селско стопанство] | — | Workers and employees in agriculture, persons | — | — | 27 | `29985`, `37118`, `62853` |
| 68 | `avg_annual_wage_total_leva` | numeric | `scale` | `printed_agg_rate` | 4. Средна годишна заплата на работниците и служещите по отрасли — Левове — Работници и служещи — Общо [p.408] | — | Average annual wage of workers and employees, total, leva | — | — | 18 | `485`, `547`, `646` |
| 69 | `wage_industry_leva` | integer | `scale` | `printed_agg_rate` | 4. Средна годишна заплата на работниците и служещите по отрасли — Левове — Промишленост [p.408] | — | Average annual wage of workers and employees in industry, leva | — | — | 21 | `457`, `542`, `663` |
| 70 | `wage_agriculture_leva` | integer | `scale` | `printed_agg_rate` | 4. Средна годишна заплата на работниците и служещите по отрасли — Левове — Селско стопанство¹) [p.408] | — | Average annual wage of workers and employees in agriculture, leva | — | — | 21 | `383`, `424`, `472` |
| 71 | `real_wage_idx_1952` | integer | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Real wage index (base 1952 = 100) | — | — | 41 | `100`, `112`, `132` |
| 72 | `unemployed_registered_end_yr` | integer | `scale` | `printed_primary` | [not on inspected crops; 1990-1991 SG editions] | — | Registered unemployed at year-end, persons | — | — | 47 | `65079`, `419123` |
| 73 | `unemployment_rate_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; 1990-1991 SG editions] | — | Registered unemployment rate, percent | — | — | 47 | `1.56`, `10.52` |
| 74 | `total_pensions_ths` | integer | `scale` | `printed_agg_rate` | Пенсии (хиляди броя): Общо | — | Pensions: total (thousands) | — | — | 5 | `763`, `779`, `795` |
| 75 | `total_pension_expenditure_mln_leva` | numeric | `scale` | `printed_agg_rate` | Изплатени пенсии — милиони лева: Общо | — | Paid pensions: total (million leva) | — | — | 5 | `45.3`, `54.2`, `63.2` |
| 76 | `avg_annual_pension_leva` | integer | `scale` | `printed_agg_rate` | Изплатени пенсии, брой и среден годишен размер на пенсиите | — | Average annual amount of pensions (leva) | — | — | 10 | `59`, `85`, `98` |
| 77 | `real_income_pc_idx_1952` | integer | `scale` | `printed_agg_rate` | — | — | Real income per capita index (1952 = 100) | — | — | 13 | `100`, `122`, `124` |
| 78 | `cons_meat_kg` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of meat (kg) | — | — | 13 | `21.3`, `26.6`, `27.5` |
| 79 | `cons_milk_liters` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of milk (liters) | — | — | 13 | `80.2`, `81.0`, `84.9` |
| 80 | `cons_eggs_n` | integer | `scale` | `printed_agg_rate` | — | — | Per capita consumption of eggs (number) | — | — | 11 | `68`, `67`, `69` |
| 81 | `cons_sugar_kg` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of sugar (kg) | — | — | 13 | `6.5`, `11.6`, `14.2` |
| 82 | `cons_bread_flour_kg` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of bread and flour (kg) | — | — | 27 | `264.0`, `257.0`, `261.4` |
| 83 | `durables_tvs_per100hh` | integer | `scale` | `printed_agg_rate` | — | — | Televisions per 100 households | — | — | 33 | `8`, `42`, `66` |
| 84 | `durables_washers_per100hh` | integer | `scale` | `printed_agg_rate` | — | — | Washing machines per 100 households | — | — | 33 | `23`, `50`, `59` |
| 85 | `durables_fridges_per100hh` | integer | `scale` | `printed_agg_rate` | — | — | Refrigerators per 100 households | — | — | 33 | `5`, `29`, `59` |
| 86 | `durables_cars_per100hh` | integer | `scale` | `printed_agg_rate` | — | — | Passenger cars per 100 households | — | — | 33 | `2`, `6`, `15` |
| 87 | `savings_deposits_ths_n` | integer | `scale` | `printed_primary` | — | — | Number of savings deposits (thousands) | — | — | 31 | `4353`, `4837`, `4427` |
| 88 | `savings_total_mln_leva` | numeric | `scale` | `printed_agg_rate` | — | — | Total savings deposits (million leva) | — | — | 22 | `166.5`, `174.6`, `190.8` |
| 89 | `kindergarten_children_n` | integer | `scale` | `printed_primary` | Деца — Общо [p.330] | — | Kindergarten children, total | — | — | 2 | `11334`, `19435`, `28961` |
| 90 | `general_students_n` | integer | `scale` | `printed_primary` | Общообразователни трудово-политехн. училища — учащи се [p.343] | — | General labor-polytechnic schools, students | — | — | 2 | `1052566`, `1090633`, `1075506` |
| 91 | `vocational_tech_students_n` | integer | `scale` | `printed_primary` | Професион.-техн. училища — учащи се [p.343] | — | Vocational-technical schools, students | — | — | 5 | `28018`, `32561`, `35724` |
| 92 | `technicum_art_students_n` | integer | `scale` | `printed_primary` | Техникуми и училища по изкуствата — учащи се [p.343] | — | Technicums and art schools, students | — | — | 5 | `21212`, `52768`, `61594` |
| 93 | `higher_edu_students_total` | integer | `scale` | `printed_primary` | Висши учебни заведения — учащи се [p.343] | — | Higher educational establishments, students | — | — | 3 | `26412`, `42540`, `46579` |
| 94 | `higher_edu_graduates_total` | integer | `scale` | `printed_agg_rate` | 29. Студенти, завършили курса на образованието във висшите учебни заведения — Общо¹) [p.341] | — | Students who completed higher education course, total | — | SG 1965 p.341 fn.1: 'Без завършилите в чужбина.' (Excluding graduates abroad.) | 5 | `1989`, `3350`, `6145` |
| 95 | `total_students_excl_kindergartens` | integer | `scale` | `printed_agg_rate` | Общо — учащи се [Table 3, p.343] | — | Total students (excluding kindergarten children) | — | — | 3 | `1130113`, `1187120`, `1181239` |
| 96 | `hospital_beds_n` | integer | `scale` | `printed_agg_rate` | Болнични заведения — Общо — легла [Table 1, p.354] | — | Hospital establishments, total, beds | — | — | 4 | `11232`, `18717`, `20926` |
| 97 | `total_beds_n` | integer | `scale` | `curator_derived` | [not printed as combined total on pp.354-355; sum of hospital_beds_n + sanatoria_beds_n] | — | Total hospital and sanatorium beds | **D1:** Exact sum of printed component columns (Total hospital and sanatorium beds) | — | 4 | `13366`, `21073`, `24931` |
| 98 | `beds_per_10k_pop` | integer | `scale` | `printed_agg_rate` | [not on inspected crops; SG 1963/later Table 2] | — | Hospital and sanatorium beds per 10,000 population | — | — | 21 | `19`, `29`, `35` |
| 99 | `physicians_n` | integer | `scale` | `printed_primary` | 8. Обслуженост на населението с лекари и зъболекари — Абсолютен брой — Лекари [p.357] | — | Physicians, absolute number | — | — | 5 | `3516`, `4670`, `4906` |
| 100 | `dentists_stomatologists_n` | integer | `scale` | `printed_primary` | 8. Обслуженост на населението с лекари и зъболекари — Абсолютен брой — Зъболекари и стоматолози [p.357] | — | Dentists and stomatologists, absolute number | — | — | 5 | `824`, `1150`, `1294` |
| 101 | `pop_per_physician` | integer | `scale` | `printed_agg_rate` | 8. Обслуженост на населението с лекари и зъболекари — Обслуженост на населението — Население на един лекар [p.357] | — | Population per physician | — | — | 7 | `1966`, `1520`, `1460` |
| 102 | `creches_beds_places_n` | integer | `scale` | `printed_agg_rate` | 4. Детски ясли в градовете и селата — Общо — легла [p.356] | — | Creches (nurseries), total, beds (printed 'легла' on p.356) | — | — | 11 | `3425`, `3708`, `5256` |
| 103 | `deaths_circulatory_cardiovascular` | integer | `scale` | `printed_primary` | [not on inspected crops; p.60 shows Болести [на органите на кръвообращението]] | — | Deaths from diseases of the circulatory system | — | — | 17 | `24687`, `25796`, `29190` |
| 104 | `deaths_neoplasms_cancer` | integer | `scale` | `printed_primary` | [not on inspected crops; p.58 shows Незлокачествени новообразувания...] | — | Deaths from neoplasms | — | — | 17 | `9244`, `10113`, `10652` |
| 105 | `deaths_suicides` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Deaths from suicide | — | — | 34 | `595`, `688`, `638` |
| 106 | `rate_circulatory_cardiovascular_per100k` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; later SG editions] | — | Mortality rate from circulatory diseases, per 100,000 population | — | — | 30 | `489.7`, `517.5`, `530.2` |
| 107 | `rate_neoplasms_cancer_per100k` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; later SG editions] | — | Mortality rate from neoplasms, per 100,000 population | — | — | 30 | `142.3`, `142.9`, `141.3` |
| 108 | `retail_trade_total_mln_leva` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Retail trade turnover, total, million leva | — | — | 9 | `1155.1`, `1227.3`, `1348.7` |
| 109 | `retail_trade_turnover_idx_1952` | numeric | `scale` | `printed_agg_rate` | Индекси на стокооборота от хранителните и нехранителните стоки в търговията на дребно — Общо — Години, приети за база: 1952 [p.336] | — | Index of retail trade commodity turnover, total (base 1952 = 100) | — | — | 24 | `100.0`, `114.0`, `141.4` |
| 110 | `rpi_state_coop_total_idx_1960` | numeric | `scale` | `printed_agg_rate` | ... В ДЪРЖАВНАТА И КООПЕРАТИВНАТА ТЪРГОВИЯ [base 1960] | — | Retail price index in state and cooperative trade, total (base 1960 = 100) | — | — | 13 | `141.4`, `132.1`, `117.0` |
| 111 | `rpi_prev_yr_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Retail price index, previous year = 100 (percent) | — | — | 10 | `93.2`, `88.6`, `94.2` |
| 112 | `rpi_coop_market_total_idx_1960` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Price index on cooperative markets, total (base 1960 = 100) | — | — | 12 | `106.4`, `99.7`, `95.7` |
| 113 | `cinemas_n` | integer | `scale` | `printed_primary` | Кина [Table 7, p.349] | — | Cinemas, number | — | — | 4 | `165`, `448`, `650` |
| 114 | `cinema_attendance_ths` | integer | `scale` | `printed_primary` | Посещения — хиляди [Table 7, p.349] | — | Cinema attendances, thousands | — | — | 4 | `14925`, `32047`, `33958` |
| 115 | `chitalishta_n` | integer | `scale` | `printed_primary` | Читалища [Table 10, p.350] | — | Chitalishta (community cultural centers), number | — | SG 1965 p.350 fn.1: 'Не са включени читалищата, които не са развивали дейност.' (Chitalishta that did not carry out activity are excluded.) | 4 | `2425`, `3978`, `3984` |
| 116 | `books_titles_n` | integer | `scale` | `printed_primary` | Книги — Брой¹) [Table 14, p.351] | — | Published books, number of titles/editions | — | — | 4 | `737`, `2322`, `1925` |
| 117 | `books_copies_ths` | integer | `scale` | `printed_primary` | Книги — Годишен тираж — хил. броя [Table 14, p.351] | — | Published books, annual print run, thousand copies | — | — | 4 | `4140`, `19893`, `15672` |
| 118 | `newspapers_annual_circ_ths` | integer | `scale` | `printed_primary` | [not on inspected crops; continuation of Table 14 below p.351 cutoff] | — | Published newspapers, annual circulation, thousand copies | — | — | 5 | `122003`, `345905`, `310931` |
| 119 | `radio_subscribers_ths` | numeric | `scale` | `printed_primary` | [not on inspected crops] | — | Radio subscribers, thousands | — | — | 5 | `210.366`, `228.489`, `227.455` |
| 120 | `tv_subscribers_ths` | numeric | `scale` | `printed_primary` | [not on inspected crops] | — | Television subscribers, thousands | — | — | 7 | `0.000`, `2.573`, `31.061` |
| 121 | `crimes_convicted_total` | integer | `scale` | `printed_agg_rate` | Престъпления завършили с осъждане — общо [Table 2, p.16; equals с осъждане + с условно осъждане on p.14] | — | Crimes ending in conviction (including suspended sentences), total | — | — | 1 | `19211`, `36712`, `26761` |
| 122 | `persons_convicted_total` | integer | `scale` | `printed_agg_rate` | Обвиняеми лица — осъдени лица — общо [Table 1, p.14] | — | Convicted persons, total | — | — | 1 | `19335`, `43685`, `26623` |
| 123 | `convicted_per_100k_total_pop` | integer | `scale` | `printed_agg_rate` | Осъдени лица на 100000 жители [Table 1, p.14] | — | Convicted persons per 100,000 inhabitants | — | — | 1 | `281`, `629`, `380` |
| 124 | `persons_convicted_juveniles_14_17` | integer | `scale` | `printed_primary` | [not on inspected crops; later tables in KS_19] | — | Convicted persons, juveniles (ages 14–17) | — | — | 16 | `2165`, `2227`, `1708` |
| 125 | `crimes_against_republic` | integer | `scale` | `printed_primary` | [not on inspected crops; Table 3 chapter breakdown] | — | Crimes against the People's Republic, convicted | — | — | 23 | `281`, `224`, `266` |
| 126 | `prison_sentences` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Sentences of imprisonment | — | — | 17 | `19523`, `19895`, `19796` |
| 127 | `death_sentences` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Death sentences | — | — | 17 | `15`, `7`, `8` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`trade_balance_mln_valuta_leva` (`D2`):** exports_mln_valuta_leva - imports_mln_valuta_leva
- **`total_beds_n` (`D1`):** Exact sum of printed component columns (Total hospital and sanatorium beds)
