# Per-Table Codebook: `demography_01_population_vital_1943_1991.csv`

- **Primary CSV:** [`datasets/01_national_time_series/tables/demography_01_population_vital_1943_1991.csv`](../../01_national_time_series/tables/demography_01_population_vital_1943_1991.csv) (`49` rows × `24` columns)
- **Layer:** `01_national_time_series`
- **Printed Title (BG):** IV. ДВИЖЕНИЕ НА НАСЕЛЕНИЕТО — 14. Умирания на деца на възраст до 1 година (детска смъртност) [SG 1960 p.46; SG 1990 crops pp.61,63,64 show monthly and age-specific deaths]
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010004298; NSI010001934; NSI010001498 pp. NSI010004298:pp.33,35-36; NSI010001934:p.46; NSI010001498:p.33; NSI010004298; NSI010001934 pp. NSI010004298:pp.33,35-36; NSI010001934:p.46; NSI010004298 pp. NSI010004298:pp.33,35-36; NSI010004298:p.68; NSI010004298; NSI010002657; NSI010003535 pp. NSI010004298:pp.33,35-36; NSI010002657:p.48; NSI010003535:p.100 (+ 18 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Archival Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) and Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | Години / Периоди [p.46] | — | Year | — | — | 0 | `1943`, `1944`, `1945` |
| 2 | `pop_end_total` | integer | `scale` | `printed_agg_rate` | 6. Население към края на годината  /  Общо  /  всичко | — | Year-end population, total | — | — | 0 | `6856000`, `6913300`, `6971100` |
| 3 | `pop_end_male` | integer | `scale` | `printed_primary` | 6. Население към края на годината  /  Общо  /  мъже | — | Year-end population, male | — | — | 0 | `3434600`, `3461800`, `3489200` |
| 4 | `pop_end_female` | integer | `scale` | `printed_primary` | 6. Население към края на годината  /  Общо  /  жени | — | Year-end population, female | — | — | 0 | `3421400`, `3451500`, `3481900` |
| 5 | `pop_end_urban` | integer | `scale` | `printed_primary` | 6. Население към края на годината  /  В градовете  /  всичко | — | Year-end population, urban | — | — | 0 | `1634100`, `1665500`, `1702500` |
| 6 | `pop_end_rural` | integer | `scale` | `printed_primary` | 6. Население към края на годината  /  В селата  /  всичко | — | Year-end population, rural | — | — | 0 | `5221900`, `5247800`, `5268600` |
| 7 | `urban_share_pct` | numeric | `scale` | `curator_derived` | 6. Население към края на годината  /  Относителен дял на градското население от общото население на страната | — | Urban population share, percent | **D2:** Rule 4 hybrid ratio: 1943-1990 directly printed 1:1 (SG 1990 p.33, SG 1991 p.31); 1991 = 100 * pop_end_urban / pop_end_total rounded to 3 decimals (SG 1992 p.23 drops urban share column) | — | 0 | `23.8`, `24.1`, `24.4` |
| 8 | `marriages` | integer | `scale` | `printed_primary` | 9. Сключени бракове, живородени, умрели и естествен прираст на населението  /  Сключени бракове | — | Marriages | — | — | 0 | `68687`, `63050`, `82826` |
| 9 | `live_births` | integer | `scale` | `printed_primary` | 9. Сключени бракове, живородени, умрели и естествен прираст на населението  /  Живородени  /  общо | — | Live births | — | — | 0 | `148840`, `151013`, `166960` |
| 10 | `deaths` | integer | `scale` | `printed_primary` | 9. Сключени бракове, живородени, умрели и естествен прираст на населението  /  Умрели  /  общо | — | Deaths | — | — | 0 | `88386`, `94082`, `103591` |
| 11 | `natural_increase` | integer | `scale` | `printed_agg_rate` | 9. Сключени бракове, живородени, умрели и естествен прираст на населението  /  Естествен прираст  /  общо | — | Natural increase | — | — | 0 | `60454`, `56931`, `63369` |
| 12 | `divorces` | integer | `scale` | `printed_primary` | 22. Бракоразводи  /  брой  /  Общо | — | Divorces | — | — | 18 | `1726`, `1545`, `2817` |
| 13 | `marriage_rate_per1000` | numeric | `scale` | `printed_agg_rate` | 10. Коефициенти за естествено движение на населението  /  на 1000 човека от населението  /  Брачност | — | Marriage rate, per 1,000 population | — | — | 0 | `10.1`, `9.2`, `11.9` |
| 14 | `birth_rate_per1000` | numeric | `scale` | `printed_agg_rate` | 10. Коефициенти за естествено движение на населението  /  на 1000 човека от населението  /  Раждаемост | — | Birth rate, per 1,000 population | — | — | 0 | `21.8`, `21.9`, `24.0` |
| 15 | `death_rate_per1000` | numeric | `scale` | `printed_agg_rate` | 10. Коефициенти за естествено движение на населението  /  на 1000 човека от населението  /  Смъртност | — | Death rate, per 1,000 population | — | — | 0 | `12.9`, `13.6`, `14.9` |
| 16 | `nat_increase_rate_per1000` | numeric | `scale` | `printed_agg_rate` | 10. Коефициенти за естествено движение на населението  /  на 1000 човека от населението  /  Естествен прираст | — | Natural increase rate, per 1,000 population | — | — | 0 | `8.9`, `8.3`, `9.1` |
| 17 | `infant_deaths_under1` | integer | `scale` | `printed_primary` | 14. Умирания на деца на възраст до 1 година (детска смъртност) — Общо — абсолютен брой [p.46] | — | Deaths of children under 1 year of age, absolute number | — | — | 0 | `19354`, `18206`, `24129` |
| 18 | `imr_per1000_live_births` | numeric | `scale` | `printed_agg_rate` | 14. Умирания на деца на възраст до 1 година (детска смъртност) — Общо — на 1 000 живородени [p.46] | — | Deaths of children under 1 year of age, per 1,000 live births | — | — | 0 | `130.0`, `120.6`, `144.5` |
| 19 | `divorce_rate_per1000` | numeric | `scale` | `curator_derived` | 22. Бракоразводи  /  на 10000 човека от населението  /  Общо | — | Crude divorce rate per 1,000 population (scaled /10 from printed per-10,000 rate) | **D3:** Printed crude divorce rate per 10,000 population in Table 22 divided by 10 to per 1,000 (e.g., 12.3 -> 1.23 in 1991) | — | 20 | `0.93`, `0.90`, `1.08` |
| 20 | `life_exp_male_period` | numeric | `scale` | `structural_key` | Средна продължителност на живота на населението през отделните периоди — Мъже (Години) | — | Average life expectancy, males (period), years | — | — | 40 | `64.17`, `67.82`, `68.81` |
| 21 | `life_exp_female_period` | numeric | `scale` | `structural_key` | Средна продължителност на живота на населението през отделните периоди — Жени (Години) | — | Average life expectancy, females (period), years | — | — | 40 | `67.65`, `71.35`, `72.67` |
| 22 | `source_nsi_id` | string | `nominal` | `structural_key` | — | — | NSI digital archive identifier | — | — | 0 | `NSI010004298; NSI010001934; ...`, `NSI010004298; NSI010001934`, `NSI010004298` |
| 23 | `source_pages` | string | `nominal` | `structural_key` | — | — | Source page numbers | — | — | 0 | `NSI010004298:pp.33,35-36; NS...`, `NSI010004437:pp.23,26; NSI01...` |
| 24 | `source_note` | string | `nominal` | `structural_key` | — | — | Curator source note | — | — | 13 | `Divorces cover Eastern Ortho...`, `Census 31.12.1946 exact tota...`, `Population dip reflects 1950...` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`urban_share_pct` (`D2`):** Rule 4 hybrid ratio: 1943-1990 directly printed 1:1 (SG 1990 p.33, SG 1991 p.31); 1991 = 100 * pop_end_urban / pop_end_total rounded to 3 decimals (SG 1992 p.23 drops urban share column)
- **`divorce_rate_per1000` (`D3`):** Printed crude divorce rate per 10,000 population in Table 22 divided by 10 to per 1,000 (e.g., 12.3 -> 1.23 in 1991)
