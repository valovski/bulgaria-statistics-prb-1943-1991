# Per-Table Diplomatic Codebook: `culture_01_press_books_cinemas_chitalishta_tv_1944_1991.csv`

- **Primary CSV:** [`datasets/01_national_time_series/tables/culture_01_press_books_cinemas_chitalishta_tv_1944_1991.csv`](../../01_national_time_series/tables/culture_01_press_books_cinemas_chitalishta_tv_1944_1991.csv) (`45` rows × `24` columns)
- **Layer:** `01_national_time_series`
- **Printed Title (BG):** XVI. КУЛТУРА — 1. Театри; 7. Кина в градовете и селата; 10. Читалища в градовете и селата; 11. Библиотеки в градовете и селата; 14. Издадени книги, списания и вестници
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010002202_p346_pdf398; NSI010002202_p349_pdf401; NSI010002202_p350_pdf402; NSI010002202_p351_pdf403; NSI010003087_p364_pdf406; NSI010003087_p368_pdf410; NSI010003087_p369_pdf411; NSI010003087_p371_pdf413; NSI010001774_p119_pdf131; NSI010003087_p267_pdf301; NSI010001774_p118_pdf130; NSI010001774_p119_pdf131; NSI010001774_p120_pdf132; NSI010002084_p358_pdf394; NSI010002486_p368_pdf418; NSI010002486_p371_pdf421; NSI010002486_p372_pdf422; NSI010002486_p373_pdf423; NSI010001774_p119_pdf131; NSI010002084_p358_pdf394 (+ 20 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | [column headers by year: 1939, 1944, 1948, ...] | — | Year | — | — | 0 | `1944`, `1948`, `1949` |
| 2 | `theaters_n` | integer | `scale` | `printed_primary` | Театри [p.346] | — | Theaters, number | — | — | 0 | `17`, `21`, `23` |
| 3 | `theater_attendance_ths` | integer | `scale` | `printed_primary` | Посещения — хиляди [Table 1, p.346] | — | Theater attendances, thousands | — | — | 0 | `1167`, `1851`, `1758` |
| 4 | `cinemas_n` | integer | `scale` | `printed_primary` | Кина [Table 7, p.349] | — | Cinemas, number | — | — | 0 | `165`, `448`, `650` |
| 5 | `cinema_attendance_ths` | integer | `scale` | `printed_primary` | Посещения — хиляди [Table 7, p.349] | — | Cinema attendances, thousands | — | — | 0 | `14925`, `32047`, `33958` |
| 6 | `chitalishta_n` | integer | `scale` | `printed_primary` | Читалища [Table 10, p.350] | — | Chitalishta (community cultural centers), number | — | SG 1965 p.350 fn.1: 'Не са включени читалищата, които не са развивали дейност.' (Chitalishta that did not carry out activity are excluded.) | 0 | `2425`, `3978`, `3984` |
| 7 | `chitalishta_members_ths` | integer | `scale` | `printed_primary` | Членове — хиляди [Table 10, p.350] | — | Chitalishta members, thousands | — | — | 0 | `202`, `460`, `500` |
| 8 | `libraries_n` | integer | `scale` | `printed_primary` | Библиотеки [Table 11, p.350] | — | Libraries, number | — | SG 1965 p.350 fn.1 (1964): 'Включително библиотеките с книжен фонд над 300 тома.' (Including libraries with book stock over 300 volumes.) | 4 | `4024`, `4434`, `4841` |
| 9 | `library_volumes_ths` | integer | `scale` | `printed_primary` | Книжен фонд — хил. тома [Table 11, p.350] | — | Library book stock, thousand volumes | — | — | 4 | `6566`, `8138`, `9024` |
| 10 | `library_holdings_total_ths` | integer | `scale` | `printed_primary` | 7. Библиотеки  /  Библиотечен фонд — хиляди | — | Total library holdings, thousand units | — | — | 30 | `82675`, `86408`, `89606` |
| 11 | `books_titles_n` | integer | `scale` | `printed_primary` | Книги — Брой¹) [Table 14, p.351] | — | Published books, number of titles/editions | — | — | 0 | `737`, `2322`, `1925` |
| 12 | `books_copies_ths` | integer | `scale` | `printed_primary` | Книги — Годишен тираж — хил. броя [Table 14, p.351] | — | Published books, annual print run, thousand copies | — | — | 0 | `4140`, `19893`, `15672` |
| 13 | `newspapers_titles_n` | integer | `scale` | `printed_primary` | 9. Издателска дейност  /  Вестници  /  Заглавия | — | Published newspapers, number of titles | — | — | 0 | `302`, `92`, `86` |
| 14 | `newspapers_annual_circ_ths` | integer | `scale` | `printed_primary` | 9. Издателска дейност  /  Вестници  /  Годишен тираж — хил. бр. | — | Published newspapers, annual circulation, thousand copies | — | — | 1 | `122003`, `345905`, `310931` |
| 15 | `magazines_titles_n` | integer | `scale` | `printed_primary` | 9. Издателска дейност  /  Списания2)  /  Заглавия | — | Published magazines, number of titles | — | — | 0 | `121`, `246`, `211` |
| 16 | `magazines_annual_circ_ths` | integer | `scale` | `printed_primary` | 9. Издателска дейност  /  Списания2)  /  Годишен тираж — хил. бр. | — | Published magazines, annual circulation, thousand copies | — | — | 0 | `4102`, `10421`, `11337` |
| 17 | `radio_subscribers_ths` | numeric | `scale` | `curator_derived` | 4. Радиофикация и телевизия  /  Радиоабонати | — | Radio subscribers (thousands; scaled /1,000 from printed exact count) | **D3:** Printed exact radio subscriber counts divided by 1,000 (e.g., 1,856,867 -> 1856.867 in 1991) | — | 1 | `210.366`, `228.489`, `227.455` |
| 18 | `radio_broadcast_hours` | integer | `scale` | `printed_primary` | 14. Радиопрограми по предназначение и функция  /  (Часове)  /  Общо | — | Radio broadcasting hours | — | — | 28 | `37051`, `39040`, `39872` |
| 19 | `tv_subscribers_ths` | numeric | `scale` | `curator_derived` | 4. Радиофикация и телевизия  /  Телевизионни абонати | — | Television subscribers (thousands; scaled /1,000 from printed exact count) | **D3:** Printed exact television subscriber counts divided by 1,000 (e.g., 1,590,496 -> 1590.496 in 1991) | — | 3 | `0.000`, `2.573`, `31.061` |
| 20 | `tv_broadcast_hours` | integer | `scale` | `printed_primary` | 12. Телевизионни програми  /  (Часове)  /  Обща програма | — | Television broadcasting hours | — | — | 28 | `3887`, `4397`, `4924` |
| 21 | `museums_n` | integer | `scale` | `printed_primary` | 5. Музеи  /  Музеи | — | Museums, number | — | — | 0 | `73`, `68`, `70` |
| 22 | `museum_exhibits_ths` | integer | `scale` | `printed_primary` | 5. Музеи  /  Експонати — хиляди | — | Museum exhibits, thousands | — | — | 14 | `1800`, `2006`, `2109` |
| 23 | `source_ref` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | Source reference identifier and pages | — | — | 0 | `NSI010002202_p346_pdf398; NS...`, `NSI010003087_p364_pdf406; NS...`, `NSI010001774_p118_pdf130; NS...` |
| 24 | `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | — | Curator source note | — | — | 30 | `1945-1947 not published in S...`, `Through 1954 museums_n inclu...`, `Libraries series begins 1951...` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`radio_subscribers_ths` (`D3`):** Printed exact radio subscriber counts divided by 1,000 (e.g., 1,856,867 -> 1856.867 in 1991)
- **`tv_subscribers_ths` (`D3`):** Printed exact television subscriber counts divided by 1,000 (e.g., 1,590,496 -> 1590.496 in 1991)
