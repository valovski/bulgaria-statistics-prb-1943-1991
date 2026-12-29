# Per-Table Codebook: `living_standards_02_wage_income_inequality_1989.csv`

- **Primary CSV:** [`datasets/02_censuses_and_surveys/tables/living_standards_02_wage_income_inequality_1989.csv`](../../02_censuses_and_surveys/tables/living_standards_02_wage_income_inequality_1989.csv) (`223` rows × `13` columns)
- **Layer:** `02_censuses_and_surveys`
- **Printed Title (BG):** IV. ЖИЗНЕНО РАВНИЩЕ НА НАСЕЛЕНИЕТО — 6. Разпределение на персонала, зает в народното стопанство, според месечния размер на работната заплата през месец декември 1989 г. по категории персонал (SG 1990, стр. 81)
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010004298 pp. p. 81 (PDF p. 103); NSI010004298 pp. p. 84 (PDF p. 106); NSI010004298 pp. p. 85 (PDF p. 109); NSI010004298 pp. p. 87 (PDF p. 111)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Archival Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) and Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | — | — | Year | — | — | 0 | `1989`, `1980`, `1984` |
| 2 | `panel` | string | `nominal` | `structural_key` | — | — | Panel identifier | — | — | 0 | `A_monthly_wage_brackets_dec1...`, `B_social_minimum_1989`, `C_monthly_pension_brackets_1...` |
| 3 | `subgroup_en` | string | `nominal` | `structural_key` | — | — | Subgroup label in English | — | — | 0 | `total_personnel`, `workers`, `specialists` |
| 4 | `bracket_bg` | string | `nominal` | `structural_key` | — | — | Wage, income, or pension bracket in Bulgarian | — | — | 0 | `Общо`, `До 160`, `161-180` |
| 5 | `bracket_en` | string | `nominal` | `structural_key` | — | — | Wage, income, or pension bracket in English | — | — | 0 | `Total`, `Up to 160 leva`, `161-180 leva` |
| 6 | `lower_leva` | integer | `scale` | `structural_key` | — | — | Lower bound of bracket (leva) | — | — | 52 | `0`, `161`, `181` |
| 7 | `upper_leva` | integer | `scale` | `structural_key` | — | — | Upper bound of bracket (leva) | — | — | 75 | `160`, `180`, `200` |
| 8 | `count_or_share_value` | numeric | `scale` | `printed_agg_rate` | IV. ЖИЗНЕНО РАВНИЩЕ НА НАСЕЛЕНИЕТО  /  6. Разпределение на персонала... (Проценти) / 8. Социален минимум... (На човек; На домакинство) / 13. Пенсии според месечния размер на една пенсия (Хиляди броеве) / 16. Домакинства според размера на дохода на човек... (Проценти) / 20–21. Разпределение на спестовните и жилищно-спестовните влогове... (Проценти от общия брой на влоговете) | — | Distribution share or leva amount | — | SG 1990 p. 81 footnote 1 (Table 6): Само работилите през м. декември 1989 г. без новоназначените, напусналите и тези в отпуск по болест и безплатен отпуск.  /  Long-format value column governed by companion unit column across SG 1990 Tables 6, 8, 13, 16, 20, 21 (mixes %, leva/month, and thousand pensions). | 0 | `100.0`, `9.3`, `6.8` |
| 9 | `value_unit` | string | `nominal` | `structural_key` | — | — | Unit of measurement | — | — | 0 | `percent`, `leva_per_capita_per_month`, `leva_per_household_per_month` |
| 10 | `pct_share` | numeric | `scale` | `printed_agg_rate` | IV. ЖИЗНЕНО РАВНИЩЕ НА НАСЕЛЕНИЕТО  /  13. Пенсии според месечния размер на една пенсия  /  Относителен дял (и Проценти в табл. 6, 16, 20, 21) | — | Percentage share (%) | — | — | 28 | `100.0`, `9.3`, `6.8` |
| 11 | `source_nsi_id` | string | `nominal` | `structural_key` | — | — | NSI source publication identifier | — | — | 0 | `NSI010004298` |
| 12 | `source_pages` | string | `nominal` | `structural_key` | — | — | Source page numbers | — | — | 0 | `p. 81 (PDF p. 103)`, `p. 84 (PDF p. 106)`, `p. 85 (PDF p. 109)` |
| 13 | `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | — | 0 | `SG 1990 Ch. IV Table 6 (p. 8...`, `SG 1990 Ch. IV Table 8 (p. 8...`, `SG 1990 Ch. IV Table 13 (p. ...` |
