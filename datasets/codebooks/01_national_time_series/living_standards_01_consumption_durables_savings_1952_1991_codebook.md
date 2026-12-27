# Per-Table Diplomatic Codebook: `living_standards_01_consumption_durables_savings_1952_1991.csv`

- **Primary CSV:** [`datasets/01_national_time_series/tables/living_standards_01_consumption_durables_savings_1952_1991.csv`](../../01_national_time_series/tables/living_standards_01_consumption_durables_savings_1952_1991.csv) (`40` rows × `25` columns)
- **Layer:** `01_national_time_series`
- **Printed Title (BG):** 10. Пенсии (SG 1970, p. 410; remaining crops off-page or blank)
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010004298; NSI010002657 pp. NSI010004298:p.22; NSI010002657:p.413; NSI010002657:p.410; NSI010001934 pp. NSI010001934:p.283; NSI010001934:p.286; NSI010003535; NSI010001934 pp. NSI010003535:p.20; NSI010003535:pp.20,22; NSI010001934:p.283; NSI010001934:p.286; NSI010003535; NSI010002657 pp. NSI010003535:p.20; NSI010003535:pp.20,22; NSI010002657:p.413; NSI010002657:p.410 (+ 13 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | — | — | Year | — | — | 0 | `1952`, `1953`, `1954` |
| 2 | `flag_currency_regime` | string | `nominal` | `structural_key` | — | — | Currency regime flag (curator-assigned) | — | — | 0 | `1952_1961_reform_lev`, `1962_1991_new_lev` |
| 3 | `real_income_pc_idx_1952` | integer | `scale` | `printed_agg_rate` | — | — | Real income per capita index (1952 = 100) | — | — | 4 | `100`, `122`, `124` |
| 4 | `real_income_pc_idx_1985` | numeric | `scale` | `printed_agg_rate` | — | — | Real income per capita index (1985 = 100) | — | — | 34 | `100.0`, `106.9`, `110.4` |
| 5 | `cons_meat_kg` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of meat (kg) | — | — | 4 | `21.3`, `26.6`, `27.5` |
| 6 | `cons_milk_liters` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of milk (liters) | — | — | 4 | `80.2`, `81.0`, `84.9` |
| 7 | `cons_eggs_n` | integer | `scale` | `printed_agg_rate` | — | — | Per capita consumption of eggs (number) | — | — | 2 | `68`, `67`, `69` |
| 8 | `cons_sugar_kg` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of sugar (kg) | — | — | 4 | `6.5`, `11.6`, `14.2` |
| 9 | `cons_bread_flour_kg` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of bread and flour (kg) | — | — | 18 | `264.0`, `257.0`, `261.4` |
| 10 | `cons_vegetables_kg` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of vegetables (kg) | — | — | 4 | `79.6`, `73.3`, `90.7` |
| 11 | `cons_fruits_kg` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of fruits (kg) | — | — | 4 | `91.8`, `83.5`, `102.0` |
| 12 | `cons_cotton_fabrics_m2` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of cotton fabrics (m2) | — | — | 4 | `8.6`, `13.4`, `13.1` |
| 13 | `cons_footwear_pairs` | numeric | `scale` | `printed_agg_rate` | — | — | Per capita consumption of footwear (pairs) | — | — | 2 | `0.3`, `0.6`, `0.7` |
| 14 | `durables_radios_per100hh` | integer | `scale` | `printed_agg_rate` | — | — | Radios per 100 households | — | — | 24 | `59`, `62`, `76` |
| 15 | `durables_tvs_per100hh` | integer | `scale` | `printed_agg_rate` | — | — | Televisions per 100 households | — | — | 24 | `8`, `42`, `66` |
| 16 | `durables_washers_per100hh` | integer | `scale` | `printed_agg_rate` | — | — | Washing machines per 100 households | — | — | 24 | `23`, `50`, `59` |
| 17 | `durables_fridges_per100hh` | integer | `scale` | `printed_agg_rate` | — | — | Refrigerators per 100 households | — | — | 24 | `5`, `29`, `59` |
| 18 | `durables_cars_per100hh` | integer | `scale` | `printed_agg_rate` | — | — | Passenger cars per 100 households | — | — | 24 | `2`, `6`, `15` |
| 19 | `pensions_total_ths` | integer | `scale` | `printed_agg_rate` | Брой на пенсиите към 31. XII. — хиляди | — | Number of pensions as of 31 December (thousands) | — | — | 12 | `794`, `786`, `770` |
| 20 | `pension_avg_annual_leva` | integer | `scale` | `printed_agg_rate` | — | — | Average annual pension (leva) | — | — | 12 | `85`, `81`, `94` |
| 21 | `savings_deposits_ths_n` | integer | `scale` | `printed_primary` | — | — | Number of savings deposits (thousands) | — | — | 22 | `4353`, `4837`, `4427` |
| 22 | `savings_total_mln_leva` | numeric | `scale` | `printed_agg_rate` | — | — | Total savings deposits (million leva) | — | — | 13 | `166.5`, `174.6`, `190.8` |
| 23 | `source_nsi_id` | string | `nominal` | `structural_key` | — | — | NSI source publication identifier | — | — | 0 | `NSI010004298; NSI010002657`, `NSI010001934`, `NSI010003535; NSI010001934` |
| 24 | `source_pages` | string | `nominal` | `structural_key` | — | — | Source page numbers | — | — | 0 | `NSI010004298:p.22; NSI010002...`, `NSI010001934:p.283; NSI01000...`, `NSI010003535:p.20; NSI010003...` |
| 25 | `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | — | 19 | `Pensions in 1962 new leva (S...`, `SG_1960 p.283 pre-reform avg...`, `SG_1980 revised avg pension=...` |
