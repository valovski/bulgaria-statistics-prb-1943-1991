# Per-Table Codebook: `housing_01_dwellings_utilities_censuses_1956_1985.csv`

- **Primary CSV:** [`datasets/02_censuses_and_surveys/tables/housing_01_dwellings_utilities_censuses_1956_1985.csv`](../../02_censuses_and_surveys/tables/housing_01_dwellings_utilities_censuses_1956_1985.csv) (`438` rows × `15` columns)
- **Layer:** `02_censuses_and_surveys`
- **Printed Title (BG):** 1. Жилищни сгради — общ брой и разпределение по вид (конструкция) (p. 1); 2. Жилищни сгради по вид (конструкция) и години на построяване (p. 5); 3. Брой на жилищата, жилищните стаи, жилищната площ, спомагателната площ и живущите... (p. 126); 4. Жилищни сгради по вид благоустройство (p. 19) [P_22_1_1956_1959]
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010001878_p1_pdf013; NSI010001878_p126_pdf138; NSI010001878_p5_pdf017; NSI010001878_p19_pdf031 (+ 38 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Archival Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) and Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `census_year` | integer | `scale` | `structural_key` | — | — | Census year | — | — | 0 | `1956`, `1965`, `1975` |
| 2 | `residence` | string | `nominal` | `structural_key` | градове; села; Градове; Села | — | Residence type (total / urban / rural) | — | — | 0 | `total`, `urban`, `rural` |
| 3 | `panel_section` | string | `nominal` | `structural_key` | — | — | Panel section identifier | — | — | 0 | `housing_stock_summary`, `construction_material`, `period_of_construction` |
| 4 | `category_bg` | string | `nominal` | `structural_key` | железобетонни; масивни; паянтови; години на построяване; вид благоустройство | — | Category label in Bulgarian | — | — | 0 | `Жилищни сгради — общо`, `Общо`, `Железобетонни` |
| 5 | `category_en` | string | `nominal` | `structural_key` | — | — | Category label in English | — | — | 0 | `Residential buildings — tota...`, `Total residential buildings`, `Reinforced concrete` |
| 6 | `buildings_n` | integer | `scale` | `printed_primary` | Жилищни сгради — брой | — | Residential buildings (number) | — | — | 248 | `1533507`, `15330`, `711960` |
| 7 | `dwellings_n` | integer | `scale` | `curator_derived` | жилища | — | Dwellings (number) | **D3:** Rule 1 hybrid unit scaling: 6 housing_stock_summary rows (1975 and 1985 total/urban/rural) = printed хил. бр. * 1,000 (SG 1980 Ch.IV T.36, SG 1991 p.330); all census rows directly printed 1:1 | — | 211 | `540582`, `2063240`, `2002968` |
| 8 | `useful_area_m2` | numeric | `scale` | `curator_derived` | жилищна площ — кв. м + спомагателна площ — кв. м (за 1956 г.) | — | Useful area (m2) | **D4:** Printed useful area (1965-1985); for 1956 bridged via D1 exact sum living_area_m2 + auxiliary_area_m2 | — | 255 | `20604366.4`, `101450112`, `99033764` |
| 9 | `living_area_m2` | numeric | `scale` | `curator_derived` | жилищна площ — кв. м | — | Living floor area (m2) | **D3:** Rule 1 hybrid unit scaling: 6 housing_stock_summary rows (1975 and 1985 total/urban/rural) = printed хил. м² * 1,000 (SG 1980 Ch.IV T.36, SG 1991 p.330); all census rows directly printed 1:1 | — | 255 | `14438054.6`, `85636346`, `83567757` |
| 10 | `inhabitants_n` | integer | `scale` | `printed_primary` | живущи лица | — | Inhabitants (persons) | — | — | 233 | `2419609`, `8078094`, `8000443` |
| 11 | `share_pct` | numeric | `scale` | `printed_agg_rate` | 38. Комунално-битово обслужване на населението: Относителен дял на населението, живущо във водоснабдените населени места от общото население — % / Относителен дял на населението, живущо в електрифицираните населени места от общото население — %; 26. Комунално-битово обслужване на населението: Относителен дял на населението, живущо във водоснабдените населени места, от общото население — % / Относителен дял на населението, живущо в електрифицираните населени места, от общото население — %; 2. Структура на наличните жилища по брой на стаите  /  (Проценти); 4. Водоснабдени населени места и население в тях: Относителен дял на водоснабдените населени места от общия им брой — %; 8. Електрифицирани населени места и население в тях: Относителен дял на електрифицираните населени места от общия им брой — %; Изследване ГС-86 (текст): ... на сто | — | Percentage share (%) | — | — | 376 | `95.4`, `99.8`, `100.0` |
| 12 | `per_capita_or_rate` | numeric | `scale` | `printed_agg_rate` | 6. ЖИЛИЩНА ПЛОЩ НА ЛИЦЕ ОТ НАСЕЛЕНИЕТО /м²/  /  Жилищна площ; 7. СРЕДЕН БРОЙ ЛИЦА НА ЕДНА СТАЯ И ЕДНО ЖИЛИЩЕ  /  На една стая / На едно жилище; 36. Жилищен фонд  /  На 1000 души от населението: Жилища — бр. / Полезна площ — м² / в т. ч. жилищна площ — м²; 38. Комунално-битово обслужване на населението: Топлофицирани жилища на 1000 жилища в топлофицираните градове — бр.; 1. Жилищен фонд  /  На 1000 човека от населението: Жилища — бр. / Полезна площ — м² / в т. ч. жилищна площ; 6. Канализация в градовете: Градове с канализационна мрежа—бр.; 7. Електрификация: Електрифицирани населени места—бр.; 4. Водоснабдени населени места и население в тях: Водоснабдени населени места | — | Per capita area or occupancy rate | — | Long-format value column governed by the companion unit column: mixes per-capita/per-1,000/per-dwelling/per-room rates with raw counts of cities/settlements (cities_n, settlements_n). | 401 | `10.1`, `1.7`, `3.9` |
| 13 | `rate_unit` | string | `nominal` | `structural_key` | — | — | Unit for per capita area or occupancy rate | — | — | 401 | `m2_per_capita`, `persons_per_room`, `persons_per_dwelling` |
| 14 | `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier | — | — | 0 | `NSI010001878_p1_pdf013`, `NSI010001878_p126_pdf138`, `NSI010001878_p5_pdf017` |
| 15 | `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | — | 0 | `1 Dec 1956 Housing Census, T...`, `1 Dec 1965 Housing Census (S...`, `1 Dec 1965 Census (1975 Cens...` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`dwellings_n` (`D3`):** Rule 1 hybrid unit scaling: 6 housing_stock_summary rows (1975 and 1985 total/urban/rural) = printed хил. бр. * 1,000 (SG 1980 Ch.IV T.36, SG 1991 p.330); all census rows directly printed 1:1
- **`useful_area_m2` (`D4`):** Printed useful area (1965-1985); for 1956 bridged via D1 exact sum living_area_m2 + auxiliary_area_m2
- **`living_area_m2` (`D3`):** Rule 1 hybrid unit scaling: 6 housing_stock_summary rows (1975 and 1985 total/urban/rural) = printed хил. м² * 1,000 (SG 1980 Ch.IV T.36, SG 1991 p.330); all census rows directly printed 1:1
