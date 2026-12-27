# Per-Table Diplomatic Codebook: `agriculture_01_collectivization_yields_1944_1991.csv`

- **Primary CSV:** [`datasets/01_national_time_series/tables/agriculture_01_collectivization_yields_1944_1991.csv`](../../01_national_time_series/tables/agriculture_01_collectivization_yields_1944_1991.csv) (`39` rows × `24` columns)
- **Layer:** `01_national_time_series`
- **Printed Title (BG):** VIII. СЕЛСКО СТОПАНСТВО — 26. Стопанисвана селскостопанска земя по категории стопанства; 36. Средни добиви от зърнените култури по категории стопанства [и др.]
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010001934;NSI010002657 pp. SG_1960:164,167-168,181,185-187,189;SG_1970:239; NSI010001934 pp. SG_1960:164,168,181,185-187; NSI010001934;NSI010002657 pp. SG_1960:164,168,181,185-187,189;SG_1970:239; NSI010001934 pp. SG_1960:164,168,181,185-187,189 (+ 17 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | Години | — | Year | — | — | 0 | `1948`, `1949`, `1950` |
| 2 | `tkzs_count` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | Number of TKZS (collective farms) | — | — | 31 | `2747`, `2744`, `2723` |
| 3 | `tkzs_households_ths` | integer | `scale` | `printed_primary` | [not on inspected crops] | — | TKZS member households, thousands | — | — | 31 | `553`, `569`, `591` |
| 4 | `tkzs_collectivization_degree_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Degree of collectivization in TKZS, percent | — | — | 31 | `60.5`, `61.1`, `61.3` |
| 5 | `tkzs_share_arable_land_pct` | numeric | `scale` | `curator_derived` | [not printed as % on SG_1960 p.168; computed from printed TKZS arable land / total arable land per source_note] | — | TKZS share of arable land, percent | **D2:** 100 * tkzs_arable_land_ths_ha / arable_land_ths_ha (for years not printed directly as % on SG 1960 p. 168) | — | 22 | `3.8`, `10.3`, `11.8` |
| 6 | `socialist_sector_arable_land_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Socialist sector share of arable land, percent | — | — | 11 | `52.5`, `53.8`, `55.0` |
| 7 | `personal_private_plots_arable_land_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Personal and private farms share of arable land, percent | — | — | 13 | `47.5`, `46.2`, `45.0` |
| 8 | `arable_land_ths_ha` | numeric | `scale` | `printed_agg_rate` | Обработваема земя — всичко (Хиляди декари) [p.168] | — | Arable land, total (printed in thousand decares; scaled /10 to thousand hectares) | — | — | 6 | `4689.8`, `4694.1`, `4859.9` |
| 9 | `wheat_prod_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops; SG_1960 p.185] | — | Wheat production, thousand tons | — | — | 0 | `1688.5`, `814.3`, `1757.1` |
| 10 | `wheat_yield_kg_ha` | integer | `scale` | `printed_agg_rate` | Всички категории стопанства — Пшеница¹) (Килограми от декар) [p.181] | — | Average wheat yield, all farm categories (printed in kg per decare; scaled x10 to kg per hectare) | — | — | 0 | `1155`, `642`, `1209` |
| 11 | `maize_prod_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops; SG_1960 p.185] | — | Maize production, thousand tons | — | — | 0 | `802.4`, `688.5`, `654.1` |
| 12 | `maize_grain_yield_kg_ha` | integer | `scale` | `printed_agg_rate` | Всички категории стопанства — Царевица за зърно (Килограми от декар) [p.181] | — | Average maize for grain yield, all farm categories (printed in kg per decare; scaled x10 to kg per hectare) | — | — | 0 | `1118`, `898`, `865` |
| 13 | `sunflower_prod_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops; SG_1960 pp.185-187] | — | Sunflower production, thousand tons | — | — | 0 | `166.5`, `131.9`, `161.9` |
| 14 | `tobacco_oriental_prod_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops; SG_1960 pp.185-187] | — | Oriental tobacco production, thousand tons | — | — | 0 | `27.8`, `45.4`, `40.3` |
| 15 | `tomatoes_prod_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops; SG_1960 pp.185-187] | — | Tomatoes production, thousand tons | — | — | 0 | `95.1`, `95.7`, `95.5` |
| 16 | `cattle_ths` | integer | `scale` | `printed_primary` | [not on inspected crops; SG_1960 p.189] | — | Cattle, thousands | — | — | 1 | `1783`, `1664`, `1625` |
| 17 | `pigs_ths` | integer | `scale` | `printed_primary` | [not on inspected crops; SG_1960 p.189] | — | Pigs, thousands | — | — | 1 | `1078`, `818`, `1058` |
| 18 | `sheep_ths` | integer | `scale` | `printed_primary` | [not on inspected crops; SG_1960 p.189] | — | Sheep, thousands | — | — | 1 | `9266`, `7820`, `7569` |
| 19 | `tractors_physical_n` | integer | `scale` | `printed_primary` | [not on inspected crops; Table 17 starts at bottom of p.164] | — | Tractors (physical units), number | — | — | 8 | `5231`, `6630`, `8292` |
| 20 | `tractors_15hp_units_n` | integer | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Tractors in 15-hp equivalent units, number | — | — | 7 | `7494`, `8657`, `11318` |
| 21 | `chem_fertilizers_active_ths_t` | numeric | `scale` | `printed_primary` | [not on inspected crops] | — | Chemical fertilizers in active substance, thousand tons | — | — | 12 | `4.564`, `19.943`, `35.427` |
| 22 | `source_nsi_id` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | NSI digital archive identifier | — | — | 0 | `NSI010001934;NSI010002657`, `NSI010001934`, `NSI010004298;NSI010002657;NS...` |
| 23 | `source_pages` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | Source page numbers | — | — | 0 | `SG_1960:164,167-168,181,185-...`, `SG_1960:164,168,181,185-187`, `SG_1960:164,168,181,185-187,...` |
| 24 | `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | — | Curator source note | — | — | 0 | `TKZS arable share 3.8% compu...`, `Severe 1949 drought (wheat y...`, `TKZS arable share 11.8% from...` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`tkzs_share_arable_land_pct` (`D2`):** 100 * tkzs_arable_land_ths_ha / arable_land_ths_ha (for years not printed directly as % on SG 1960 p. 168)
