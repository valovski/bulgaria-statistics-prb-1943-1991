# Per-Table Diplomatic Codebook: `sociology_01_town_and_village_1986.csv`

- **Primary CSV:** [`datasets/02_censuses_and_surveys/tables/sociology_01_town_and_village_1986.csv`](../../02_censuses_and_surveys/tables/sociology_01_town_and_village_1986.csv) (`625` rows × `12` columns)
- **Layer:** `02_censuses_and_surveys`
- **Printed Title (BG):** Таблица 1. Разпределение на изследваните лица по социални групи (p. 288); Степен на образование (p. 60); Разпределение на заетите лица по сфери на обществена дейност и според занятието (pp. 35-36) [P_22_1985_III_1988]
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010004148_p288_pdf289; NSI010004148_p60_pdf061; NSI010004148_p35_pdf036; NSI010004148_p36_pdf037 (+ 18 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `survey_year` | integer | `scale` | `structural_key` | 1968 г.; 1986 г. | — | Survey year | — | — | 0 | `1986`, `1968`, `1962` |
| 2 | `panel_section` | string | `nominal` | `structural_key` | — | — | Panel section identifier | — | — | 0 | `social_class_structure`, `education_attainment`, `employment_spheres_and_occup...` |
| 3 | `row_group_bg` | string | `nominal` | `structural_key` | Социални групи; Степен на образование; Изследвани лица | — | Row group label in Bulgarian | — | — | 0 | `Основни социални групи`, `Подгрупи по квалификация`, `Изследвани лица (16+ г.)` |
| 4 | `row_group_en` | string | `nominal` | `structural_key` | — | — | Row group label in English | — | — | 0 | `Main social groups`, `Qualification subgroups`, `All respondents (aged 16+)` |
| 5 | `category_bg` | string | `nominal` | `structural_key` | Социални групи; Степен на образование; Материално производство / Социално управление | — | Category label in Bulgarian | — | — | 0 | `Общо`, `1. Работници`, `2. Селскостопански работници` |
| 6 | `category_en` | string | `nominal` | `structural_key` | — | — | Category label in English | — | — | 0 | `Total respondents`, `1. Workers`, `2. Agricultural and forestry...` |
| 7 | `subgroup_bg` | string | `nominal` | `structural_key` | общо; град; село; мъже; жени | — | Subgroup label in Bulgarian (total / urban / rural / men / women) | — | — | 0 | `Общо`, `Град`, `Село` |
| 8 | `subgroup_en` | string | `nominal` | `structural_key` | — | — | Subgroup label in English | — | — | 0 | `Total`, `Urban`, `Rural` |
| 9 | `share_pct` | numeric | `scale` | `printed_agg_rate` | Проценти; (в проценти) | — | Share (in percent) | — | — | 4 | `100.0`, `50.38`, `23.28` |
| 10 | `unit` | string | `nominal` | `structural_key` | Проценти; (в проценти) | — | Unit of measurement | — | — | 0 | `percent` |
| 11 | `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier | — | — | 0 | `NSI010004148_p288_pdf289`, `NSI010004148_p60_pdf061`, `NSI010004148_p35_pdf036` |
| 12 | `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | — | 0 | `Town and Village 86 empirica...`, `Town and Village 68 vs 86 co...` |
