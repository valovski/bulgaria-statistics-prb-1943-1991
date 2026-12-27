# Per-Table Diplomatic Codebook: `politics_01_elections_bkp_mass_orgs_1945_1991.csv`

- **Primary CSV:** [`datasets/01_national_time_series/tables/politics_01_elections_bkp_mass_orgs_1945_1991.csv`](../../01_national_time_series/tables/politics_01_elections_bkp_mass_orgs_1945_1991.csv) (`323` rows × `13` columns)
- **Layer:** `01_national_time_series`
- **Printed Title (BG):** XXI. Обществено организиране и подпомагане. А. Законодателни избори (SG 1947, pp. 434-437)
- **Printed Title (FR):** Organisation et assistance publiques. Elections législatives (SG 1947, pp. 434-437)
- **Source Volume / Pages:** NSI010001498_p434-438_pdf452-456; NSI010001567_p316-319_pdf328-331; NSI010004058_p14-16_pdf032-034; NSI010004118_p14-16_pdf030-032; NSI010004058_p14-16_pdf032-034 (+ 8 more refs)
- **Master References:** [`CODEBOOK.md`](../../CODEBOOK.md) · [`codebook_master.csv`](../../codebook_master.csv)

## Variable Dictionary (1:1 Diplomatic Column Mapping)

| # | Column | Type | SPSS Measure | Origin | Verbatim BG Header | Verbatim FR Header | Literal EN Label | Derivation (D1–D4) & Formula | Official Source Definition | Missing | Sample Values |
|---:|---|---|---|---:|---|---|---|---|---|---:|---|
| 1 | `panel_section` | string | `nominal` | `structural_key` | — | — | Panel section identifier | — | — | 0 | `legislative_elections`, `elected_organs_composition`, `state_organs_and_councils` |
| 2 | `year` | integer | `scale` | `structural_key` | — | — | Year | — | — | 0 | `1945`, `1946`, `1986` |
| 3 | `ref_date` | string | `nominal` | `structural_key` | Дата на изборите | Date des élections | Date of elections | — | — | 0 | `1945-11-18`, `1946-10-27`, `1986-06-08` |
| 4 | `entity_code` | string | `nominal` | `structural_key` | — | — | Entity code | — | — | 0 | `xxvi_national_assembly`, `vi_grand_national_assembly`, `ix_national_assembly` |
| 5 | `entity_label_en` | string | `nominal` | `structural_key` | — | — | Entity label in English | — | — | 0 | `XXVI Ordinary National Assem...`, `VI Grand National Assembly`, `IX National Assembly deputie...` |
| 6 | `entity_label_bg` | string | `nominal` | `structural_key` | Народни събрания; Области; Партийна принадлежност | Assemblées Nationales; Régions administratives; Appartenance politique | Entity label in Bulgarian (National Assemblies / Administrative regions / Party affiliation) | — | — | 0 | `XXVI Обикновено народно събр...`, `VI Велико народно събрание`, `Народни представители (IX НС...` |
| 7 | `indicator_code` | string | `nominal` | `structural_key` | — | — | Indicator code | — | — | 0 | `registered_voters_total`, `registered_voters_urban`, `registered_voters_rural` |
| 8 | `indicator_label_en` | string | `nominal` | `structural_key` | — | — | Indicator label in English | — | — | 0 | `Registered voters (total)`, `Registered voters (urban)`, `Registered voters (rural)` |
| 9 | `value` | integer | `scale` | `printed_primary` | Избиратели; Гласували лица; Народни представители | Electeurs; Votants; Députés | Numeric indicator value (electors, voters, deputies) | — | SG 1947, p. 435: 1) Тук са включени 249 743 гласували неразпределени по пол от гр. София; 2) Тук са включени 313 968 избиратели неразпределени по пол от гр. София. | 0 | `4558332`, `1375384`, `3182948` |
| 10 | `unit` | string | `nominal` | `structural_key` | — | — | Unit of measurement | — | — | 0 | `persons`, `count` |
| 11 | `share_pct` | numeric | `scale` | `curator_derived` | Гласували на 100 избиратели (и изчислени дялове) | Votants pour 100 électeurs | Percentage share (%) | **D2:** Printed turnout/vote percentage where tabulated; exact 100 * count / total_votes where only raw counts are printed | — | 172 | `30.2`, `69.8`, `54.3` |
| 12 | `source_ref` | string | `nominal` | `structural_key` | — | — | Source reference identifier | — | — | 0 | `NSI010001498_p434-438_pdf452...`, `NSI010001567_p316-319_pdf328...`, `NSI010004058_p14-16_pdf032-0...` |
| 13 | `source_note` | string | `nominal` | `structural_key` | — | — | Source note | — | — | 258 | `XXVI Ordinary National Assem...`, `Includes 313,968 voters of S...`, `Excludes 313,968 Sofia City ...` |

## Curator-Derived Variables in This Table (4-Class Policy D1–D4)

The following variables are computed deterministically by the curator rather than transcribed verbatim from a printed cell, and are automatically excluded from `datasets/audit/sample_blind_audit.py`:

- **`share_pct` (`D2`):** Printed turnout/vote percentage where tabulated; exact 100 * count / total_votes where only raw counts are printed
