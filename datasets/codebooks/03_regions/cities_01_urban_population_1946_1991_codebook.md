# Per-Table Codebook: `cities_01_urban_population_1946_1991.csv`

- **Primary CSV:** [`datasets/03_regions/tables/cities_01_urban_population_1946_1991.csv`](../../03_regions/tables/cities_01_urban_population_1946_1991.csv) (`52` rows × `12` columns)
- **Layer:** `03_regions`
- **Printed Title (BG):** 6. Население на градовете 1920–1956 г. (SG 1959, p. 24); 6. НАСЕЛЕНИЕ НА 31.12.1991 Г. ПО ГРАДОВЕ И ПОЛ (DN_21_2_1991_1993, PDF p. 195)
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010001872_p24_pdf038;NSI010004445_p189_pdf195;NSI010004361_p28_pdf052;NSI010004437_p22_pdf040; NSI010001872_p24_pdf038;NSI010004445_p195_pdf201;NSI010004361_p28_pdf052;NSI010004437_p22_pdf040; NSI010001872_p23_pdf037;NSI010004445_p190_pdf196;NSI010004361_p28_pdf052;NSI010004437_p22_pdf040; NSI010001872_p23_pdf037;NSI010004445_p189_pdf195;NSI010004361_p28_pdf052;NSI010004437_p22_pdf040 (+ 25 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Archival Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) and Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `city_bg` | string | `nominal` | `structural_key` | Градове | — | City name in Bulgarian | — | — | 0 | `София`, `Пловдив`, `Варна` |
| 2 | `city_en` | string | `nominal` | `structural_key` | — | — | City name in English | — | — | 0 | `Sofia`, `Plovdiv`, `Varna` |
| 3 | `oblast_1987_en` | string | `nominal` | `structural_key` | ОБЛАСТ ГРАД СОФИЯ; БУРГАСКА ОБЛАСТ | — | 1987 oblast name in English | — | See datasets/category_value_dictionary.csv and the per-table codebook for the 1:1 verbatim printed BG/FR to EN category dictionary. | 0 | `Sofia City`, `Plovdiv`, `Varna` |
| 4 | `pop_1946` | integer | `scale` | `printed_primary` | Налично население според преброяванията на фактическа територия: 1946 | — | De facto census population on actual territory: 1946 | — | — | 0 | `366801`, `126563`, `76954` |
| 5 | `pop_1956` | integer | `scale` | `printed_primary` | Население на 31.12.1991 г.: 1956 (общо) | — | Population: 1956 (total) | — | — | 0 | `644727`, `161836`, `120345` |
| 6 | `pop_1965` | integer | `scale` | `printed_primary` | Население на 31.12.1991 г.: 1965 (общо) | — | Population: 1965 (total) | — | — | 0 | `802388`, `222947`, `180633` |
| 7 | `pop_1975` | integer | `scale` | `printed_primary` | Население на 31.12.1991 г.: 1975 (общо) | — | Population: 1975 (total) | — | — | 0 | `968211`, `300185`, `253039` |
| 8 | `pop_1985` | integer | `scale` | `printed_primary` | Население на 31.12.1991 г.: 1985 (общо) | — | Population: 1985 (total) | — | — | 0 | `1121763`, `343064`, `302816` |
| 9 | `pop_1990` | integer | `scale` | `printed_primary` | Население на 31.12.1991 г.: 1990 (общо) | — | Population: 1990 (total) | — | — | 0 | `1141142`, `379083`, `314913` |
| 10 | `pop_1991` | integer | `scale` | `printed_primary` | Население на 31.12.1991 г.: 1991 (общо) | — | Population as of 31.12.1991 (total) | — | — | 0 | `1140795`, `379112`, `316231` |
| 11 | `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier | — | — | 0 | `NSI010001872_p24_pdf038;NSI0...`, `NSI010001872_p23_pdf037;NSI0...` |
| 12 | `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | — | 0 | `All cities with end-of-year ...` |


## Category Value Dictionary (Verbatim Archival BG / FR -> EN)

Every English-only category slug in this table maps 1:1 to its visually verified printed archival label in [`category_value_dictionary.csv`](../../category_value_dictionary.csv):

| Column | Dimension | CSV Value | Verbatim Printed BG | Verbatim Printed FR | Literal EN Translation | Source Page | Archival Note |
|---|---|---|---|---|---|---|---|
| `oblast_1987_en` | — | `Burgas` | БУРГАСКА ОБЛАСТ | — | Burgas Oblast | NSI010004445 p. 189 (PDF p. 195) | — |
| `oblast_1987_en` | — | `Haskovo` | ХАСКОВСКА ОБЛАСТ | — | Haskovo Oblast | NSI010004445 p. 198 (PDF p. 204) | — |
| `oblast_1987_en` | — | `Lovech` | ЛОВЕШКА ОБЛАСТ | — | Lovech Oblast | NSI010004445 p. 191 (PDF p. 197) | — |
| `oblast_1987_en` | — | `Mihaylovgrad` | МИХАЙЛОВГРАДСКА ОБЛАСТ | — | Mihaylovgrad Oblast | NSI010004445 p. 193 (PDF p. 199) | — |
| `oblast_1987_en` | — | `Plovdiv` | ПЛОВДИВСКА ОБЛАСТ | — | Plovdiv Oblast | NSI010004445 p. 194 (PDF p. 200) | — |
| `oblast_1987_en` | — | `Razgrad` | РАЗГРАДСКА ОБЛАСТ | — | Razgrad Oblast | NSI010004445 p. 195 (PDF p. 201) | — |
| `oblast_1987_en` | — | `Sofia City` | ОБЛАСТ ГРАД СОФИЯ | — | City of Sofia Oblast | NSI010004445 p. 189 (PDF p. 195) | — |
| `oblast_1987_en` | — | `Sofia Oblast` | СОФИЙСКА ОБЛАСТ | — | Sofia Oblast | NSI010004445 p. 196 (PDF p. 202) | — |
| `oblast_1987_en` | — | `Varna` | ВАРНЕНСКА ОБЛАСТ | — | Varna Oblast | NSI010004445 p. 190 (PDF p. 196) | — |