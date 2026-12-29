# Per-Table Codebook: `education_01_schools_universities_1944_1991.csv`

- **Primary CSV:** [`datasets/01_national_time_series/tables/education_01_schools_universities_1944_1991.csv`](../../01_national_time_series/tables/education_01_schools_universities_1944_1991.csv) (`47` rows × `26` columns)
- **Layer:** `01_national_time_series`
- **Printed Title (BG):** XVI. ПРОСВЕТА — 3. Учебни заведения, преподаватели и учащи се [SG 1975 p.343]; XV. ПРОСВЕТА — 1. Детски градини и площадки [SG 1965 p.330]; 29. Студенти, завършили курса на образованието във висшите учебни заведения [SG 1965 p.341]; XVI. Образование — 1. Учебни заведения по години [SG 1949 p.294]
- **Printed Title (FR):** XVI. Instruction — A. Aperçu général — 1. Etablissements d'enseignement par années — établissements, corps enseignant et élèves [SG 1949 p.294]
- **Source Volume / Pages:** NSI010003087_p343_pdf385; NSI010002202_p330_pdf380; NSI010002202_p341_pdf391; NSI010001567_p294_pdf306; NSI010001934_p290_pdf324; NSI010001934_p291_pdf325; NSI010001934_p293_pdf327; NSI010001934_p294_pdf328; NSI010001934_p296_pdf330; NSI010001934_p298_pdf332; NSI010001934_p299_pdf333; NSI010001934_p290_pdf324; NSI010001934_p291_pdf325; NSI010001934_p298_pdf332 (+ 25 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Archival Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) and Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | [not printed separately; derived from school_year start] | — | Start calendar year of school year | — | — | 0 | `1944`, `1945`, `1946` |
| 2 | `school_year` | string | `nominal` | `structural_key` | 1944/45 [Table 3 p.343, Table 1 p.330] / Години [p.294] | Années [p.294] | School year | — | — | 0 | `1944/45`, `1945/46`, `1946/47` |
| 3 | `kindergartens_n` | integer | `scale` | `printed_primary` | Детски градини и площадки — Общо [p.330] | Etablissements d'enseignement — Ecoles enfantines [p.294] | Kindergartens and playgrounds, total | — | SG 1965 p.330 fn.1: 'Не са включени детски градини, издържани от различни благотворителни дружества, чийто брой е незначителен.' (Excludes kindergartens maintained by charitable societies.) | 0 | `243`, `426`, `663` |
| 4 | `kindergarten_teachers_n` | integer | `scale` | `printed_primary` | Възпитатели — Общо [p.330] | — | Kindergarten educators, total | — | — | 0 | `292`, `477`, `741` |
| 5 | `kindergarten_children_n` | integer | `scale` | `printed_primary` | Деца — Общо [p.330] | — | Kindergarten children, total | — | — | 0 | `11334`, `19435`, `28961` |
| 6 | `general_schools_n` | integer | `scale` | `printed_primary` | Общообразователни трудово-политехн. училища — учебни заведения [p.343] | — | General labor-polytechnic schools, educational establishments | — | — | 0 | `7932`, `8464`, `8921` |
| 7 | `general_teachers_n` | integer | `scale` | `printed_primary` | Общообразователни трудово-политехн. училища — преподаватели [p.343] | — | General labor-polytechnic schools, teachers | — | — | 0 | `29697`, `30995`, `34523` |
| 8 | `general_students_n` | integer | `scale` | `printed_primary` | Общообразователни трудово-политехн. училища — учащи се [p.343] | — | General labor-polytechnic schools, students | — | — | 0 | `1052566`, `1090633`, `1075506` |
| 9 | `special_schools_n` | integer | `scale` | `printed_primary` | Училища за бавноразвиващи се, трудновъзпитаеми, глухонеми, слепи и с говорни недостатъци деца — учебни заведения [p.343] | Ecoles spéciales / Instituts pour enfants à infirmités physiques [p.294] | Schools for mentally handicapped, hard-to-educate, deaf-mute, blind, and speech-impaired children, establishments | — | — | 1 | `4`, `5`, `9` |
| 10 | `special_students_n` | integer | `scale` | `printed_primary` | Училища за бавноразвиващи се, трудновъзпитаеми, глухонеми, слепи и с говорни недостатъци деца — учащи се [p.343] | — | Schools for mentally handicapped, hard-to-educate, deaf-mute, blind, and speech-impaired children, students | — | — | 1 | `208`, `327`, `362` |
| 11 | `vocational_tech_schools_n` | integer | `scale` | `curator_derived` | Професион.-техн. училища — учебни заведения [p.343] | Ecoles professionnelles [p.294] | Vocational-technical schools, educational establishments | **D1:** Rule 1 hybrid sum: 1944-1964 directly printed 1:1; 1965-1991 = ПТУ + СПТУ printed rows summed (SG 1973 p.343 - SG 1992 p.252) | — | 3 | `323`, `131`, `187` |
| 12 | `vocational_tech_students_n` | integer | `scale` | `curator_derived` | Професион.-техн. училища — учащи се [p.343] | — | Vocational-technical schools, students | **D1:** Rule 1 hybrid sum: 1944-1964 directly printed 1:1; 1965-1991 = ПТУ students + СПТУ students summed (SG 1973 p.343 - SG 1992 p.252) | — | 3 | `28018`, `32561`, `35724` |
| 13 | `technicum_art_schools_n` | integer | `scale` | `printed_primary` | Техникуми и училища по изкуствата — учебни заведения [p.343] | — | Technicums and art schools, educational establishments | — | — | 3 | `62`, `205`, `175` |
| 14 | `technicum_art_students_n` | integer | `scale` | `printed_primary` | Техникуми и училища по изкуствата — учащи се [p.343] | — | Technicums and art schools, students | — | — | 3 | `21212`, `52768`, `61594` |
| 15 | `semi_higher_institutions_n` | integer | `scale` | `printed_primary` | Полувисши институти — учебни заведения [p.343] | Etablissements d'enseignement supérieur incomplet [p.294] | Semi-higher institutes, educational establishments | — | — | 0 | `9`, `11`, `20` |
| 16 | `semi_higher_students_n` | integer | `scale` | `printed_primary` | Полувисши институти — учащи се [p.343] | — | Semi-higher institutes, students | — | — | 0 | `1697`, `1839`, `3332` |
| 17 | `higher_edu_institutions_n` | integer | `scale` | `printed_primary` | Висши учебни заведения — учебни заведения [p.343] | Etablissements d'enseignement supérieur complet [p.294] | Higher educational establishments, number | — | — | 1 | `7`, `9`, `10` |
| 18 | `higher_edu_teachers_n` | integer | `scale` | `printed_primary` | Висши учебни заведения — преподаватели [p.343] | — | Higher educational establishments, teachers | — | — | 1 | `803`, `699`, `1012` |
| 19 | `higher_edu_students_total` | integer | `scale` | `printed_primary` | Висши учебни заведения — учащи се [p.343] | — | Higher educational establishments, students | — | — | 1 | `26412`, `42540`, `46579` |
| 20 | `higher_edu_students_female` | integer | `scale` | `printed_primary` | Висши учебни заведения  /  учащи се  /  в т. ч. жени (Табл. 30 с. 341: Редовни студенти — жени) | — | Higher educational establishments, female students | — | — | 22 | `21834`, `25107`, `28356` |
| 21 | `higher_edu_graduates_total` | integer | `scale` | `printed_agg_rate` | 29. Студенти, завършили курса на образованието във висшите учебни заведения — Общо¹) [p.341] | — | Students who completed higher education course, total | — | SG 1965 p.341 fn.1: 'Без завършилите в чужбина.' (Excluding graduates abroad.) | 3 | `1989`, `3350`, `6145` |
| 22 | `total_schools_excl_kindergartens` | integer | `scale` | `printed_agg_rate` | Общо — учебни заведения [Table 3, p.343] | — | Total educational establishments (excluding kindergartens) | — | — | 1 | `8337`, `8869`, `9359` |
| 23 | `total_teachers_excl_kindergartens` | integer | `scale` | `printed_agg_rate` | Общо — преподаватели [Table 3, p.343] | — | Total teachers (excluding kindergarten educators) | — | — | 1 | `32565`, `33824`, `37931` |
| 24 | `total_students_excl_kindergartens` | integer | `scale` | `printed_agg_rate` | Общо — учащи се [Table 3, p.343] | — | Total students (excluding kindergarten children) | — | — | 1 | `1130113`, `1187120`, `1181239` |
| 25 | `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier and pages | — | — | 0 | `NSI010003087_p343_pdf385; NS...`, `NSI010001567_p294_pdf306`, `NSI010001934_p290_pdf324; NS...` |
| 26 | `source_note` | string | `nominal` | `structural_key` | — | — | Curator source note | — | — | 0 | `Kindergartens exclude minor ...`, `Pre-1948 classification: tea...`, `Category sums across SG1960 ...` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`vocational_tech_schools_n` (`D1`):** Rule 1 hybrid sum: 1944-1964 directly printed 1:1; 1965-1991 = ПТУ + СПТУ printed rows summed (SG 1973 p.343 - SG 1992 p.252)
- **`vocational_tech_students_n` (`D1`):** Rule 1 hybrid sum: 1944-1964 directly printed 1:1; 1965-1991 = ПТУ students + СПТУ students summed (SG 1973 p.343 - SG 1992 p.252)
