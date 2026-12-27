# Per-Table Diplomatic Codebook: `health_02_causes_of_death_1960_1991.csv`

- **Primary CSV:** [`datasets/01_national_time_series/tables/health_02_causes_of_death_1960_1991.csv`](../../01_national_time_series/tables/health_02_causes_of_death_1960_1991.csv) (`32` rows × `21` columns)
- **Layer:** `01_national_time_series`
- **Printed Title (BG):** IV. ДВИЖЕНИЕ НА НАСЕЛЕНИЕТО — 17. Умирания на населението през 1958—1960 година (Кратка международна [номенклатура]) [SG 1961 pp.54,56,58,60]
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010001991_p54_pdf070; NSI010001991_p56_pdf072; NSI010001991_p58_pdf074; NSI010001991_p60_pdf076; NSI010001991_p62_pdf078; NSI010001991_p64_pdf080; NSI010002084_p54_pdf070; NSI010002084_p56_pdf072; NSI010002084_p58_pdf074; NSI010002084_p60_pdf076; NSI010002084_p62_pdf078; NSI010002084_p64_pdf080; NSI010002149_p54_pdf070; NSI010002202_p50_pdf066 (+ 24 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | 1958, 1959, 1960 [p.54] | — | Year | — | — | 0 | `1960`, `1961`, `1962` |
| 2 | `icd_revision` | string | `nominal` | `structural_key` | [not in printed column header; table title mentions Кратка международна...] | — | ICD classification revision tag | — | — | 0 | `ICD-5_1938_short_Soviet1951`, `ICD-7_B_list`, `ICD-8_B_list` |
| 3 | `deaths_total` | integer | `scale` | `printed_agg_rate` | Общо — Всичко — общо¹) — всичко [p.54] | — | Total deaths, all causes | — | — | 0 | `63665`, `62562`, `69640` |
| 4 | `deaths_infectious_parasitic` | integer | `scale` | `printed_primary` | [not on inspected crops; aggregated across infectious/parasitic lines or later ICD-7/8 B-list tables] | — | Deaths from infectious and parasitic diseases | — | — | 0 | `2129`, `2100`, `2023` |
| 5 | `deaths_tb` | integer | `scale` | `printed_primary` | [not on inspected crops; SG 1961 p.54-55] | — | Deaths from tuberculosis | — | — | 17 | `1252`, `1345`, `1403` |
| 6 | `deaths_neoplasms_cancer` | integer | `scale` | `printed_primary` | [not on inspected crops; p.58 shows Незлокачествени новообразувания...] | — | Deaths from neoplasms | — | — | 0 | `9244`, `10113`, `10652` |
| 7 | `deaths_circulatory_cardiovascular` | integer | `scale` | `printed_primary` | [not on inspected crops; p.60 shows Болести [на органите на кръвообращението]] | — | Deaths from diseases of the circulatory system | — | — | 0 | `24687`, `25796`, `29190` |
| 8 | `deaths_respiratory` | integer | `scale` | `printed_primary` | [not on inspected crops; p.60 bottom starts Други болести на органите [на дишането]] | — | Deaths from diseases of the respiratory system | — | — | 0 | `9203`, `5535`, `9691` |
| 9 | `deaths_digestive` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Deaths from diseases of the digestive system | — | — | 0 | `2005`, `1457`, `1539` |
| 10 | `deaths_external_accidents_poisonings` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Deaths from external causes, accidents, and poisonings | — | — | 0 | `3603`, `3601`, `3897` |
| 11 | `deaths_suicides` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Deaths from suicide | — | — | 17 | `595`, `688`, `638` |
| 12 | `deaths_other` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Deaths from all other causes | — | — | 0 | `12794`, `13960`, `12648` |
| 13 | `rate_total_per100k` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; later SG editions] | — | Total mortality rate, per 100,000 population | — | — | 13 | `945.0`, `982.1`, `1031.7` |
| 14 | `rate_infectious_parasitic_per100k` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; later SG editions] | — | Mortality rate from infectious and parasitic diseases, per 100,000 population | — | — | 13 | `14.1`, `13.0`, `12.2` |
| 15 | `rate_neoplasms_cancer_per100k` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; later SG editions] | — | Mortality rate from neoplasms, per 100,000 population | — | — | 13 | `142.3`, `142.9`, `141.3` |
| 16 | `rate_circulatory_cardiovascular_per100k` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; later SG editions] | — | Mortality rate from circulatory diseases, per 100,000 population | — | — | 13 | `489.7`, `517.5`, `530.2` |
| 17 | `rate_respiratory_per100k` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; later SG editions] | — | Mortality rate from respiratory diseases, per 100,000 population | — | — | 13 | `108.3`, `107.5`, `139.5` |
| 18 | `rate_digestive_per100k` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; later SG editions] | — | Mortality rate from digestive diseases, per 100,000 population | — | — | 13 | `22.7`, `24.6`, `25.3` |
| 19 | `rate_external_accidents_poisonings_per100k` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; later SG editions] | — | Mortality rate from external causes, accidents, and poisonings, per 100,000 population | — | — | 13 | `54.2`, `54.3`, `57.2` |
| 20 | `source_ref` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | Source reference identifier and pages | — | — | 0 | `NSI010001991_p54_pdf070; NSI...`, `NSI010002084_p54_pdf070; NSI...`, `NSI010002149_p54_pdf070` |
| 21 | `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | — | Curator source note | — | — | 0 | `1938 Short International Nom...`, `First year of ICD-7 (1955 re...`, `ICD-7 B-list (B1-B50): infec...` |
