# Per-Table Diplomatic Codebook: `households_01_budgets_social_groups_1965_1990.csv`

- **Primary CSV:** [`datasets/02_censuses_and_surveys/tables/households_01_budgets_social_groups_1965_1990.csv`](../../02_censuses_and_surveys/tables/households_01_budgets_social_groups_1965_1990.csv) (`942` rows × `13` columns)
- **Layer:** `02_censuses_and_surveys`
- **Printed Title (BG):** 39-41. Паричен разход на домакинствата (общо, на работниците, на интелигенцията и служещите) през 1990 г. по видове и месеци (BD_BD_61_1_1965-90_1991, PDF pp. 41-43)
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010004302 pp. p. 21 (Tables 11-12); NSI010004365 pp. p. 20 (Tables 9-10); NSI010004302 pp. p. 22 (Tables 13-14); NSI010004302 pp. p. 23 (Tables 15-16) (+ 10 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | — | — | Year | — | — | 0 | `1965`, `1970`, `1975` |
| 2 | `social_group_bg` | string | `nominal` | `structural_key` | домакинствата (общо / на работниците / на интелигенцията и служещите) | — | Social group in Bulgarian | — | — | 0 | `Общо`, `Работници`, `Интелигенция и служещи` |
| 3 | `social_group_en` | string | `nominal` | `structural_key` | — | — | Social group in English | — | — | 0 | `total_households`, `workers`, `intelligentsia_employees` |
| 4 | `budget_side` | string | `nominal` | `structural_key` | — | — | Budget side (income or expenditure) | — | — | 0 | `income`, `expenditure` |
| 5 | `item_level` | string | `nominal` | `structural_key` | — | — | Hierarchy level of budget item | — | — | 0 | `grand_total`, `subtotal`, `component` |
| 6 | `item_bg` | string | `nominal` | `structural_key` | Видове разходи | — | Budget item in Bulgarian | — | — | 0 | `ОБЩО`, `ОБЩ ДОХОД`, `Работна заплата` |
| 7 | `item_en` | string | `nominal` | `structural_key` | — | — | Budget item in English | — | — | 0 | `Grand total (total income pl...`, `Total income`, `Wages and salaries` |
| 8 | `leva_per_household` | integer | `scale` | `printed_agg_rate` | СРЕДНО НА ДОМАКИНСТВО — ЛЕВОВЕ | — | Average per household (leva) | — | — | 0 | `2486`, `2246`, `1453` |
| 9 | `leva_per_capita` | integer | `scale` | `printed_agg_rate` | СРЕДНО НА ЛИЦЕ — ЛЕВОВЕ | — | Average per person (leva) | — | — | 0 | `691`, `624`, `403` |
| 10 | `pct_share` | numeric | `scale` | `printed_agg_rate` | 12. СТРУКТУРА НА ОБЩИЯ ДОХОД НА ДОМАКИНСТВАТА ПО ИЗТОЧНИЦИ (Проценти)  /  <Година>; 28. СТРУКТУРА НА ОБЩИЯ РАЗХОД НА ДОМАКИНСТВАТА ПО ВИДОВЕ (Проценти)  /  <Година>; 10. СТРУКТУРА НА ОБЩИЯ ДОХОД НА ДОМАКИНСТВАТА ПО ИЗТОЧНИЦИ (Проценти)  /  <Година>; 22. СТРУКТУРА НА ОБЩИЯ РАЗХОД НА ДОМАКИНСТВАТА ПО ГРУПИ РАЗХОДИ (Проценти)  /  <Година> | — | Percentage share (%) | — | — | 234 | `100.0`, `64.6`, `0` |
| 11 | `source_nsi_id` | string | `nominal` | `structural_key` | — | — | NSI source publication identifier | — | — | 0 | `NSI010004302`, `NSI010004365` |
| 12 | `source_pages` | string | `nominal` | `structural_key` | — | — | Source page numbers | — | — | 0 | `p. 21 (Tables 11-12)`, `p. 20 (Tables 9-10)`, `p. 22 (Tables 13-14)` |
| 13 | `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | — | 0 | `In cash and kind; up to 1981...`, `In cash and kind; 1991 price...`, `In cash and kind; comparable...` |
