# Per-Table Codebook: `health_01_hospitals_doctors_morbidity_1944_1991.csv`

- **Primary CSV:** [`datasets/01_national_time_series/tables/health_01_hospitals_doctors_morbidity_1944_1991.csv`](../../01_national_time_series/tables/health_01_hospitals_doctors_morbidity_1944_1991.csv) (`47` rows × `25` columns)
- **Layer:** `01_national_time_series`
- **Printed Title (BG):** XVII. ЗДРАВЕОПАЗВАНЕ — 1. Здравна мрежа; 4. Детски ясли в градовете и селата; 8. Обслуженост на населението с лекари и зъболекари; 9. Регистрирани заболявания от заразни болести [SG 1965 pp.354-357]
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010002202_p354_pdf410; NSI010002202_p355_pdf411; NSI010002202_p356_pdf412; NSI010002202_p357_pdf413; NSI010002084_p364_pdf402; NSI010002084_p363_pdf401; NSI010002084_p364_pdf402; NSI010003087_p376_pdf420; NSI010003087_p377_pdf421; NSI010003087_p378_pdf422; NSI010004298_p24_pdf042 (+ 27 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Archival Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) and Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | 1939, 1944, 1948, ... [pp.354-357] | — | Year | — | — | 0 | `1944`, `1946`, `1947` |
| 2 | `hospital_establishments_n` | integer | `scale` | `curator_derived` | Болнични заведения — Общо — брой [Table 1, p.354] | — | Hospital establishments, total, number | **D1:** Rule 1 hybrid sum: 1953-1954 = Болници + Родилни домове + Стационари при НИИ (SG 1956 p.122); 1944, 1948, 1952, 1955-1991 directly printed 1:1 | — | 14 | `175`, `475`, `908` |
| 3 | `hospital_beds_n` | integer | `scale` | `printed_agg_rate` | Болнични заведения — Общо — легла [Table 1, p.354] | — | Hospital establishments, total, beds | — | — | 2 | `11232`, `18717`, `20926` |
| 4 | `sanatoria_beds_n` | integer | `scale` | `printed_agg_rate` | Санаторно-курортни заведения — Общо — легла [Table 1, p.355] | — | Sanatorium-resort establishments, total, beds | — | — | 2 | `2134`, `2356`, `4005` |
| 5 | `total_beds_n` | integer | `scale` | `curator_derived` | [not printed as combined total on pp.354-355; sum of hospital_beds_n + sanatoria_beds_n] | — | Total hospital and sanatorium beds | **D1:** hospital_beds_n + sanatoria_beds_n | — | 2 | `13366`, `21073`, `24931` |
| 6 | `beds_per_10k_pop` | integer | `scale` | `printed_agg_rate` | 10. Медицинско обслужване на населението  /  Болнични и санаториални легла на 10000 човека от населението | — | Hospital and sanatorium beds per 10,000 population | — | — | 19 | `19`, `29`, `35` |
| 7 | `hospital_beds_per_10k_pop` | integer | `scale` | `printed_agg_rate` | 10. Медицинско обслужване на населението  /  Болнични и санаториални легла на 10000 човека от населението  /  Болнични | — | Hospital beds per 10,000 population | — | — | 4 | `16`, `26`, `29` |
| 8 | `sanatoria_beds_per_10k_pop` | integer | `scale` | `printed_agg_rate` | 10. Медицинско обслужване на населението  /  Болнични и санаториални легла на 10000 човека от населението  /  Санаториални | — | Sanatorium beds per 10,000 population | — | — | 4 | `3`, `6`, `8` |
| 9 | `physicians_n` | integer | `scale` | `printed_primary` | 8. Обслуженост на населението с лекари и зъболекари — Абсолютен брой — Лекари [p.357] | — | Physicians, absolute number | — | — | 3 | `3516`, `4670`, `4906` |
| 10 | `dentists_stomatologists_n` | integer | `scale` | `printed_primary` | 8. Обслуженост на населението с лекари и зъболекари — Абсолютен брой — Зъболекари и стоматолози [p.357] | — | Dentists and stomatologists, absolute number | — | — | 3 | `824`, `1150`, `1294` |
| 11 | `pharmacists_n` | integer | `scale` | `printed_primary` | 9. Медицински персонал  /  Фармацевти | — | Pharmacists, number | — | — | 19 | `1113`, `1395`, `1725` |
| 12 | `nurses_n` | integer | `scale` | `printed_primary` | 9. Медицински персонал  /  Персонал със средно специално медицинско образование  /  в това число:  /  Медицински сестри | — | Nurses, number | — | — | 3 | `372`, `940`, `1558` |
| 13 | `midwives_n` | integer | `scale` | `printed_primary` | 9. Медицински персонал  /  Персонал със средно специално медицинско образование  /  в това число:  /  Акушерки | — | Midwives, number | — | — | 4 | `1070`, `1530`, `1797` |
| 14 | `feldshers_n` | integer | `scale` | `printed_primary` | 9. Медицински персонал  /  Персонал със средно специално медицинско образование  /  в това число:  /  Фелдшери | — | Feldshers (medical assistants), number | — | — | 3 | `826`, `850`, `475` |
| 15 | `pop_per_physician` | integer | `scale` | `printed_agg_rate` | 8. Обслуженост на населението с лекари и зъболекари — Обслуженост на населението — Население на един лекар [p.357] | — | Population per physician | — | — | 5 | `1966`, `1520`, `1460` |
| 16 | `creches_beds_places_n` | integer | `scale` | `printed_agg_rate` | 4. Детски ясли в градовете и селата — Общо — легла [p.356] | — | Creches (nurseries), total, beds (printed 'легла' on p.356) | — | — | 9 | `3425`, `3708`, `5256` |
| 17 | `creches_beds_places_permanent_n` | integer | `scale` | `printed_primary` | 4. Детски ясли в градовете и селата — Постоянни — легла [p.356] | — | Creches (nurseries), permanent, beds (printed 'легла' on p.356) | — | SG 1965 p.356 fn.1: 'Включително постоянните детски ясли на издръжка на ТКЗС.' (Including permanent creches supported by TKZS.) | 8 | `0`, `1625`, `1774` |
| 18 | `diphtheria_cases` | integer | `scale` | `printed_primary` | 9. Регистрирани заболявания от заразни болести — Абсолютен брой — Дифтерия [p.357] | — | Registered infectious disease cases: diphtheria, absolute number | — | — | 10 | `3929`, `3897`, `3111` |
| 19 | `scarlet_fever_cases` | integer | `scale` | `printed_primary` | 9. Регистрирани заболявания от заразни болести — Абсолютен брой — Скарлатина [p.357] | — | Registered infectious disease cases: scarlet fever, absolute number | — | — | 10 | `1778`, `16906`, `23346` |
| 20 | `measles_cases` | integer | `scale` | `printed_primary` | 9. Регистрирани заболявания от заразни болести — Абсолютен брой — Брусница (морбили) [p.357] | — | Registered infectious disease cases: measles, absolute number | — | — | 10 | `1604`, `4880`, `12225` |
| 21 | `whooping_cough_cases` | integer | `scale` | `printed_primary` | 9. Регистрирани заболявания от заразни болести — Абсолютен брой — Лоша кашлица (коклюш) [p.357] | — | Registered infectious disease cases: whooping cough (pertussis), absolute number | — | — | 10 | `1053`, `2369`, `6643` |
| 22 | `dysentery_cases` | integer | `scale` | `printed_primary` | 10. Регистрирани заболявания от заразни болести  /  Брой  /  Дизентерия | — | Registered infectious disease cases: dysentery, absolute number | — | — | 10 | `135`, `454`, `3043` |
| 23 | `viral_hepatitis_cases` | integer | `scale` | `printed_primary` | 10. Регистрирани заболявания от заразни болести  /  Брой  /  Инфекциозен хепатит | — | Registered infectious disease cases: viral hepatitis, absolute number | — | — | 10 | `0`, `2138`, `12221` |
| 24 | `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier and pages | — | — | 0 | `NSI010002202_p354_pdf410; NS...`, `NSI010002084_p364_pdf402`, `NSI010002084_p363_pdf401; NS...` |
| 25 | `source_note` | string | `nominal` | `structural_key` | — | — | Curator source note | — | — | 11 | `Includes private hospitals (...`, `Registered infectious diseas...`, `Medical personnel includes p...` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`hospital_establishments_n` (`D1`):** Rule 1 hybrid sum: 1953-1954 = Болници + Родилни домове + Стационари при НИИ (SG 1956 p.122); 1944, 1948, 1952, 1955-1991 directly printed 1:1
- **`total_beds_n` (`D1`):** hospital_beds_n + sanatoria_beds_n
