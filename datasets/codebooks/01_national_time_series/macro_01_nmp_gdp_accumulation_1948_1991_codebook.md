# Per-Table Diplomatic Codebook: `macro_01_nmp_gdp_accumulation_1948_1991.csv`

- **Primary CSV:** [`datasets/01_national_time_series/tables/macro_01_nmp_gdp_accumulation_1948_1991.csv`](../../01_national_time_series/tables/macro_01_nmp_gdp_accumulation_1948_1991.csv) (`44` rows × `24` columns)
- **Layer:** `01_national_time_series`
- **Printed Title (BG):** — (provided crops off-page)
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010003535;NSI010004298;NSI010004361 pp. SG_1980 pp.12,138; SG_1990 p.120; SG_1991 p.12; NSI010002657 pp. SG_1970 p.88; NSI010003535;NSI010004361 pp. SG_1980 p.12; SG_1991 p.12; NSI010003535;NSI010004298;NSI010004361 pp. SG_1980 pp.12,14,138; SG_1990 p.120; SG_1991 pp.12,14 (+ 20 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | — | — | Year | — | — | 0 | `1948`, `1949`, `1950` |
| 2 | `flag_accounting_regime` | string | `nominal` | `structural_key` | — | — | Accounting regime flag (MPS NMP vs SNA GDP) | — | — | 0 | `MPS_NMP_only`, `MPS_and_SNA_GDP_bridge` |
| 3 | `flag_currency_regime` | string | `nominal` | `structural_key` | — | — | Currency regime flag (curator-assigned) | — | — | 0 | `pre_1952_old_lev`, `1952_1961_reform_lev`, `1962_1991_new_lev` |
| 4 | `gsp_curr_mln_leva` | numeric | `scale` | `printed_agg_rate` | — | — | Global social product at current prices (million leva) | — | — | 4 | `2431.0`, `3124.4`, `4945.2` |
| 5 | `nmp_curr_mln_leva` | numeric | `scale` | `printed_agg_rate` | — | — | Net material product (national income) at current prices (million leva) | — | — | 4 | `1576.9`, `1876.6`, `2580.6` |
| 6 | `nmp_pc_curr_leva` | integer | `scale` | `printed_agg_rate` | — | — | Net material product per capita at current prices (leva) | — | — | 36 | `2314`, `2840`, `2998` |
| 7 | `nmp_real_idx_1939` | numeric | `scale` | `printed_agg_rate` | — | — | Net material product real volume index (1939 = 100) | — | — | 14 | `101.3`, `100`, `139.7` |
| 8 | `nmp_real_idx_1980` | numeric | `scale` | `printed_agg_rate` | — | — | Net material product real volume index (1980 = 100) | — | — | 24 | `8.7`, `12.1`, `17.5` |
| 9 | `nmp_share_industry_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of industry in national income (%) | — | — | 4 | `23`, `33`, `29` |
| 10 | `nmp_share_construction_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of construction in national income (%) | — | — | 4 | `4`, `6`, `7` |
| 11 | `nmp_share_agriculture_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of agriculture in national income (%) | — | — | 4 | `58`, `45`, `39` |
| 12 | `nmp_share_forestry_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of forestry in national income (%) | — | — | 4 | `1`, `0`, `0.7` |
| 13 | `nmp_share_transport_comms_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of transport and communications in national income (%) | — | — | 4 | `2`, `3`, `4` |
| 14 | `nmp_share_trade_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of trade in national income (%) | — | — | 4 | `8`, `19`, `17` |
| 15 | `nmp_share_other_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of other branches of material production in national income (%) | — | — | 4 | `4`, `5`, `3` |
| 16 | `nmp_use_consumption_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of consumption fund in used national income (%) | — | — | 4 | `76.2`, `69.7`, `79.7` |
| 17 | `nmp_use_accumulation_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Share of accumulation fund in used national income (%) | — | — | 4 | `23.8`, `30.3`, `20.3` |
| 18 | `gdp_curr_mln_leva` | numeric | `scale` | `printed_agg_rate` | — | — | Gross domestic product at current prices (million leva) | — | — | 41 | `39579.2`, `45389.8`, `131058.0` |
| 19 | `gdp_pc_curr_leva` | integer | `scale` | `printed_agg_rate` | — | — | Gross domestic product per capita at current prices (leva) | — | — | 37 | `2910`, `3638`, `4072` |
| 20 | `gdp_real_growth_prev_yr_pct` | numeric | `scale` | `printed_agg_rate` | — | — | Gross domestic product real change over previous year (%) | — | — | 42 | `-9.1`, `-11.7` |
| 21 | `capital_investments_mln_leva` | numeric | `scale` | `printed_primary` | — | — | Capital investments (million leva) | — | — | 1 | `365.2`, `371.2`, `464.3` |
| 22 | `source_nsi_id` | string | `nominal` | `structural_key` | — | — | NSI source publication identifier | — | — | 0 | `NSI010003535;NSI010004298;NS...`, `NSI010002657`, `NSI010003535;NSI010004361` |
| 23 | `source_pages` | string | `nominal` | `structural_key` | — | — | Source page numbers | — | — | 0 | `SG_1980 pp.12,138; SG_1990 p...`, `SG_1970 p.88`, `SG_1980 p.12; SG_1991 p.12` |
| 24 | `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | — | 0 | `1948 GSP/NMP estimated by St...`, `Only capital investments pub...`, `Retroactively expressed in p...` |
