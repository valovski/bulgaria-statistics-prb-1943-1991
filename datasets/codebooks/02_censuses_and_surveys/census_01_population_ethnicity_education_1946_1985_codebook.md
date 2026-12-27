# Per-Table Diplomatic Codebook: `census_01_population_ethnicity_education_1946_1985.csv`

- **Primary CSV:** [`datasets/02_censuses_and_surveys/tables/census_01_population_ethnicity_education_1946_1985.csv`](../../02_censuses_and_surveys/tables/census_01_population_ethnicity_education_1946_1985.csv) (`286` rows × `13` columns)
- **Layer:** `02_censuses_and_surveys`
- **Printed Title (BG):** 1. Население според преброяванията (SG 1991, p. 27); Таблица 1. Налично население в Републиката, разпределено по възраст във връзка със семейното положение и вярата (P_22_1946_1949_Kn1, pp. 2-4)
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010004361_p27_pdf051; NSI010001574_p2-7_pdf006-011; NSI010001872_p26-27_pdf040-041; NSI010002486_p15_pdf029 (+ 13 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `census_year` | integer | `scale` | `structural_key` | Години | — | Census years | — | — | 0 | `1946`, `1956`, `1965` |
| 2 | `panel_section` | string | `nominal` | `structural_key` | — | — | Panel section identifier | — | — | 0 | `sex_residence`, `age_group`, `education_level_age8plus` |
| 3 | `universe_scope` | string | `nominal` | `structural_key` | — | — | Population universe scope | — | — | 0 | `all_population`, `age_8_plus`, `cities_only_population` |
| 4 | `category_bg` | string | `nominal` | `structural_key` | В градовете; В селата; Възраст; Семейно положение; Вяра | — | Category label in Bulgarian | — | — | 0 | `В градовете`, `В селата`, `0-4` |
| 5 | `category_en` | string | `nominal` | `structural_key` | — | — | Category label in English | — | — | 0 | `Urban`, `Rural`, `0-4 years` |
| 6 | `total` | integer | `scale` | `printed_agg_rate` | всичко; общо | — | Total population (persons) | — | — | 0 | `1735188`, `5294161`, `2556071` |
| 7 | `male` | integer | `scale` | `printed_primary` | мъже; м | — | Male population (persons) | — | — | 8 | `888538`, `2628236`, `1276670` |
| 8 | `female` | integer | `scale` | `printed_primary` | жени; ж | — | Female population (persons) | — | — | 8 | `846650`, `2665925`, `1279401` |
| 9 | `urban` | integer | `scale` | `printed_primary` | В градовете; Градско | — | Urban population (persons) | — | — | 73 | `1735188`, `2556071`, `3822824` |
| 10 | `rural` | integer | `scale` | `printed_primary` | В селата | — | Rural population (persons) | — | — | 126 | `5294161`, `5057638`, `4405042` |
| 11 | `share_pct` | numeric | `scale` | `printed_agg_rate` | Относителен дял на градското население от общото население на страната | — | Relative share (%) | — | — | 238 | `24.7`, `33.6`, `46.5` |
| 12 | `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier | — | — | 0 | `NSI010004361_p27_pdf051`, `NSI010001574_p2-7_pdf006-011`, `NSI010001872_p26-27_pdf040-0...` |
| 13 | `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | — | 0 | `Census date 31.XII.1946 (de ...`, `Census date 1.XII.1956 (de f...`, `Census date 1.XII.1965 (perm...` |
