# Per-Table Diplomatic Codebook: `region_crosswalk_1946_1991.csv`

- **Primary CSV:** [`datasets/03_regions/tables/region_crosswalk_1946_1991.csv`](../../03_regions/tables/region_crosswalk_1946_1991.csv) (`28` rows × `16` columns)
- **Layer:** `03_regions`
- **Printed Title (BG):** 1. Общини и населени места на 31.12.1985 / 31.12.1986 / 31.12.1987 година (SG 1986 p. 450; SG 1987 p. 458; SG 1988 p. 448); 5. Общини, населени места и налично население към 1. XII. 1956 г. по окръзи и околии (SG 1959 p. 21)
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010004058_p458_pdf516; NSI010004118_p448_pdf502; NSI010004009_p450_pdf509; NSI010001872_p21_pdf035; NSI010001872_p22_pdf036
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `okrug_code` | string | `nominal` | `structural_key` | — | — | Okrug code (curator-assigned) | — | — | 0 | `SOF_C`, `BLG`, `BGS` |
| 2 | `okrug_bg` | string | `nominal` | `structural_key` | Окръзи | — | Okrugs (Bulgarian) | — | — | 0 | `Гр. София`, `Благоевград`, `Бургас` |
| 3 | `okrug_en` | string | `nominal` | `structural_key` | — | — | Okrugs (English) | — | — | 0 | `Sofia City`, `Blagoevgrad`, `Burgas` |
| 4 | `area_km2` | numeric | `scale` | `structural_key` | — | — | Okrug area (km2) | — | — | 0 | `1310.8`, `6484.2`, `7701.6` |
| 5 | `pop_1985_end` | integer | `scale` | `structural_key` | — | — | End-of-1985 population (persons) | — | — | 0 | `1199405`, `346266`, `449314` |
| 6 | `pop_1986_end` | integer | `scale` | `structural_key` | — | — | End-of-1986 population (persons) | — | — | 0 | `1203553`, `349546`, `450516` |
| 7 | `oblast_code_1987` | string | `nominal` | `structural_key` | — | — | 1987 oblast code (curator-assigned) | — | — | 0 | `OBL_SOF_C`, `OBL_SOF`, `OBL_BGS` |
| 8 | `oblast_bg_1987` | string | `nominal` | `structural_key` | Области | — | 1987 oblasts (Bulgarian) | — | — | 0 | `Гр. София`, `Софийска`, `Бургаска` |
| 9 | `oblast_en_1987` | string | `nominal` | `structural_key` | — | — | 1987 oblasts (English) | — | — | 0 | `Sofia City`, `Sofia Oblast`, `Burgas Oblast` |
| 10 | `oblast_area_km2_1987` | numeric | `scale` | `structural_key` | — | — | 1987 oblast area (km2) | — | — | 0 | `1310.8`, `18978.5`, `14656.7` |
| 11 | `oblast_pop_1987_end` | integer | `scale` | `structural_key` | — | — | 1987 oblast end-of-year population (persons) | — | — | 0 | `1209562`, `1017214`, `873905` |
| 12 | `mapping_type` | string | `nominal` | `structural_key` | — | — | Okrug-to-oblast nesting mapping type (curator-assigned) | — | — | 0 | `exact_1to1_nesting`, `split_minor` |
| 13 | `pre1959_okrug_bg` | string | `nominal` | `structural_key` | Окръзи (към 1. XII. 1956 г.) | — | Pre-1959 okrug name in Bulgarian | — | — | 0 | `София - града`, `Благоевград`, `Бургас` |
| 14 | `pre1959_okrug_en` | string | `nominal` | `structural_key` | — | — | Pre-1959 okrug name in English | — | — | 0 | `Sofia City`, `Blagoevgrad`, `Burgas` |
| 15 | `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier | — | — | 0 | `NSI010004058_p458_pdf516; NS...` |
| 16 | `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | — | 0 | `Exact 1-to-1 nesting into So...`, `Exact 1-to-1 nesting into Bu...`, `Exact 1-to-1 nesting into Va...` |
