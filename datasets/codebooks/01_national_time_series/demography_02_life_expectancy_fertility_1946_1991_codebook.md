# Per-Table Diplomatic Codebook: `demography_02_life_expectancy_fertility_1946_1991.csv`

- **Primary CSV:** [`datasets/01_national_time_series/tables/demography_02_life_expectancy_fertility_1946_1991.csv`](../../01_national_time_series/tables/demography_02_life_expectancy_fertility_1946_1991.csv) (`65` rows × `34` columns)
- **Layer:** `01_national_time_series`
- **Printed Title (BG):** 18/26. Средна продължителност на живота на населението през отделните периоди (Години); 19/27. Средна продължителност на живота [предстоящия живот] на населението през периода ...
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010002039_p66-67_pdf082-083; NSI010002202_p56_pdf072; NSI010002202_p56-57_pdf072-073; NSI010004437_p25_pdf043; NSI010002657_p58-59_pdf072-073; NSI010004437_p25_pdf043; NSI010003087_p60-61_pdf074-075; NSI010004437_p25_pdf043 (+ 13 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `record_type` | string | `nominal` | `structural_key` | [not in printed source — curator record discriminator] | — | Record type | — | — | 0 | `period_life_table`, `annual_fertility`, `period_asfr_residence` |
| 2 | `period_label` | string | `nominal` | `structural_key` | Периоди [Table 18 p.66 / Table 26 p.56] | — | Period label | — | — | 0 | `1956-1957`, `1960-1962`, `1965-1967` |
| 3 | `period_midyear` | numeric | `scale` | `structural_key` | [not in printed source — derived midpoint of period_label] | — | Period midpoint year | — | — | 0 | `1956.5`, `1961`, `1966` |
| 4 | `residence` | string | `nominal` | `structural_key` | [not on inspected crops; urban/rural from fertility/life tables] | — | Place of residence (total / urban / rural) | — | — | 0 | `total`, `urban`, `rural` |
| 5 | `e0_total` | numeric | `scale` | `printed_agg_rate` | Средна продължителност на живота на населението през отделните периоди — Общо (Години) [p.66, p.56] | — | Average life expectancy at birth, total, years | — | SG 1962 p.66 fn.1 / SG 1965 p.56 fn.1: 'Изчисленията са направени от БАН.' (Calculations made by the Bulgarian Academy of Sciences.) | 55 | `65.89`, `69.59`, `70.66` |
| 6 | `e0_male` | numeric | `scale` | `printed_agg_rate` | Мъже — средна продължителност на предстоящия живот в години (e°x) [age 0, p.66, p.56] / Общо-Мъже [Table 18/26] | — | Average life expectancy of remaining life at age 0, males, years | — | — | 55 | `64.17`, `67.82`, `68.81` |
| 7 | `e0_female` | numeric | `scale` | `printed_agg_rate` | Жени — средна продължителност на предстоящия живот в години (e°x) [age 0, p.66, p.56] / Общо-Жени [Table 18/26] | — | Average life expectancy of remaining life at age 0, females, years | — | — | 55 | `67.65`, `71.35`, `72.67` |
| 8 | `e1_male` | numeric | `scale` | `printed_agg_rate` | Мъже — средна продължителност на предстоящия живот в години (e°x) [age 1, p.66, p.56] | — | Average life expectancy of remaining life at age 1, males, years | — | — | 57 | `68.65`, `69.91`, `70.28` |
| 9 | `e1_female` | numeric | `scale` | `printed_agg_rate` | Жени — средна продължителност на предстоящия живот в години (e°x) [age 1, p.66, p.56] | — | Average life expectancy of remaining life at age 1, females, years | — | — | 57 | `71.38`, `73.04`, `73.81` |
| 10 | `e20_male` | numeric | `scale` | `printed_agg_rate` | Мъже — средна продължителност на предстоящия живот в години (e°x) [age 20] | — | Average life expectancy of remaining life at age 20, males, years | — | — | 57 | `51.85`, `52.32`, `52.40` |
| 11 | `e20_female` | numeric | `scale` | `printed_agg_rate` | Жени — средна продължителност на предстоящия живот в години (e°x) [age 20] | — | Average life expectancy of remaining life at age 20, females, years | — | — | 57 | `54.47`, `55.16`, `55.64` |
| 12 | `e60_male` | numeric | `scale` | `printed_agg_rate` | Мъже — средна продължителност на предстоящия живот в години (e°x) [age 60, p.67, p.57] | — | Average life expectancy of remaining life at age 60, males, years | — | — | 57 | `16.74`, `16.91`, `16.83` |
| 13 | `e60_female` | numeric | `scale` | `printed_agg_rate` | Жени — средна продължителност на предстоящия живот в години (e°x) [age 60, p.67, p.57] | — | Average life expectancy of remaining life at age 60, females, years | — | — | 57 | `18.23`, `18.54`, `18.64` |
| 14 | `q0_male` | numeric | `scale` | `printed_agg_rate` | Мъже — вероятност за умиране в течение на предстоящата година от живота (qx) [age 0, p.66, p.56] | — | Probability of dying within the forthcoming year of life at age 0 (q0), males | — | — | 57 | `0.078976`, `0.04371`, `0.03473` |
| 15 | `q0_female` | numeric | `scale` | `printed_agg_rate` | Жени — вероятност за умиране в течение на предстоящата година от живота (qx) [age 0, p.66, p.56] | — | Probability of dying within the forthcoming year of life at age 0 (q0), females | — | — | 57 | `0.065596`, `0.03643`, `0.02865` |
| 16 | `tfr` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Total fertility rate | — | — | 28 | `2.97`, `2.35`, `2.26` |
| 17 | `nrr` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Net reproduction rate | — | — | 28 | `1.11312`, `1.02399`, `0.99171` |
| 18 | `gfr_15_49_per1000` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | General fertility rate (ages 15–49), per 1,000 women | — | — | 50 | `69.7`, `62.8`, `59.9` |
| 19 | `asfr_15_19` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Age-specific fertility rate, ages 15–19 | — | — | 56 | `50.1`, `47.3`, `51.0` |
| 20 | `asfr_20_24` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Age-specific fertility rate, ages 20–24 | — | — | 56 | `188.4`, `164.9`, `196.6` |
| 21 | `asfr_25_29` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Age-specific fertility rate, ages 25–29 | — | — | 56 | `175.1`, `160.7`, `180.6` |
| 22 | `asfr_30_34` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Age-specific fertility rate, ages 30–34 | — | — | 56 | `99.0`, `95.0`, `100.5` |
| 23 | `asfr_35_39` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Age-specific fertility rate, ages 35–39 | — | — | 56 | `52.4`, `49.1`, `53.4` |
| 24 | `asfr_40_44` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Age-specific fertility rate, ages 40–44 | — | — | 56 | `16.2`, `13.0`, `17.3` |
| 25 | `asfr_45_plus` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Age-specific fertility rate, ages 45 and over | — | — | 56 | `4.0`, `2.4`, `4.6` |
| 26 | `mean_age_mother_all` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Mean age of mother, all births | — | — | 60 | `25.3`, `24.4`, `24.0` |
| 27 | `mean_age_mother_first` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Mean age of mother, first births | — | — | 60 | `22.2`, `21.9`, `22.0` |
| 28 | `extramarital_births_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Extramarital births, percent | — | — | 60 | `8.0`, `9.4`, `10.9` |
| 29 | `abortions_per_100_births` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Abortions per 100 births | — | — | 60 | `52.3`, `101.7`, `120.8` |
| 30 | `abortion_rate_per1000` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Abortion rate, per 1,000 women | — | — | 60 | `36.9`, `64.5`, `72.9` |
| 31 | `sex_ratio_births_m_per_1000f` | integer | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Sex ratio of births, males per 1,000 females | — | — | 19 | `1066`, `1065`, `1071` |
| 32 | `sex_ratio_deaths_m_per_1000f` | integer | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Sex ratio of deaths, males per 1,000 females | — | — | 19 | `1144`, `1137`, `1124` |
| 33 | `source_ref` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | Source reference identifier and pages | — | — | 0 | `NSI010002039_p66-67_pdf082-0...`, `NSI010002202_p56-57_pdf072-0...`, `NSI010002657_p58-59_pdf072-0...` |
| 34 | `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | — | Curator source note | — | — | 0 | `First postwar official PRB l...`, `Full age schedule from SG 19...`, `Rolling 3-year official life...` |
