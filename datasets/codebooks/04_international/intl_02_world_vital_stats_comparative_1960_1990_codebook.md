# Per-Table Diplomatic Codebook: `intl_02_world_vital_stats_comparative_1960_1990.csv`

- **Primary CSV:** [`datasets/04_international/tables/intl_02_world_vital_stats_comparative_1960_1990.csv`](../../04_international/tables/intl_02_world_vital_stats_comparative_1960_1990.csv) (`396` rows × `17` columns)
- **Layer:** `04_international`
- **Printed Title (BG):** I. ТЕРИТОРИЯ И НАСЕЛЕНИЕ. 3. Население към средата на годината (p. 595); 6. Раждаемост (p. 601); 7. Смъртност (p. 602); 8. Детска смъртност (p. 603) [SG 1980]
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010003535_p595_pdf652; NSI010003535_p601_pdf658; NSI010003535_p602_pdf659; NSI010003535_p603_pdf660; NSI010003535_p604_pdf661; NSI010003535_p606_pdf663; NSI010003535_p605_pdf662; NSI010003535_p595_pdf652; NSI010003535_p601_pdf658; NSI010003535_p602_pdf659; NSI010003535_p603_pdf660; NSI010003535_p604_pdf661; NSI010003535_p606_pdf663; NSI010004437_p372_pdf404; NSI010004437_p378_pdf410; NSI010004437_p379_pdf411; NSI010004437_p380_pdf412; NSI010004437_p381_pdf413; NSI010004361_p501_pdf553; NSI010004437_p372_pdf404; NSI010004437_p378_pdf410; NSI010004437_p379_pdf411; NSI010004437_p380_pdf412; NSI010004437_p381_pdf413; NSI010004361_p501_pdf553; NSI010004437_p382_pdf414 (+ 40 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `country_code_iso3` | string | `nominal` | `structural_key` | — | — | ISO 3166-1 alpha-3 country code (curator-assigned) | — | — | 0 | `AUS`, `AUT`, `ALB` |
| 2 | `country_bg` | string | `nominal` | `structural_key` | Страни | — | Countries (Bulgarian) | — | — | 0 | `Австралия`, `Австрия`, `Албания` |
| 3 | `country_en` | string | `nominal` | `structural_key` | — | — | Countries (English) | — | — | 0 | `Australia`, `Austria`, `Albania` |
| 4 | `bloc` | string | `nominal` | `structural_key` | — | — | Geopolitical / economic bloc (curator-assigned) | — | — | 0 | `OECD_West`, `Non_Aligned_Socialist`, `CMEA` |
| 5 | `year` | integer | `scale` | `structural_key` | 1960; 1965; 1970; 1975; ... | — | Year | — | — | 0 | `1960`, `1965`, `1970` |
| 6 | `pop_mid_ths` | integer | `scale` | `curator_derived` | Население към средата на годината (Милиони) | — | Mid-year population (thousands, scaled from printed millions) | **D3:** All rows (SG 1980 p.595, SG 1991-1992 p.373): printed mid-year population in millions (Милиони) * 1,000 | — | 9 | `10280`, `11390`, `12510` |
| 7 | `birth_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | Живородени на 1 000 души от населението | — | Live births per 1,000 population | — | — | 16 | `22.4`, `19.7`, `20.6` |
| 8 | `death_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | Умрели на 1 000 души от населението | — | Deaths per 1,000 population | — | — | 17 | `8.6`, `8.8`, `9.0` |
| 9 | `natural_increase_per_1000` | numeric | `scale` | `curator_derived` | — | — | Natural increase per 1,000 population (birth rate minus death rate) | **D2:** birth_rate_per_1000 - death_rate_per_1000 | — | 22 | `13.8`, `10.9`, `11.6` |
| 10 | `infant_mortality_per_1000` | numeric | `scale` | `printed_agg_rate` | Умрели деца на възраст до 1 година на 1 000 живородени | — | Deaths of children under age 1 year per 1,000 live births | — | — | 70 | `20.2`, `18.5`, `17.9` |
| 11 | `marriage_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | I. ТЕРИТОРИЯ И НАСЕЛЕНИЕ  /  11. Бракове и бракоразводи  /  (На 1000 човека от населението)  /  Сключени бракове | — | Marriage rate per 1,000 population | — | — | 93 | `7.3`, `8.3`, `9.3` |
| 12 | `divorce_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | I. ТЕРИТОРИЯ И НАСЕЛЕНИЕ  /  11. Бракове и бракоразводи  /  (На 1000 човека от населението)  /  Бракоразводи | — | Divorce rate per 1,000 population | — | SG 1980 p. 606 footnote 1: Законът не предвижда „развод“ в смисъла, използуван тук (for selected countries). | 145 | `0.65`, `0.75`, `0.98` |
| 13 | `life_exp_period` | string | `nominal` | `structural_key` | — | — | Life expectancy reference period | — | — | 258 | `1960-62`, `1965-67`, `1987` |
| 14 | `life_exp_male` | numeric | `scale` | `printed_agg_rate` | I. ТЕРИТОРИЯ И НАСЕЛЕНИЕ  /  10. Средна продължителност на предстоящия живот  /  Години на  /  мъжете | — | Life expectancy at birth, male (years) | — | — | 258 | `67.92`, `67.63`, `73.03` |
| 15 | `life_exp_female` | numeric | `scale` | `printed_agg_rate` | I. ТЕРИТОРИЯ И НАСЕЛЕНИЕ  /  10. Средна продължителност на предстоящия живот  /  Години на  /  жените | — | Life expectancy at birth, female (years) | — | — | 258 | `74.18`, `74.15`, `79.46` |
| 16 | `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier | — | — | 0 | `NSI010003535_p595_pdf652; NS...`, `NSI010004437_p372_pdf404; NS...`, `NSI010004437_p372_pdf404` |
| 17 | `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | — | 0 | `Secondary UN Demographic Yea...` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`pop_mid_ths` (`D3`):** All rows (SG 1980 p.595, SG 1991-1992 p.373): printed mid-year population in millions (Милиони) * 1,000
- **`natural_increase_per_1000` (`D2`):** birth_rate_per_1000 - death_rate_per_1000
