# Per-Table Diplomatic Codebook: `intl_01_cmea_oecd_macro_living_standards_1960_1990.csv`

- **Primary CSV:** [`datasets/04_international/tables/intl_01_cmea_oecd_macro_living_standards_1960_1990.csv`](../../04_international/tables/intl_01_cmea_oecd_macro_living_standards_1960_1990.csv) (`240` rows × `23` columns)
- **Layer:** `04_international`
- **Printed Title (BG):** I. ТЕРИТОРИЯ И НАСЕЛЕНИЕ. 3. Население към средата на годината (p. 595); II. ПРОМИШЛЕНОСТ. 2. Електроенергия (p. 608); 10. Стомана (p. 614); 17. Цимент (p. 618) [SG 1980]
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010003535_p595_pdf652; NSI010003535_p608_pdf665; NSI010003535_p614_pdf671; NSI010003535_p618_pdf675; NSI010003535_p595_pdf652; NSI010003535_p608_pdf665; NSI010003535_p614_pdf671; NSI010003535_p618_pdf675; NSI010003535_p661_pdf718; NSI010003535_p595_pdf652; NSI010003535_p608_pdf665; NSI010003535_p614_pdf671; NSI010003535_p618_pdf675; NSI010003535_p632_pdf689; NSI010003535_p650_pdf707; NSI010003535_p651_pdf708; NSI010003535_p661_pdf718; NSI010004437_p372_pdf404; NSI010004437_p383_pdf415; NSI010004437_p384_pdf416; NSI010004437_p390_pdf422; NSI010004437_p393_pdf425; NSI010004437_p410_pdf442; NSI010004437_p435_pdf467; NSI010004437_p436_pdf468; NSI010004437_p445_pdf475; NSI010004437_p450_pdf480 (+ 68 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `country_code_iso3` | string | `nominal` | `structural_key` | — | — | ISO 3166-1 alpha-3 country code (curator-assigned) | — | — | 0 | `BGR`, `SUN`, `DDR` |
| 2 | `country_bg` | string | `nominal` | `structural_key` | Страни | — | Countries (Bulgarian) | — | — | 0 | `България`, `СССР`, `ГДР` |
| 3 | `country_en` | string | `nominal` | `structural_key` | — | — | Countries (English) | — | — | 0 | `Bulgaria`, `USSR`, `East Germany (GDR)` |
| 4 | `bloc` | string | `nominal` | `structural_key` | — | — | Geopolitical / economic bloc (curator-assigned) | — | — | 0 | `CMEA`, `Non_Aligned_Socialist`, `OECD_West` |
| 5 | `year` | integer | `scale` | `structural_key` | 1960; 1965; 1970; 1975; ... | — | Year | — | — | 0 | `1960`, `1970`, `1975` |
| 6 | `population_mid_ths` | integer | `scale` | `curator_derived` | Население към средата на годината (Милиони) | — | Mid-year population (thousands, scaled from printed millions) | **D3:** All rows (SG 1980 p.595, SG 1991-1992 p.372): printed mid-year population in millions (Милиони) * 1,000 | — | 0 | `7870`, `8490`, `8720` |
| 7 | `industrial_output_idx_1980` | integer | `scale` | `printed_agg_rate` | II. ПРОМИШЛЕНОСТ  /  1. Индекси на промишленото производство  /  (1980 = 100) | — | Industrial output index (1980 = 100) | — | — | 101 | `100`, `124`, `141` |
| 8 | `electricity_mln_kwh` | integer | `scale` | `printed_primary` | Електроенергия (Милиони киловатчасове) | — | Electricity production (million kWh) | — | — | 3 | `4657`, `19513`, `25235` |
| 9 | `electricity_per_capita_kwh` | integer | `scale` | `curator_derived` | — | — | Electricity production per capita (kWh, derived from total and mid-year population) | **D2:** 1000 * electricity_mln_kwh / pop_mid_ths | — | 3 | `592`, `2298`, `2894` |
| 10 | `steel_ths_t` | integer | `scale` | `printed_primary` | Стомана (Хиляди тонове) | — | Steel production (thousand tonnes) | — | — | 49 | `253`, `1800`, `2265` |
| 11 | `steel_per_capita_kg` | integer | `scale` | `curator_derived` | — | — | Steel production per capita (kg, derived from total and mid-year population) | **D2:** 1000 * steel_ths_t / pop_mid_ths | — | 49 | `32`, `212`, `260` |
| 12 | `cement_ths_t` | integer | `scale` | `printed_primary` | Цимент (Хиляди тонове) | — | Cement production (thousand tonnes) | — | — | 4 | `1586`, `3668`, `4358` |
| 13 | `wheat_yield_kg_ha` | integer | `scale` | `curator_derived` | III. СЕЛСКО СТОПАНСТВО  /  4. Пшеница  /  Средни добиви — кг от декар | — | Wheat average yield (kg/ha; scaled x10 from printed kg/decare) | **D3:** Printed average wheat yield in kg/decare (кг от декар) multiplied by 10 to standardize to kg/hectare | — | 90 | `3290`, `3970`, `2870` |
| 14 | `meat_ths_t` | integer | `scale` | `printed_primary` | III. СЕЛСКО СТОПАНСТВО  /  20. Производство на месо¹)  /  (Хиляди тонове) | — | Meat production (thousand tonnes) | — | 1) Всички видове в кланично тегло, без карантия и мазнини (SG 1980 p. 650; SG 1992 p. 435). | 60 | `553`, `651`, `723` |
| 15 | `meat_per_capita_kg` | numeric | `scale` | `curator_derived` | — | — | Meat production per capita (kg, derived from total and mid-year population) | **D2:** 1000 * meat_ths_t / pop_mid_ths | — | 60 | `63.4`, `73.5`, `80.7` |
| 16 | `milk_ths_t` | integer | `scale` | `printed_primary` | III. СЕЛСКО СТОПАНСТВО  /  21. Производство на мляко  /  (Хиляди тонове) | — | Milk production (thousand tonnes) | — | SG 1980 p. 651 Table 21: fn. 1) 'Краве мляко' (cow milk only) attaches to 16 countries (excl. Bulgaria); fn. 2) 'Включително млякото, избозано от младите животни' (incl. milk suckled by young animals) attaches ONLY to Italy, France, and FRG (NOT Bulgaria; domestic NSI prefaces explicitly exclude milk suckled by calves). | 73 | `1805`, `2217`, `2537` |
| 17 | `milk_per_capita_kg` | numeric | `scale` | `curator_derived` | — | — | Milk production per capita (kg, derived from total and mid-year population) | **D2:** 1000 * milk_ths_t / pop_mid_ths | — | 73 | `207.0`, `250.2`, `283.1` |
| 18 | `imports_mln_usd` | integer | `scale` | `printed_primary` | VI. ВЪНШНА ТЪРГОВИЯ  /  1. Внос и износ  /  (Милиони долари)  /  внос c.i.f. | — | Imports (million USD) | — | SG 1980 p. 661, SG 1991 p. 555, SG 1992 p. 445: fn. 1) 'Внос f.o.b.' attaches to 10 countries (Australia, Bulgaria, Venezuela, GDR, Canada, Peru, Poland, Romania, USSR, CSFR) plus USA in 1970 only (SG 1980 p. 661); GDR 1989 non-comparable with prior years (SG 1991 fn. 2); CSFR from 1985 non-comparable with 1980 (SG 1991 fn. 3 / SG 1992 fn. 2). | 64 | `1831`, `5398`, `9631` |
| 19 | `exports_mln_usd` | integer | `scale` | `printed_primary` | VI. ВЪНШНА ТЪРГОВИЯ  /  1. Внос и износ  /  (Милиони долари)  /  износ f.o.b. | — | Exports (million USD) | — | — | 64 | `2004`, `4682`, `10351` |
| 20 | `calories_per_capita_day` | integer | `scale` | `printed_agg_rate` | V. ТЪРГОВИЯ И ПОТРЕБЛЕНИЕ  /  4. Потребление на хранителни продукти на човек от населението  /  (Калории на ден)  /  Общо | — | Calories per capita per day | — | — | 152 | `3630`, `3634`, `3683` |
| 21 | `animal_calories_per_capita_day` | integer | `scale` | `printed_agg_rate` | V. ТЪРГОВИЯ И ПОТРЕБЛЕНИЕ  /  4. Потребление на хранителни продукти на човек от населението  /  (Калории на ден)  /  От животински продукти | — | Animal-origin calories per capita per day | — | — | 152 | `759`, `857`, `909` |
| 22 | `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier | — | — | 0 | `NSI010003535_p595_pdf652; NS...`, `NSI010004437_p372_pdf404; NS...`, `NSI010003535_p596_pdf653; NS...` |
| 23 | `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | — | 0 | `Secondary UN/FAO/CMEA compil...` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`population_mid_ths` (`D3`):** All rows (SG 1980 p.595, SG 1991-1992 p.372): printed mid-year population in millions (Милиони) * 1,000
- **`electricity_per_capita_kwh` (`D2`):** 1000 * electricity_mln_kwh / pop_mid_ths
- **`steel_per_capita_kg` (`D2`):** 1000 * steel_ths_t / pop_mid_ths
- **`wheat_yield_kg_ha` (`D3`):** Printed average wheat yield in kg/decare (кг от декар) multiplied by 10 to standardize to kg/hectare
- **`meat_per_capita_kg` (`D2`):** 1000 * meat_ths_t / pop_mid_ths
- **`milk_per_capita_kg` (`D2`):** 1000 * milk_ths_t / pop_mid_ths
