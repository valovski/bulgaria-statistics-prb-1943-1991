# Per-Table Diplomatic Codebook: `trade_01_foreign_trade_cmea_west_1944_1991.csv`

- **Primary CSV:** [`datasets/01_national_time_series/tables/trade_01_foreign_trade_cmea_west_1944_1991.csv`](../../01_national_time_series/tables/trade_01_foreign_trade_cmea_west_1944_1991.csv) (`39` rows × `21` columns)
- **Layer:** `01_national_time_series`
- **Printed Title (BG):** X. Външна търговия. 1. Външната търговия на България по години; 2. Внос и износ по държави (SG 1949, pp. 171-173)
- **Printed Title (FR):** Commerce extérieur. 1. Commerce extérieur de la Bulgarie par années; 2. Importations et exportations par pays (SG 1949, pp. 171-173)
- **Source Volume / Pages:** NSI010001567 pp. SG_1947_48:171-173; NSI010004298 pp. SG_1990:22; NSI010002042;NSI010002204 pp. VT_1962:9,15-17;VT_1965:9,20-22; NSI010002657 pp. SG_1970:316,324-326 (+ 11 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | Години | Années | Years | — | — | 0 | `1944`, `1945`, `1946` |
| 2 | `flag_currency_regime` | string | `nominal` | `structural_key` | — | — | Currency regime flag (curator-assigned) | — | — | 0 | `pre_1952_lev`, `post_1962_valuta_lev`, `post_1991_floating_lev` |
| 3 | `trade_turnover_mln_valuta_leva` | numeric | `scale` | `curator_derived` | Общо — стойност (1000 лв.) | Total — valeur (1000 lv.) | Total trade turnover value (million leva / valuta leva) | **D3:** 1944-1947 (SG 1947-48 pp.171-173): printed thousand pre-1952 leva (1000 лв.) / 1,000; 1948-1991 (VT/SG): directly printed 1:1 in млн. лв. | — | 0 | `17834.989`, `18052.081`, `32456.019` |
| 4 | `exports_mln_valuta_leva` | numeric | `scale` | `curator_derived` | Износ — стойност (1000 лв.) | Exportation — valeur (1000 lv.) | Exports value (million leva / valuta leva) | **D3:** 1944-1947 (SG 1947-48 pp.171-173): printed thousand pre-1952 leva (1000 лв.) / 1,000; 1948-1991 (VT/SG): directly printed 1:1 in млн. лв. | — | 0 | `11356.702`, `12232.444`, `14941.736` |
| 5 | `imports_mln_valuta_leva` | numeric | `scale` | `curator_derived` | Внос — стойност (1000 лв.) | Importation — valeur (1000 lv.) | Imports value (million leva / valuta leva) | **D3:** 1944-1947 (SG 1947-48 pp.171-173): printed thousand pre-1952 leva (1000 лв.) / 1,000; 1948-1991 (VT/SG): directly printed 1:1 in млн. лв. | — | 0 | `6478.287`, `5819.637`, `17514.283` |
| 6 | `trade_balance_mln_valuta_leva` | numeric | `scale` | `curator_derived` | Превес (1000 лв.) | Balance du commerce (1000 lv.) | Balance of trade (million leva / valuta leva) | **D2:** exports_mln_valuta_leva - imports_mln_valuta_leva | — | 0 | `4878.415`, `6412.807`, `-2572.547` |
| 7 | `bloc_share_basis` | string | `nominal` | `structural_key` | — | — | Denominator basis for country/bloc shares | — | — | 3 | `total_turnover_pct` |
| 8 | `share_socialist_bloc_pct` | numeric | `scale` | `printed_agg_rate` | XVII. ВЪНШНА ТЪРГОВИЯ  /  16. Стокообмен по групи страни  /  Стокообмен  /  относителен дял  /  Социалистически страни  /  всичко | — | Share of socialist countries in total trade turnover (%) | — | — | 19 | `89.5`, `84.7`, `84.5` |
| 9 | `share_cmea_pct` | numeric | `scale` | `printed_agg_rate` | XVII. ВЪНШНА ТЪРГОВИЯ  /  16. Стокообмен по групи страни  /  Стокообмен  /  относителен дял  /  Социалистически страни  /  в т. ч.  /  страни — членки на СИВ | — | Share of CMEA member countries in total trade turnover (%) | — | — | 12 | `87.3`, `81.9`, `81.0` |
| 10 | `share_ussr_pct` | numeric | `scale` | `curator_derived` | Износ / Внос по държави: СССР — % от стойността | Exportations / Importations par pays: URSS — % de la valeur | Share of USSR in total trade turnover (%) | **D2:** 1944-1947 (SG 1947-48 pp.171-173): (exports_ussr_mln_lv + imports_ussr_mln_lv) / trade_turnover_mln_valuta_leva * 100 (source prints export/import shares separately); 1948-1991: directly printed 1:1 turnover share | — | 10 | `0.6`, `90.1`, `74.6` |
| 11 | `share_developed_capitalist_pct` | numeric | `scale` | `printed_agg_rate` | XVII. ВЪНШНА ТЪРГОВИЯ  /  16. Стокообмен по групи страни  /  Стокообмен  /  относителен дял  /  Развити капиталистически страни | — | Share of developed capitalist countries in total trade turnover (%) | — | — | 22 | `8.8`, `12.2`, `13.2` |
| 12 | `share_developing_countries_pct` | numeric | `scale` | `printed_agg_rate` | XVII. ВЪНШНА ТЪРГОВИЯ  /  16. Стокообмен по групи страни  /  Стокообмен  /  относителен дял  /  Развиващи се страни | — | Share of developing countries in total trade turnover (%) | — | — | 22 | `1.7`, `3.1`, `2.9` |
| 13 | `share_eec_pct` | numeric | `scale` | `printed_agg_rate` | XIX. ВЪНШНА ТЪРГОВИЯ  /  15. Стокообмен със страните—членки на СИВ и ЕИО  /  Стокообмен  /  относителен дял  /  Страни—членки на  /  ЕИО | — | Share of EEC countries in total trade turnover (%) | — | — | 23 | `11.8`, `12.3`, `10.2` |
| 14 | `share_other_non_cmea_eec_pct` | numeric | `scale` | `printed_agg_rate` | XIX. ВЪНШНА ТЪРГОВИЯ  /  15. Стокообмен със страните—членки на СИВ и ЕИО  /  Стокообмен  /  относителен дял  /  Други страни | — | Share of other non-CMEA, non-EEC countries in total trade turnover (%) | — | — | 23 | `12.0`, `13.8`, `13.0` |
| 15 | `exports_ussr_mln_lv` | numeric | `scale` | `curator_derived` | Износ: СССР — хиляди лева | Exportations: URSS — milliers de leva | Exports to USSR (million leva) | **D3:** 1944-1947 (SG 1947-48 pp.171-173): printed thousand pre-1952 leva (хиляди лева) / 1,000; 1948-1991 (VT/SG): directly printed 1:1 in млн. лв. | — | 10 | `112.006`, `11625.766`, `9865.249` |
| 16 | `imports_ussr_mln_lv` | numeric | `scale` | `curator_derived` | Внос: СССР — хиляди лева | Importations: URSS — milliers de leva | Imports from USSR (million leva) | **D3:** 1944-1947 (SG 1947-48 pp.171-173): printed thousand pre-1952 leva (хиляди лева) / 1,000; 1948-1991 (VT/SG): directly printed 1:1 in млн. лв. | — | 10 | `1.093`, `4631.870`, `14341.404` |
| 17 | `exports_germany_or_frg_mln_lv` | numeric | `scale` | `curator_derived` | Износ: Германия — хиляди лева | Exportations: Allemagne — milliers de leva | Exports to Germany / FRG (million leva) | **D3:** 1944-1947 (SG 1947-48 pp.171-173): printed thousand pre-1952 leva (хиляди лева) / 1,000; 1948-1991 (VT/SG): directly printed 1:1 in млн. лв. | — | 10 | `9965.135`, `59.665`, `24.311` |
| 18 | `imports_germany_or_frg_mln_lv` | numeric | `scale` | `curator_derived` | Внос: Германия — хиляди лева | Importations: Allemagne — milliers de leva | Imports from Germany / FRG (million leva) | **D3:** 1944-1947 (SG 1947-48 pp.171-173): printed thousand pre-1952 leva (хиляди лева) / 1,000; 1948-1991 (VT/SG): directly printed 1:1 in млн. лв. | — | 10 | `4675.658`, `368.562`, `63.208` |
| 19 | `source_nsi_id` | string | `nominal` | `structural_key` | — | — | NSI source publication identifier | — | — | 0 | `NSI010001567`, `NSI010004298`, `NSI010002042;NSI010002204` |
| 20 | `source_pages` | string | `nominal` | `structural_key` | — | — | Source page numbers | — | — | 0 | `SG_1947_48:171-173`, `SG_1990:22`, `VT_1962:9,15-17;VT_1965:9,20...` |
| 21 | `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | — | 0 | `Pre-1952 old leva (converted...`, `Pre-1952 old leva; geopoliti...`, `Pre-1952 old leva; USSR=74.6...` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`trade_turnover_mln_valuta_leva` (`D3`):** 1944-1947 (SG 1947-48 pp.171-173): printed thousand pre-1952 leva (1000 лв.) / 1,000; 1948-1991 (VT/SG): directly printed 1:1 in млн. лв.
- **`exports_mln_valuta_leva` (`D3`):** 1944-1947 (SG 1947-48 pp.171-173): printed thousand pre-1952 leva (1000 лв.) / 1,000; 1948-1991 (VT/SG): directly printed 1:1 in млн. лв.
- **`imports_mln_valuta_leva` (`D3`):** 1944-1947 (SG 1947-48 pp.171-173): printed thousand pre-1952 leva (1000 лв.) / 1,000; 1948-1991 (VT/SG): directly printed 1:1 in млн. лв.
- **`trade_balance_mln_valuta_leva` (`D2`):** exports_mln_valuta_leva - imports_mln_valuta_leva
- **`share_ussr_pct` (`D2`):** 1944-1947 (SG 1947-48 pp.171-173): (exports_ussr_mln_lv + imports_ussr_mln_lv) / trade_turnover_mln_valuta_leva * 100 (source prints export/import shares separately); 1948-1991: directly printed 1:1 turnover share
- **`exports_ussr_mln_lv` (`D3`):** 1944-1947 (SG 1947-48 pp.171-173): printed thousand pre-1952 leva (хиляди лева) / 1,000; 1948-1991 (VT/SG): directly printed 1:1 in млн. лв.
- **`imports_ussr_mln_lv` (`D3`):** 1944-1947 (SG 1947-48 pp.171-173): printed thousand pre-1952 leva (хиляди лева) / 1,000; 1948-1991 (VT/SG): directly printed 1:1 in млн. лв.
- **`exports_germany_or_frg_mln_lv` (`D3`):** 1944-1947 (SG 1947-48 pp.171-173): printed thousand pre-1952 leva (хиляди лева) / 1,000; 1948-1991 (VT/SG): directly printed 1:1 in млн. лв.
- **`imports_germany_or_frg_mln_lv` (`D3`):** 1944-1947 (SG 1947-48 pp.171-173): printed thousand pre-1952 leva (хиляди лева) / 1,000; 1948-1991 (VT/SG): directly printed 1:1 in млн. лв.
