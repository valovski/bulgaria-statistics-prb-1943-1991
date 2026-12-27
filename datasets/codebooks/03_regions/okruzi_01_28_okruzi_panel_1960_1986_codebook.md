# Per-Table Diplomatic Codebook: `okruzi_01_28_okruzi_panel_1960_1986.csv`

- **Primary CSV:** [`datasets/03_regions/tables/okruzi_01_28_okruzi_panel_1960_1986.csv`](../../03_regions/tables/okruzi_01_28_okruzi_panel_1960_1986.csv) (`196` rows × `25` columns)
- **Layer:** `03_regions`
- **Printed Title (BG):** 1. ТЕРИТОРИЯ, ОБЩИНИ И НАСЕЛЕНИ МЕСТА НА 31.XII.1970 ГОДИНА (p. 1); 5. НАСЕЛЕНИЕ В ГРАДОВЕТЕ И СЕЛАТА КЪМ КРАЯ НА ГОДИНАТА (pp. 6-7); 7. БРАЧНОСТ, РАЖДАЕМОСТ, СМЪРТНОСТ И ЕСТЕСТВЕН ПРИРАСТ НА НАСЕЛЕНИЕТО (p. 10) [Ok_115_1960-70_1971]
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010002762_p1_pdf015; NSI010002762_p6-7_pdf020-021; NSI010002762_p10-11_pdf024-025; NSI010001991_p385_pdf421; NSI010002762_p497_pdf511; NSI010002762_p338_pdf352; NSI010002762_p349_pdf363; NSI010002762_p371-373_pdf385-387; NSI010001991_p517_pdf561; NSI010001991_p523_pdf567; NSI010002762_p1_pdf015; NSI010002762_p6-7_pdf020-021; NSI010002257_p371_pdf427; NSI010002762_p10-11_pdf024-025; NSI010002257_p385_pdf441; NSI010002762_p497_pdf511; NSI010002762_p338_pdf352; NSI010002762_p349_pdf363; NSI010002762_p371-373_pdf385-387; NSI010002257_p482_pdf546; NSI010002257_p492_pdf556; NSI010002762_p516_pdf530; NSI010002762_p1_pdf015; NSI010002762_p5-7_pdf019-021; NSI010002762_p10-11_pdf024-025; NSI010002762_p126_pdf140; NSI010002762_p497_pdf511; NSI010002762_p338_pdf352; NSI010002762_p349_pdf363; NSI010002762_p371-373_pdf385-387; NSI010002743_p497_pdf527; NSI010002762_p434_pdf448; NSI010002762_p516_pdf530; NSI010003176_p433_pdf489; NSI010003176_p435_pdf491; NSI010003176_p447_pdf503; NSI010003176_p452_pdf508; NSI010003176_p495_pdf557; NSI010003176_p496_pdf558; NSI010003176_p510_pdf574; NSI010003176_p517_pdf581; NSI010003176_p535_pdf601 (+ 3 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | Години | — | Years | — | — | 0 | `1960`, `1965`, `1970` |
| 2 | `okrug_code` | string | `nominal` | `structural_key` | — | — | Okrug code (curator-assigned) | — | — | 0 | `SOF_C`, `BLG`, `BGS` |
| 3 | `okrug_bg` | string | `nominal` | `structural_key` | Окръзи | — | Okrugs (Bulgarian) | — | — | 0 | `Гр. София`, `Благоевград`, `Бургас` |
| 4 | `okrug_en` | string | `nominal` | `structural_key` | — | — | Okrugs (English) | — | — | 0 | `Sofia City`, `Blagoevgrad`, `Burgas` |
| 5 | `area_km2` | numeric | `scale` | `printed_primary` | Територия — км2 | — | Territory (km2) | — | — | 0 | `1038.1`, `6464.3`, `7326.4` |
| 6 | `pop_total` | integer | `scale` | `printed_agg_rate` | — | — | Total population (persons) | — | — | 0 | `766386`, `295152`, `366511` |
| 7 | `pop_urban` | integer | `scale` | `printed_agg_rate` | В градовете: общо | — | Population in towns: total (persons) | — | — | 0 | `692377`, `88049`, `146936` |
| 8 | `pop_rural` | integer | `scale` | `printed_agg_rate` | В селата: общо | — | Population in villages: total (persons) | — | — | 0 | `74009`, `207103`, `219575` |
| 9 | `pop_density_per_km2` | numeric | `scale` | `printed_agg_rate` | — | — | Population density (persons per km2) | — | — | 0 | `738.3`, `45.7`, `50.0` |
| 10 | `marriages_per_1000` | numeric | `scale` | `printed_agg_rate` | Брачност на 1000 души от населението | — | Marriage rate per 1,000 population | — | — | 0 | `8.2`, `9.2`, `8.9` |
| 11 | `birth_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | Раждаемост на 1000 души от населението | — | Birth rate per 1,000 population | — | — | 0 | `13.4`, `25.3`, `19.4` |
| 12 | `death_rate_per_1000` | numeric | `scale` | `printed_agg_rate` | Смъртност на 1000 души от населението | — | Death rate per 1,000 population | — | — | 0 | `6.3`, `6.7`, `7.9` |
| 13 | `natural_increase_per_1000` | numeric | `scale` | `printed_agg_rate` | Естествен прираст на 1000 души от населението | — | Natural increase per 1,000 population | — | — | 0 | `7.1`, `18.6`, `11.5` |
| 14 | `infant_mortality_per_1000` | numeric | `scale` | `printed_agg_rate` | Детска смъртност на 1000 живородени деца | — | Infant mortality per 1,000 live-born children | — | — | 0 | `31.2`, `39.9`, `51.9` |
| 15 | `workers_employees_total` | integer | `scale` | `printed_primary` | — | — | Workers and employees: total (persons) | — | — | 0 | `323960`, `45632`, `77022` |
| 16 | `workers_employees_industry` | integer | `scale` | `printed_primary` | — | — | Workers and employees: industry (persons) | — | — | 0 | `141718`, `13666`, `29522` |
| 17 | `avg_annual_wage_leva` | integer | `scale` | `printed_agg_rate` | — | — | Average annual wage of workers and employees (leva) | — | — | 0 | `999`, `883`, `967` |
| 18 | `retail_trade_mln_leva` | numeric | `scale` | `printed_primary` | — | — | Retail trade turnover (million leva) | — | — | 0 | `432.331`, `73.814`, `106.932` |
| 19 | `retail_trade_per_capita_leva` | integer | `scale` | `printed_agg_rate` | — | — | Retail trade turnover per capita (leva) | — | — | 0 | `569`, `251`, `293` |
| 20 | `students_general_n` | integer | `scale` | `printed_primary` | — | — | Students in general education schools (number) | — | — | 0 | `123975`, `53014`, `59616` |
| 21 | `cinemas_n` | integer | `scale` | `printed_primary` | — | — | Cinemas (number) | — | — | 0 | `46`, `68`, `81` |
| 22 | `hospital_beds_n` | integer | `scale` | `printed_primary` | — | — | Hospital beds (number) | — | — | 0 | `7025`, `1379`, `1698` |
| 23 | `pop_per_physician` | integer | `scale` | `printed_agg_rate` | — | — | Population per physician (persons) | — | — | 56 | `399`, `1134`, `909` |
| 24 | `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier | — | — | 0 | `NSI010002762_p1_pdf015; NSI0...`, `NSI010003176_p433_pdf489; NS...`, `NSI010003618_p458_pdf514; NS...` |
| 25 | `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | — | 0 | `Harmonized to 28-Okrug bound...`, `area_km2 per harmonized 1970...`, `End-year population and terr...` |
