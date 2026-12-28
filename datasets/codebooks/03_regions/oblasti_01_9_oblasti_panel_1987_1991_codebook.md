# Per-Table Diplomatic Codebook: `oblasti_01_9_oblasti_panel_1987_1991.csv`

- **Primary CSV:** [`datasets/03_regions/tables/oblasti_01_9_oblasti_panel_1987_1991.csv`](../../03_regions/tables/oblasti_01_9_oblasti_panel_1987_1991.csv) (`45` rows × `25` columns)
- **Layer:** `03_regions`
- **Printed Title (BG):** 1. Общини и населени места на 31.12.1987 година (p. 448); ...и естествен прираст на населението през 1987 година (p. 457); 1. Средна годишна заплата на работниците и служещите през 1987 г. по отрасли (p. 465) [SG 1988]
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010004118_p448_pdf502;NSI010004118_p457_pdf511;NSI010004118_p465_pdf519;NSI010004118_p470_pdf524;NSI010004118_p472_pdf526;NSI010004118_p526_pdf582;NSI010004118_p539_pdf595;NSI010004118_p552_pdf608; NSI010004248_p440_pdf501;NSI010004248_p449_pdf510;NSI010004248_p457_pdf518;NSI010004248_p461_pdf522;NSI010004248_p463_pdf524;NSI010004248_p506_pdf569;NSI010004248_p518_pdf581;NSI010004248_p530_pdf593; NSI010004298_p406_pdf452;NSI010004298_p415_pdf461;NSI010004298_p421_pdf467;NSI010004298_p425_pdf471;NSI010004298_p427_pdf473;NSI010004298_p461_pdf509;NSI010004298_p473_pdf521;NSI010004298_p482_pdf530; NSI010004361_p406_pdf458;NSI010004361_p415_pdf465;NSI010004361_p421_pdf471;NSI010004361_p423_pdf473;NSI010004361_p454_pdf506;NSI010004361_p466_pdf518;NSI010004361_p475_pdf527;NSI010004361_p479_pdf531 (+ 1 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | — | — | Year | — | — | 0 | `1987`, `1988`, `1989` |
| 2 | `oblast_code` | string | `nominal` | `structural_key` | — | — | Oblast code (curator-assigned) | — | — | 0 | `OBL01`, `OBL02`, `OBL03` |
| 3 | `oblast_bg` | string | `nominal` | `structural_key` | Области | — | Oblasts (Bulgarian) | — | — | 0 | `Гр. София`, `Бургаска`, `Варненска` |
| 4 | `oblast_en` | string | `nominal` | `structural_key` | — | — | Oblasts (English) | — | — | 0 | `Sofia City`, `Burgas`, `Varna` |
| 5 | `municipalities_n` | integer | `scale` | `printed_primary` | Общини | — | Municipalities (number) | — | — | 0 | `24`, `21`, `30` |
| 6 | `area_km2` | numeric | `scale` | `printed_primary` | I. НАСЕЛЕНИЕ  /  2. Население, територия и гъстота на населението през 1987 година  /  Територия — км² | — | Territory area (km2) | — | — | 0 | `1310.8`, `14656.7`, `11928.6` |
| 7 | `pop_total` | integer | `scale` | `printed_agg_rate` | I. НАСЕЛЕНИЕ  /  2. Население, територия и гъстота на населението през 1987 година  /  Население към края на годината  /  общо | — | Total population (persons) | — | — | 0 | `1209562`, `873905`, `981274` |
| 8 | `pop_urban` | integer | `scale` | `printed_primary` | I. НАСЕЛЕНИЕ  /  2. Население, територия и гъстота на населението през 1987 година  /  Население към края на годината  /  градове | — | Urban population (persons) | — | — | 0 | `1154774`, `578229`, `675246` |
| 9 | `pop_rural` | integer | `scale` | `printed_primary` | I. НАСЕЛЕНИЕ  /  2. Население, територия и гъстота на населението през 1987 година  /  Население към края на годината  /  села | — | Rural population (persons) | — | — | 0 | `54788`, `295676`, `306028` |
| 10 | `pop_density_per_km2` | numeric | `scale` | `printed_agg_rate` | I. НАСЕЛЕНИЕ  /  2. Население, територия и гъстота на населението през 1987 година  /  Гъстота на населението на км² към края на годината | — | Population density (persons per km2) | — | — | 0 | `922.8`, `59.6`, `82.3` |
| 11 | `marriages_per_1000` | numeric | `scale` | `printed_agg_rate` | Брачност на 1000 човека от населението | — | Marriage rate per 1,000 population | — | — | 0 | `7.5`, `7.3`, `7.7` |
| 12 | `birth_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | Раждаемост на 1000 човека от населението | — | Birth rate per 1,000 population | — | — | 0 | `12.2`, `14.0`, `13.7` |
| 13 | `death_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | Смъртност на 1000 човека от населението | — | Death rate per 1,000 population | — | — | 0 | `9.5`, `11.3`, `11.1` |
| 14 | `natural_increase_per_1000` | numeric | `scale` | `printed_agg_rate` | Естествен прираст на 1000 човека от населението | — | Natural increase per 1,000 population | — | — | 0 | `2.7`, `2.6`, `-3.9` |
| 15 | `infant_mortality_per_1000` | numeric | `scale` | `printed_agg_rate` | Детска смъртност на 1000 живородени деца | — | Infant mortality per 1,000 live-born children | — | — | 0 | `12.6`, `15.8`, `15.2` |
| 16 | `employed_total_n` | integer | `scale` | `printed_primary` | IV. ТРУД  /  1. Персонал, зает в народното стопанство през 1989 г., по отрасли  /  (Среден годишен брой)  /  Общо | — | Employed persons / workers and employees: total (persons) | — | — | 0 | `573534`, `403270`, `444767` |
| 17 | `employed_industry_n` | integer | `scale` | `printed_primary` | IV. ТРУД  /  1. Персонал, зает в народното стопанство през 1989 г., по отрасли  /  (Среден годишен брой)  /  Промишленост | — | Employed persons / workers and employees: industry (persons) | — | — | 0 | `165568`, `135183`, `139824` |
| 18 | `unemployed_registered_n` | integer | `scale` | `printed_primary` | II. ТРУД  /  3. Безработица¹)  /  Към 31.12.1991  /  регистрирани в бюрата по труда | — | Registered unemployed (persons) | — | SG 1992 p. 320 footnote 1: По данни на Националната служба на заетостта към Министерството на труда и социалните грижи. | 36 | `43736`, `39285`, `40904` |
| 19 | `avg_annual_wage_workers_employees_leva` | integer | `scale` | `printed_agg_rate` | Средна годишна заплата на работниците и служещите (Левове): Общо | — | Average annual wage of workers and employees: total (leva) | — | — | 0 | `3199`, `2762`, `2713` |
| 20 | `retail_trade_mln_leva` | numeric | `scale` | `curator_derived` | XII. ВЪТРЕШНА ТЪРГОВИЯ  /  7. Стокооборот в търговията на дребно през 1988 г. по форми на собственост  /  Хиляди левове  /  Общо  /  всичко | — | Retail trade turnover (million leva; scaled /1,000 from printed thousand leva) | **D3:** Printed retail trade turnover in thousand leva (Хиляди левове) divided by 1,000 to million leva | — | 0 | `3117.607`, `1736.310`, `1908.503` |
| 21 | `hospital_beds_n` | integer | `scale` | `printed_primary` | XVI. ЗДРАВЕОПАЗВАНЕ  /  1. Болнични заведения в края на 1989 година  /  Общо  /  легла | — | Hospital beds (number) | — | — | 0 | `13429`, `6993`, `9048` |
| 22 | `physicians_per_10000` | integer | `scale` | `printed_agg_rate` | II. ЖИЗНЕНО РАВНИЩЕ НА НАСЕЛЕНИЕТО  /  10. Обслужване на населението с лекари през 1987 година  /  Лекари на 10000 човека от населението¹) | — | Physicians per 10,000 population | — | SG 1988 p. 470 footnote 1: За НРБ показателите са изчислени с общия брой на лекарите в страната..., а показателите за областите са изчислени с броя на лекарите в здравните заведения, подчинени на народните съвети и лекарите в системата на Санаторно-курортна дирекция. | 9 | `28`, `20`, `23` |
| 23 | `students_general_n` | integer | `scale` | `printed_primary` | XIV. ОБРАЗОВАНИЕ  /  7. Учащи се в единните средни политехнически училища през учебната 1987/88 година  /  Общо  /  общо | — | Students in general education schools (number) | — | — | 0 | `162695`, `130007`, `149053` |
| 24 | `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier | — | — | 0 | `NSI010004118_p448_pdf502;NSI...`, `NSI010004248_p440_pdf501;NSI...`, `NSI010004298_p406_pdf452;NSI...` |
| 25 | `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | — | 0 | `End-of-year permanent popula...` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`retail_trade_mln_leva` (`D3`):** Printed retail trade turnover in thousand leva (Хиляди левове) divided by 1,000 to million leva
