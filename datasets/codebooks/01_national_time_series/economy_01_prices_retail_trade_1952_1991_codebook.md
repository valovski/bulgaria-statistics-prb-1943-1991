# Per-Table Diplomatic Codebook: `economy_01_prices_retail_trade_1952_1991.csv`

- **Primary CSV:** [`datasets/01_national_time_series/tables/economy_01_prices_retail_trade_1952_1991.csv`](../../01_national_time_series/tables/economy_01_prices_retail_trade_1952_1991.csv) (`40` rows × `18` columns)
- **Layer:** `01_national_time_series`
- **Printed Title (BG):** XVI. ВЪТРЕШНА ТЪРГОВИЯ И ЦЕНИ — 18. Индекси на стокооборота от хранителните и нехранителните стоки в търговията на дребно [p.336]; [Ceni_3_1952-70_1971.pdf pp.1-2]: ... В ДЪРЖАВНАТА И КООПЕРАТИВНАТА ТЪРГОВИЯ
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010002084_p272_pdf302; NSI010003944_p336_pdf382; NSI010002758_p1_pdf011; NSI010002758_p2_pdf012; NSI010002758_p3_pdf013; NSI010001991_p270_pdf298; NSI010002758_p1_pdf011; NSI010002758_p2_pdf012; NSI010002758_p3_pdf013; NSI010002758_p16_pdf026; NSI010002084_p272_pdf302; NSI010002758_p1_pdf011; NSI010002758_p2_pdf012; NSI010002758_p3_pdf013; NSI010002758_p16_pdf026; NSI010002084_p272_pdf302; NSI010003944_p336_pdf382; NSI010002758_p1_pdf011; NSI010002758_p2_pdf012; NSI010002758_p3_pdf013; NSI010002758_p16_pdf026; NSI010004248_p341_pdf392 (+ 19 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | Години [p.336, Ceni_3 p.1] | — | Year | — | — | 0 | `1952`, `1953`, `1954` |
| 2 | `flag_currency_regime` | string | `nominal` | `structural_key` | [not in printed source — currency reform flag] | — | Currency regime flag (pre-1962 vs post-1962 lev) | — | — | 0 | `1952_1961_reform_lev`, `1962_1991_new_lev` |
| 3 | `retail_trade_total_mln_leva` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Retail trade turnover, total, million leva | — | — | 0 | `1155.1`, `1227.3`, `1348.7` |
| 4 | `retail_trade_food_mln_leva` | numeric | `scale` | `printed_primary` | [not on inspected crops] | — | Retail trade turnover, food goods, million leva | — | — | 0 | `530.3`, `573.0`, `591.3` |
| 5 | `retail_trade_nonfood_mln_leva` | numeric | `scale` | `printed_primary` | [not on inspected crops] | — | Retail trade turnover, non-food goods, million leva | — | — | 0 | `624.8`, `654.3`, `757.4` |
| 6 | `retail_trade_turnover_idx_1952` | numeric | `scale` | `printed_agg_rate` | Индекси на стокооборота от хранителните и нехранителните стоки в търговията на дребно — Общо — Години, приети за база: 1952 [p.336] | — | Index of retail trade commodity turnover, total (base 1952 = 100) | — | — | 15 | `100.0`, `114.0`, `141.4` |
| 7 | `retail_trade_turnover_idx_1980` | numeric | `scale` | `printed_agg_rate` | Индекси на стокооборота от хранителните и нехранителните стоки в търговията на дребно — Общо — Години, приети за база: 1980 [p.336] | — | Index of retail trade commodity turnover, total (base 1980 = 100) | — | — | 17 | `9.1`, `16.7`, `26.8` |
| 8 | `retail_trade_turnover_idx_1985` | numeric | `scale` | `printed_agg_rate` | [not on 1985 SG crop; later SG edition] | — | Index of retail trade commodity turnover, total (base 1985 = 100) | — | — | 28 | `83.4`, `87.2`, `91.2` |
| 9 | `rpi_state_coop_total_idx_1952` | numeric | `scale` | `printed_agg_rate` | ... В ДЪРЖАВНАТА И КООПЕРАТИВНАТА ТЪРГОВИЯ [Ceni_3 p.1; base 1952] | — | Retail price index in state and cooperative trade, total (base 1952 = 100) | — | — | 19 | `100.0`, `93.2`, `82.6` |
| 10 | `rpi_state_coop_food_idx_1952` | numeric | `scale` | `printed_agg_rate` | ... В ДЪРЖАВНАТА И КООПЕРАТИВНАТА ТЪРГОВИЯ [Ceni_3 p.1-2; food, base 1952] | — | Retail price index in state and cooperative trade, food goods (base 1952 = 100) | — | — | 19 | `100.0`, `96.1`, `84.1` |
| 11 | `rpi_state_coop_nonfood_idx_1952` | numeric | `scale` | `printed_agg_rate` | ... В ДЪРЖАВНАТА И КООПЕРАТИВНАТА ТЪРГОВИЯ — ... стоки [нехранителни] [Ceni_3 p.2; base 1952] | — | Retail price index in state and cooperative trade, non-food goods (base 1952 = 100) | — | — | 19 | `100.0`, `89.9`, `80.5` |
| 12 | `rpi_state_coop_total_idx_1960` | numeric | `scale` | `printed_agg_rate` | ... В ДЪРЖАВНАТА И КООПЕРАТИВНАТА ТЪРГОВИЯ [base 1960] | — | Retail price index in state and cooperative trade, total (base 1960 = 100) | — | — | 4 | `141.4`, `132.1`, `117.0` |
| 13 | `rpi_state_coop_total_idx_1980` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops; later SG edition] | — | Retail price index in state and cooperative trade, total (base 1980 = 100) | — | — | 22 | `75.1`, `74.1`, `78.7` |
| 14 | `rpi_prev_yr_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Retail price index, previous year = 100 (percent) | — | — | 1 | `93.2`, `88.6`, `94.2` |
| 15 | `rpi_coop_market_total_idx_1960` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Price index on cooperative markets, total (base 1960 = 100) | — | — | 3 | `106.4`, `99.7`, `95.7` |
| 16 | `rpi_coop_market_prev_yr_pct` | numeric | `scale` | `printed_agg_rate` | [not on inspected crops] | — | Price index on cooperative markets, previous year = 100 (percent) | — | — | 2 | `93.7`, `96.1`, `98.2` |
| 17 | `source_ref` | string | `nominal` | `structural_key` | [not in printed source — provenance metadata] | — | Source reference identifier and pages | — | — | 0 | `NSI010002084_p272_pdf302; NS...`, `NSI010001991_p270_pdf298; NS...`, `NSI010003535_p348_pdf388; NS...` |
| 18 | `source_note` | string | `nominal` | `structural_key` | [not in printed source — curator note] | — | Curator source note | — | — | 25 | `Turnover harmonized by NSI t...`, `Turnover converted 10:1 from...`, `Turnover in post-1962 new le...` |
