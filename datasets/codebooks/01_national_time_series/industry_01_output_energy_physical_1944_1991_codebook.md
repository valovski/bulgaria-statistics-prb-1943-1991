# Per-Table Diplomatic Codebook: `industry_01_output_energy_physical_1944_1991.csv`

- **Primary CSV:** [`datasets/01_national_time_series/tables/industry_01_output_energy_physical_1944_1991.csv`](../../01_national_time_series/tables/industry_01_output_energy_physical_1944_1991.csv) (`40` rows × `19` columns)
- **Layer:** `01_national_time_series`
- **Printed Title (BG):** VII. ПРОМИШЛЕНОСТ — 3. Обща продукция на цялата промишленост по икономически групи („А“ и „Б“); 8. Производство на по-важни видове промишлена продукция в натурално изражение [SG 1960 pp.93,96-98]
- **Printed Title (FR):** —
- **Source Volume / Pages:** NSI010001934;NSI010004298 pp. SG_1960:93,96-98;SG_1990:163; NSI010001934 pp. SG_1960:93,96-98; NSI010004298;NSI010002657 pp. SG_1990:16,18,163;SG_1970:117,125; NSI010004298 pp. SG_1990:163 (+ 10 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `year` | integer | `scale` | `structural_key` | 1939, 1948, 1949, ... [pp.93,96-98] | — | Year | — | — | 0 | `1948`, `1949`, `1950` |
| 2 | `ind_gross_output_idx_1939` | integer | `scale` | `printed_agg_rate` | 3. Обща продукция на цялата промишленост — Индекси при база 1939 г. = 100 — Общо [p.93] | — | Gross output of all industry, index (base 1939 = 100), total | — | — | 29 | `203`, `268`, `309` |
| 3 | `ind_gross_output_idx_1985` | numeric | `scale` | `printed_agg_rate` | IX. ПРОМИШЛЕНОСТ  /  25. Индекси на продукцията на цялата промишленост  /  Индекси при база 1985 = 100  /  Общо | — | Gross output of industry, index (base 1985 = 100) | — | — | 8 | `2.2`, `3.4`, `4.7` |
| 4 | `ind_group_a_means_prod_pct` | numeric | `scale` | `printed_agg_rate` | Относително тегло — Средства за производство (група „А“) [p.93] | — | Relative share in gross industrial output: means of production (Group A), percent | — | — | 10 | `36.7`, `37.0`, `38.2` |
| 5 | `ind_group_b_consumer_goods_pct` | numeric | `scale` | `printed_agg_rate` | Относително тегло — Предмети за потребление (група „Б“) [p.93] | — | Relative share in gross industrial output: consumer goods (Group B), percent | — | — | 10 | `63.3`, `63.0`, `61.8` |
| 6 | `electricity_mln_kwh` | integer | `scale` | `printed_primary` | Производство на електроенергия (млн. квч) [p.96] | — | Production of electric power, million kWh | — | — | 1 | `550`, `657`, `797` |
| 7 | `coal_extracted_ths_t` | integer | `scale` | `printed_primary` | Каменни въглища (изкопани) (хил. т) [p.96] | — | Coal (mined/extracted), thousand tons | — | — | 1 | `4266`, `5232`, `5928` |
| 8 | `steel_ths_t` | numeric | `scale` | `curator_derived` | Стомана (тона) [p.96] | — | Steel (printed in tons; scaled /1000 to thousand tons) | **D3:** 1948-1959 (SG 1960 p.96): printed metric tons (тона) / 1,000 (1 dec.); 1960-1991 (SG 1965-1992): directly printed 1:1 in хил. т | — | 1 | `5.0`, `5.8`, `5.1` |
| 9 | `rolled_ferrous_metals_ths_t` | numeric | `scale` | `curator_derived` | Валцовани черни метали (прокат) (тона) [p.96] | — | Rolled ferrous metals (prokat) (printed in tons; scaled /1000 to thousand tons) | **D3:** 1948-1959 (SG 1960 p.96): printed metric tons (тона) / 1,000 (1 dec.); 1960-1991 (SG 1965-1992): directly printed 1:1 in хил. т | — | 1 | `3.1`, `4.9`, `6.1` |
| 10 | `cement_ths_t` | integer | `scale` | `printed_primary` | Цимент (марка над „200“) — хил. т (SG 1960 p.97, SG 1965 p.106) / Цимент — хил. т (SG 1970–1992) | — | Cement, thousand tons | — | — | 1 | `378`, `491`, `602` |
| 11 | `nitrogen_fertilizers_excl_urea_100n_ths_t` | numeric | `scale` | `curator_derived` | Азотни торове (без карбамид) в условна мярка 100% азот (тона) [p.97] | — | Nitrogen fertilizers (excluding urea) in 100% nitrogen equivalent (printed in tons; scaled /1000 to thousand tons) | **D3:** All years (SG 1960 p.97 through SG 1992 p.132): printed exact metric tons (тона / т) / 1,000 (1 dec.) | — | 1 | `0.0`, `18.2`, `27.1` |
| 12 | `phosphate_fertilizers_100p2o5_ths_t` | numeric | `scale` | `curator_derived` | Фосфорни торове в условна мярка 100% P2O5 (тона) [p.97] | — | Phosphate fertilizers in 100% P2O5 equivalent (printed in tons; scaled /1000 to thousand tons) | **D3:** All years (SG 1960 p.97 through SG 1992 p.132): printed exact metric tons (тона / т) / 1,000 (1 dec.) | — | 1 | `0.0`, `3.2`, `12.9` |
| 13 | `cotton_fabrics_mln_m` | numeric | `scale` | `curator_derived` | Памучни тъкани (хил. м) [p.98] | — | Cotton fabrics (printed in thousand meters; scaled /1000 to million meters) | **D3:** All years (SG 1960 p.98 through SG 1992 p.134): printed thousand meters (хил. м) / 1,000 (1 dec.) | — | 1 | `58.3`, `65.8`, `83.1` |
| 14 | `wool_fabrics_mln_m` | numeric | `scale` | `curator_derived` | Вълнени тъкани (хил. м) [p.98] | — | Wool fabrics (printed in thousand meters; scaled /1000 to million meters) | **D3:** All years (SG 1960 p.98 through SG 1992 p.134): printed thousand meters (хил. м) / 1,000 (1 dec.) | — | 1 | `5.4`, `6.5`, `8.9` |
| 15 | `sugar_ths_t` | numeric | `scale` | `printed_primary` | 32. Производство на основни промишлени изделия по отрасли  /  Хранително-вкусова промишленост  /  Захар хил. т | — | Sugar, thousand tons | — | — | 8 | `60.6`, `65.4`, `36.9` |
| 16 | `tobacco_products_ths_t` | numeric | `scale` | `curator_derived` | 32. Производство на основни промишлени изделия по отрасли  /  Хранително-вкусова промишленост  /  Тютюневи изделия — т | — | Tobacco products output (thousand tons; scaled /1,000 from printed tons) | **D3:** Printed tobacco products output in metric tons (тона / т) divided by 1,000 to thousand metric tons | — | 1 | `7.3`, `9.2`, `10.0` |
| 17 | `source_nsi_id` | string | `nominal` | `structural_key` | — | — | NSI digital archive identifier | — | — | 0 | `NSI010001934;NSI010004298`, `NSI010001934`, `NSI010004298;NSI010002657` |
| 18 | `source_pages` | string | `nominal` | `structural_key` | — | — | Source page numbers | — | — | 0 | `SG_1960:93,96-98;SG_1990:163`, `SG_1960:93,96-98`, `SG_1990:16,18,163;SG_1970:11...` |
| 19 | `source_note` | string | `nominal` | `structural_key` | — | — | Curator source note | — | — | 0 | `Physical series from SG_1960...`, `SG_1960 Tables 3 & 8; coal=g...`, `SG_1960 Tables 3 & 8; idx_19...` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`steel_ths_t` (`D3`):** 1948-1959 (SG 1960 p.96): printed metric tons (тона) / 1,000 (1 dec.); 1960-1991 (SG 1965-1992): directly printed 1:1 in хил. т
- **`rolled_ferrous_metals_ths_t` (`D3`):** 1948-1959 (SG 1960 p.96): printed metric tons (тона) / 1,000 (1 dec.); 1960-1991 (SG 1965-1992): directly printed 1:1 in хил. т
- **`nitrogen_fertilizers_excl_urea_100n_ths_t` (`D3`):** All years (SG 1960 p.97 through SG 1992 p.132): printed exact metric tons (тона / т) / 1,000 (1 dec.)
- **`phosphate_fertilizers_100p2o5_ths_t` (`D3`):** All years (SG 1960 p.97 through SG 1992 p.132): printed exact metric tons (тона / т) / 1,000 (1 dec.)
- **`cotton_fabrics_mln_m` (`D3`):** All years (SG 1960 p.98 through SG 1992 p.134): printed thousand meters (хил. м) / 1,000 (1 dec.)
- **`wool_fabrics_mln_m` (`D3`):** All years (SG 1960 p.98 through SG 1992 p.134): printed thousand meters (хил. м) / 1,000 (1 dec.)
- **`tobacco_products_ths_t` (`D3`):** Printed tobacco products output in metric tons (тона / т) divided by 1,000 to thousand metric tons
