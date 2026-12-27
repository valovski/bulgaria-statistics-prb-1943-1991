# Per-Table Diplomatic Codebook: `justice_01_crime_convictions_juveniles_1944_1991.csv`

- **Primary CSV:** [`datasets/01_national_time_series/tables/justice_01_crime_convictions_juveniles_1944_1991.csv`](../../01_national_time_series/tables/justice_01_crime_convictions_juveniles_1944_1991.csv) (`48` rows × `33` columns)
- **Layer:** `01_national_time_series`
- **Printed Title (BG):** 1. ПРЕСТЪПЛЕНИЯ И ОБВИНЯЕМИ ЛИЦА ПО ИЗХОД НА ДЕЛАТА; 2. ПРЕСТЪПЛЕНИЯ ЗАВЪРШИЛИ С ОСЪЖДАНЕ И ОСЪДЕНИ ЛИЦА ПО НЯКОИ ВИДОВЕ ПРЕСТЪПЛЕНИЯ; 3. ПРЕСТЪПЛЕНИЯ ПО ГЛАВИ И ЧЛЕНОВЕ ОТ НАКАЗАТЕЛНИЯ КОДЕКС ПО ИЗХОД НА ДЕЛАТА [KS_19_1_1967_1969 pp.14-16,20]
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010002575_pp14-16_pdf014-016; NSI010002575_pp14-16_pdf014-016; NSI010002575_pp20-31_pdf020-031; NSI010002575_p75_pdf075; NSI010002575_p100_pdf100; NSI010002575_pp200-201_pdf200-201; NSI010004443_pp25-28_pdf029-032; NSI010002746_p51_pdf051; NSI010002746_p40_pdf040; NSI010002746_pp18-24_pdf018-024; NSI010002746_p95_pdf095; NSI010004443_pp25-28_pdf029-032; NSI010002838_p30_pdf030; NSI010002838_p26_pdf026; NSI010002838_pp18-20_pdf018-020; NSI010002838_p46_pdf047 (+ 18 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | Година на влизане присъдата в сила [pp.14-16,20] | — | Year in which sentence entered into force | — | — | 0 | `1944`, `1945`, `1946` |
| 2 | `penal_code_regime` | string | `nominal` | `structural_key` | [not in printed column header; derived from Наказателен кодекс regime] | — | Penal Code regime | — | — | 0 | `1896_criminal_law`, `1951_penal_code`, `1968_penal_code` |
| 3 | `crimes_convicted_total` | integer | `scale` | `printed_agg_rate` | Престъпления завършили с осъждане — общо [Table 2, p.16; equals с осъждане + с условно осъждане on p.14] | — | Crimes ending in conviction (including suspended sentences), total | — | — | 0 | `19211`, `36712`, `26761` |
| 4 | `persons_convicted_total` | integer | `scale` | `printed_agg_rate` | Обвиняеми лица — осъдени лица — общо [Table 1, p.14] | — | Convicted persons, total | — | — | 0 | `19335`, `43685`, `26623` |
| 5 | `persons_convicted_male` | integer | `scale` | `printed_primary` | [not on inspected crops; later tables in KS_19] | — | Convicted persons, male | — | — | 16 | `29198`, `29794`, `27496` |
| 6 | `persons_convicted_female` | integer | `scale` | `printed_primary` | [not on inspected crops; later tables in KS_19] | — | Convicted persons, female | — | — | 16 | `5334`, `5962`, `4498` |
| 7 | `persons_convicted_juveniles_14_17` | integer | `scale` | `printed_primary` | [not on inspected crops; later tables in KS_19] | — | Convicted persons, juveniles (ages 14–17) | — | — | 15 | `2165`, `2227`, `1708` |
| 8 | `persons_convicted_prior_convictions` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Convicted persons with prior convictions | — | — | 21 | `5150`, `7101`, `6835` |
| 9 | `persons_convicted_recidivists` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Convicted persons, recidivists | — | — | 21 | `1026`, `1888`, `1850` |
| 10 | `convicted_per_100k_total_pop` | integer | `scale` | `printed_agg_rate` | Осъдени лица на 100000 жители [Table 1, p.14] | — | Convicted persons per 100,000 inhabitants | — | — | 0 | `281`, `629`, `380` |
| 11 | `convicted_per_100k_liable_pop` | integer | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Convicted persons per 100,000 criminally liable population | — | — | 24 | `418`, `455`, `437` |
| 12 | `crimes_against_republic` | integer | `scale` | `printed_primary` | [not on inspected crops; Table 3 chapter breakdown] | — | Crimes against the People's Republic, convicted | — | — | 22 | `281`, `224`, `266` |
| 13 | `crimes_against_person` | integer | `scale` | `printed_primary` | [not on inspected crops; Table 3 chapter breakdown] | — | Crimes against the person, convicted | — | — | 20 | `10990`, `11923`, `10257` |
| 14 | `crimes_against_socialist_property` | integer | `scale` | `printed_primary` | [not on inspected crops; Table 3 chapter breakdown] | — | Crimes against socialist property, convicted | — | — | 20 | `6173`, `5592`, `5537` |
| 15 | `crimes_against_personal_property` | integer | `scale` | `printed_primary` | [not on inspected crops; Table 3 chapter breakdown] | — | Crimes against personal property, convicted | — | — | 19 | `5227`, `5189`, `4766` |
| 16 | `economic_crimes_convicted` | integer | `scale` | `printed_primary` | [not on inspected crops; Table 3 chapter breakdown] | — | Crimes against the national economy, convicted | — | — | 20 | `1739`, `1184`, `1214` |
| 17 | `intentional_homicide_convicted` | integer | `scale` | `printed_primary` | Престъпления завършили с осъждане — умишлени убийства [Table 2, p.16] | — | Crimes ending in conviction: intentional homicides (murders) | — | — | 0 | `495`, `815`, `731` |
| 18 | `rape_convicted` | integer | `scale` | `printed_primary` | [not on inspected crops; p.16 prints 'разврат' with different values] | — | Crimes ending in conviction: rape | — | — | 24 | `408`, `397`, `436` |
| 19 | `theft_socialist_property_convicted` | integer | `scale` | `printed_primary` | [not on inspected crops; Table 3] | — | Theft of socialist property, convicted | — | — | 24 | `2475`, `2769`, `2719` |
| 20 | `theft_personal_property_convicted` | integer | `scale` | `printed_primary` | [not on inspected crops; Table 3] | — | Theft of personal property, convicted | — | — | 24 | `3261`, `3164`, `3131` |
| 21 | `theft_convicted` | integer | `scale` | `printed_primary` | Престъпления завършили с осъждане — кражби [Table 2, p.16] | — | Crimes ending in conviction: thefts | — | — | 0 | `6025`, `11397`, `9385` |
| 22 | `robbery_convicted` | integer | `scale` | `printed_primary` | Престъпления завършили с осъждане — грабежи [Table 2, p.16] | — | Crimes ending in conviction: robberies | — | — | 0 | `23`, `52`, `65` |
| 23 | `misappropriation_prisvoyavania_convicted` | integer | `scale` | `printed_primary` | Престъпления завършили с осъждане — присвоявания [Table 2, p.16] | — | Crimes ending in conviction: misappropriations (prisvoyavania) | — | — | 0 | `380`, `572`, `374` |
| 24 | `hooliganism_convicted` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Hooliganism, convicted | — | — | 24 | `924`, `858`, `1121` |
| 25 | `transport_crimes_convicted` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Transport crimes, convicted | — | — | 24 | `2868`, `2069`, `2337` |
| 26 | `prison_sentences` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Sentences of imprisonment | — | — | 16 | `19523`, `19895`, `19796` |
| 27 | `death_sentences` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Death sentences | — | — | 16 | `15`, `7`, `8` |
| 28 | `corrective_labor_sentences` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Sentences of corrective labor | — | — | 16 | `8693`, `8659`, `6470` |
| 29 | `fine_sentences` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Sentences of fine | — | — | 16 | `5192`, `6197`, `4937` |
| 30 | `mandatory_settlement_sentences` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Sentences of mandatory settlement | — | — | 25 | `46`, `113`, `176` |
| 31 | `juvenile_reform_school_tvu` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Placements in labor-educational schools (TVU) for juveniles | — | — | 16 | `615`, `511`, `418` |
| 32 | `source_ref` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | Source reference identifier and pages | — | — | 0 | `NSI010002575_pp14-16_pdf014-...`, `NSI010004443_pp25-28_pdf029-...` |
| 33 | `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | — | Curator source note | — | — | 31 | `1951 Penal Code enacted (Feb...`, `1951 Penal Code chapters: so...`, `NSI010002575 p.200 prints ty...` |
