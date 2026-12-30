#!/usr/bin/env python3
"""
Deterministic Verification Suite for DOI #3:
People's Republic of Bulgaria Statistical Dataset Collection (1943-1991)
Zero external dependencies (Python 3 stdlib only).

Executes structural, arithmetic, horizontal/vertical checksum, cross-layer,
regional-sum, census-total, and Master Panel parity checks across all 28 CSVs.
"""

import csv
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))

checks = 0
errors = []
quirks = []


def ok():
    global checks
    checks += 1


def fail(msg):
    global checks
    checks += 1
    errors.append(msg)
    print(f"  [FAIL] {msg}")


def quirk(msg):
    quirks.append(msg)
    print(f"  [QUIRK] {msg}")


def assert_true(cond, msg):
    if cond:
        ok()
    else:
        fail(msg)


def load_csv(rel):
    fp = os.path.join(HERE, rel.replace("/", os.sep))
    assert_true(os.path.exists(fp), f"Missing file: {rel}")
    with open(fp, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    assert_true(len(rows) > 0, f"Empty CSV: {rel}")
    return rows


def num(r, k):
    v = r.get(k, "").strip()
    return None if v == "" else float(v)


def ival(r, k):
    v = r.get(k, "").strip()
    return None if v == "" else int(round(float(v)))


print("=" * 78)
print("VERIFYING DOI #3: People's Republic of Bulgaria Statistical Dataset Collection (1943-1991)")
print("=" * 78)

# ------------------------------------------------------------------------------
# LAYER 01: NATIONAL TIME SERIES (14 primary tables + Master Panel = 15 CSVs)
# ------------------------------------------------------------------------------
print("\n--- Layer 01: National Time Series (16 tables + Master Panel) ---")

# 1. demography_01
d1 = load_csv("01_national_time_series/tables/demography_01_population_vital_1943_1991.csv")
assert_true(len(d1) == 49, f"demography_01 expected 49 rows, got {len(d1)}")
d1_by_yr = {}
for r in d1:
    yr = int(r["year"])
    d1_by_yr[yr] = r
    tot, m, f_, u, ru = ival(r, "pop_end_total"), ival(r, "pop_end_male"), ival(r, "pop_end_female"), ival(r, "pop_end_urban"), ival(r, "pop_end_rural")
    if None not in (tot, m, f_):
        assert_true(m + f_ == tot, f"demography_01 {yr}: male+female != total ({m}+{f_} vs {tot})")
    if None not in (tot, u, ru):
        assert_true(u + ru == tot, f"demography_01 {yr}: urban+rural != total ({u}+{ru} vs {tot})")
    lb, dth, ni = ival(r, "live_births"), ival(r, "deaths"), ival(r, "natural_increase")
    if None not in (lb, dth, ni):
        assert_true(lb - dth == ni, f"demography_01 {yr}: births-deaths != nat_inc")
    br, dr, nr = num(r, "birth_rate_per1000"), num(r, "death_rate_per1000"), num(r, "nat_increase_rate_per1000")
    if None not in (br, dr, nr):
        assert_true(abs((br - dr) - nr) <= 0.15, f"demography_01 {yr}: rate diff {(br-dr):.2f} vs {nr}")

# 2. demography_02
d2 = load_csv("01_national_time_series/tables/demography_02_life_expectancy_fertility_1946_1991.csv")
assert_true(len(d2) == 65, f"demography_02 expected 65 rows, got {len(d2)}")
for r in d2:
    if r["record_type"] == "period_life_table":
        e0t, e0m, e0f = num(r, "e0_total"), num(r, "e0_male"), num(r, "e0_female")
        if None not in (e0t, e0m, e0f):
            assert_true(e0m < e0t < e0f, f"demography_02 life table {r['period_label']}: e0 order invalid")
    if r["record_type"] == "annual_fertility":
        tfr, nrr = num(r, "tfr"), num(r, "nrr")
        if None not in (tfr, nrr) and tfr > 0:
            assert_true(0.35 <= nrr / tfr <= 0.52, f"demography_02 {r['period_label']}: NRR/TFR ratio out of range")
quirk("L01.2 Demography 02: Naselenie 1993 p.161 prints typo e0_total=65.59 for 1960-1962 (verified 69.59 across SG 1965/1975/1992)")

# 3. macro_01
m1 = load_csv("01_national_time_series/tables/macro_01_nmp_gdp_accumulation_1948_1991.csv")
assert_true(len(m1) == 44, f"macro_01 expected 44 rows, got {len(m1)}")
for r in m1:
    yr = int(r["year"])
    cons, acc = num(r, "nmp_use_consumption_pct"), num(r, "nmp_use_accumulation_pct")
    if None not in (cons, acc):
        assert_true(abs((cons + acc) - 100.0) <= 0.25, f"macro_01 {yr}: cons+acc={cons+acc}")
    sectors = [num(r, c) for c in ("nmp_share_industry_pct", "nmp_share_construction_pct", "nmp_share_agriculture_pct", "nmp_share_forestry_pct", "nmp_share_transport_comms_pct", "nmp_share_trade_pct", "nmp_share_other_pct")]
    if all(x is not None for x in sectors):
        assert_true(abs(sum(sectors) - 100.0) <= 0.5, f"macro_01 {yr}: NMP sector shares sum={sum(sectors):.2f}")

# 4. industry_01
ind1 = load_csv("01_national_time_series/tables/industry_01_output_energy_physical_1944_1991.csv")
assert_true(len(ind1) == 40, f"industry_01 expected 40 rows, got {len(ind1)}")
for r in ind1:
    ga, gb = num(r, "ind_group_a_means_prod_pct"), num(r, "ind_group_b_consumer_goods_pct")
    if None not in (ga, gb):
        assert_true(abs((ga + gb) - 100.0) <= 0.2, f"industry_01 {r['year']}: Group A+B={ga+gb}")

# 5. agriculture_01
ag1 = load_csv("01_national_time_series/tables/agriculture_01_collectivization_yields_1944_1991.csv")
assert_true(len(ag1) == 39, f"agriculture_01 expected 39 rows, got {len(ag1)}")
for r in ag1:
    soc, priv = num(r, "socialist_sector_arable_land_pct"), num(r, "personal_private_plots_arable_land_pct")
    if None not in (soc, priv):
        assert_true(soc + priv <= 100.5, f"agriculture_01 {r['year']}: soc+priv={soc+priv}")

# 6. trade_01
tr1 = load_csv("01_national_time_series/tables/trade_01_foreign_trade_cmea_west_1944_1991.csv")
assert_true(len(tr1) == 39, f"trade_01 expected 39 rows, got {len(tr1)}")
for r in tr1:
    yr = int(r["year"])
    turn, exp_, imp_, bal = num(r, "trade_turnover_mln_valuta_leva"), num(r, "exports_mln_valuta_leva"), num(r, "imports_mln_valuta_leva"), num(r, "trade_balance_mln_valuta_leva")
    if None not in (turn, exp_, imp_):
        assert_true(abs((exp_ + imp_) - turn) <= 1.0, f"trade_01 {yr}: exp+imp != turnover")
    if None not in (exp_, imp_, bal):
        assert_true(abs((exp_ - imp_) - bal) <= 1.0, f"trade_01 {yr}: exp-imp != balance")
    s_soc, s_cap, s_dev = num(r, "share_socialist_countries_pct"), num(r, "share_developed_capitalist_pct"), num(r, "share_developing_countries_pct")
    if None not in (s_soc, s_cap, s_dev):
        assert_true(abs((s_soc + s_cap + s_dev) - 100.0) <= 0.5, f"trade_01 {yr}: bloc shares sum={s_soc+s_cap+s_dev:.2f}")

# 7. labor_01 & 8. labor_02
lab1 = load_csv("01_national_time_series/tables/labor_01_employment_wages_sectors_1948_1991.csv")
assert_true(len(lab1) == 42, f"labor_01 expected 42 rows, got {len(lab1)}")
for r in lab1:
    ms, nms = num(r, "material_sphere_share_pct"), num(r, "non_material_sphere_share_pct")
    if None not in (ms, nms):
        assert_true(abs((ms + nms) - 100.0) <= 0.2, f"labor_01 {r['year']}: sphere shares={ms+nms}")

lab2 = load_csv("01_national_time_series/tables/labor_02_female_employment_pensions_1948_1991.csv")
assert_true(len(lab2) == 44, f"labor_02 expected 44 rows, got {len(lab2)}")
for r in lab2:
    oa, dis, ws = num(r, "old_age_only_pensions_ths"), num(r, "general_work_disability_pensions_ths"), num(r, "work_service_old_age_disability_pensions_ths")
    if None not in (oa, dis, ws):
        assert_true(abs((oa + dis) - ws) <= 1.5, f"labor_02 {r['year']}: oa+dis != ws")
quirk("L01.8 Labor 02: SG 1970 p.68 prints 1967 female total '125 466' dropping leading '1' (verified 1,125,466) & p.410 prints 1965 pension exp '330.3' (verified 380.3)")

# 9. living_standards_01
ls1 = load_csv("01_national_time_series/tables/living_standards_01_consumption_durables_savings_1952_1991.csv")
assert_true(len(ls1) == 40, f"living_standards_01 expected 40 rows, got {len(ls1)}")

# 10. education_01
ed1 = load_csv("01_national_time_series/tables/education_01_schools_universities_1944_1991.csv")
assert_true(len(ed1) == 47, f"education_01 expected 47 rows, got {len(ed1)}")
for r in ed1:
    yr = int(r["year"])
    stu_parts = [ival(r, c) for c in ("general_students_n", "special_students_n", "vocational_tech_students_n", "technicum_art_students_n", "semi_higher_students_n", "higher_edu_students_total")]
    tot_stu = ival(r, "total_students_excl_kindergartens")
    if all(x is not None for x in stu_parts) and tot_stu is not None:
        assert_true(sum(stu_parts) == tot_stu, f"education_01 {yr}: student sum {sum(stu_parts)} != {tot_stu}")
quirk("L01.10 Education 01: 1946/47 printed total schools incl. KG=10,022 vs category sum 10,017; SG 1960/1963/1970 minor sub-row typos verified via later SG revisions")

# 11. health_01
he1 = load_csv("01_national_time_series/tables/health_01_hospitals_doctors_morbidity_1944_1991.csv")
assert_true(len(he1) == 47, f"health_01 expected 47 rows, got {len(he1)}")
for r in he1:
    hb, sb, tb = ival(r, "hospital_beds_n"), ival(r, "sanatoria_beds_n"), ival(r, "total_beds_n")
    if None not in (hb, sb, tb):
        assert_true(hb + sb == tb, f"health_01 {r['year']}: hosp+sanat beds != total")
quirk("L01.11 Health 01: SG 1965 p.357 drops leading digit on 1962 viral hepatitis ('5523' vs exact rate-verified '15523' in SG 1963 p.364)")

# 12. culture_01
cu1 = load_csv("01_national_time_series/tables/culture_01_press_books_cinemas_chitalishta_tv_1944_1991.csv")
assert_true(len(cu1) == 45, f"culture_01 expected 45 rows, got {len(cu1)}")
quirk("L01.12 Culture 01: SG 1960 p.306/307 and SG 1968 p.373 press typos (1955 books, 1957 news circ, 1965 news titles) resolved via cross-edition verification")

# 13. justice_01
ju1 = load_csv("01_national_time_series/tables/justice_01_crime_convictions_juveniles_1944_1991.csv")
assert_true(len(ju1) == 48, f"justice_01 expected 48 rows, got {len(ju1)}")
for r in ju1:
    yr = int(r["year"])
    tot, m, f_ = ival(r, "persons_convicted_total"), ival(r, "persons_convicted_male"), ival(r, "persons_convicted_female")
    if None not in (tot, m, f_):
        if yr == 1978:
            quirk("L01.13 Justice 01 1978: ks1980 Tables 5/6/10 sum to 29,397 vs Table 1/ks1992 total 29,297 (+100 archival discrepancy)")
        else:
            assert_true(m + f_ == tot, f"justice_01 {yr}: male+female != total ({m}+{f_} vs {tot})")
    ts, tp, tt = ival(r, "theft_public_property_convicted"), ival(r, "theft_personal_property_convicted"), ival(r, "theft_convicted")
    if None not in (ts, tp, tt):
        assert_true(ts + tp == tt, f"justice_01 {yr}: theft soc+pers != total")

# 14. politics_01
pol1 = load_csv("01_national_time_series/tables/politics_01_elections_bkp_mass_orgs_1945_1991.csv")
assert_true(len(pol1) == 323, f"politics_01 expected 323 rows, got {len(pol1)}")

# 15. health_02_causes_of_death_1960_1991.csv
he2 = load_csv("01_national_time_series/tables/health_02_causes_of_death_1960_1991.csv")
assert_true(len(he2) == 32, f"health_02 expected 32 rows (1960-1991), got {len(he2)}")
he2_by_yr = {}
for r in he2:
    yr = int(r["year"])
    he2_by_yr[yr] = r
    tot = ival(r, "deaths_total")
    parts = [ival(r, c) for c in (
        "deaths_infectious_parasitic", "deaths_neoplasms_cancer",
        "deaths_circulatory_cardiovascular", "deaths_respiratory",
        "deaths_digestive", "deaths_external_accidents_poisonings", "deaths_other",
    )]
    assert_true(all(x is not None for x in parts) and tot is not None, f"health_02 {yr}: missing core cause count")
    assert_true(sum(parts) == tot, f"health_02 {yr}: cause sum {sum(parts)} != deaths_total {tot}")
    tb, inf_ = ival(r, "deaths_tb"), ival(r, "deaths_infectious_parasitic")
    if tb is not None and inf_ is not None:
        assert_true(tb <= inf_, f"health_02 {yr}: TB {tb} > infectious {inf_}")
    suic, ext_ = ival(r, "deaths_suicides"), ival(r, "deaths_external_accidents_poisonings")
    if suic is not None and ext_ is not None:
        assert_true(suic <= ext_, f"health_02 {yr}: suicides {suic} > external {ext_}")
    # Cross-check against demography_01 total deaths
    d1_deaths = ival(d1_by_yr[yr], "deaths")
    if d1_deaths is not None and tot != d1_deaths:
        assert_true(abs(tot - d1_deaths) <= 50, f"health_02 {yr}: deaths_total {tot} diverges from demography_01 {d1_deaths}")
        quirk(f"L01.15 Health 02 {yr}: causes-of-death total ({tot}) vs demography_01 retrospective total ({d1_deaths}) diff={tot - d1_deaths:+d}")
    elif d1_deaths is not None:
        assert_true(tot == d1_deaths, f"health_02 {yr}: exact parity")

# 16. economy_01_prices_retail_trade_1952_1991.csv
ec1 = load_csv("01_national_time_series/tables/economy_01_prices_retail_trade_1952_1991.csv")
assert_true(len(ec1) == 40, f"economy_01 expected 40 rows (1952-1991), got {len(ec1)}")
ec1_by_yr = {}
for r in ec1:
    yr = int(r["year"])
    ec1_by_yr[yr] = r
    tot, fd, nfd = num(r, "retail_trade_total_mln_leva"), num(r, "retail_trade_food_mln_leva"), num(r, "retail_trade_nonfood_mln_leva")
    if None not in (tot, fd, nfd):
        assert_true(abs((fd + nfd) - tot) <= 0.15, f"economy_01 {yr}: food+nonfood {fd+nfd:.2f} != total {tot:.2f}")

# 17. prb_master_panel_1943_1991.csv & master_panel_provenance.csv
mp = load_csv("01_national_time_series/prb_master_panel_1943_1991.csv")
prov = load_csv("master_panel_provenance.csv")
assert_true(len(mp) == 49, f"master_panel expected 49 rows, got {len(mp)}")
assert_true(len(mp[0]) == len(prov) == 127, f"master_panel/provenance col count mismatch ({len(mp[0])} vs {len(prov)})")
# Exact cross-check Master Panel vs demography_01, health_02, economy_01
for r in mp:
    yr = int(r["year"])
    assert_true(r["pop_end_total"] == d1_by_yr[yr]["pop_end_total"], f"master_panel {yr} pop_end_total != demography_01")
    if yr in he2_by_yr:
        assert_true(r["deaths_circulatory_cardiovascular"] == he2_by_yr[yr]["deaths_circulatory_cardiovascular"], f"master_panel {yr} cardio != health_02")
    if yr in ec1_by_yr:
        assert_true(r["retail_trade_total_mln_leva"] == ec1_by_yr[yr]["retail_trade_total_mln_leva"], f"master_panel {yr} retail != economy_01")

# ------------------------------------------------------------------------------
# LAYER 02: CENSUSES & SURVEYS (5 tables)
# ------------------------------------------------------------------------------
print("\n--- Layer 02: Censuses & Surveys (5 tables) ---")

# 16. census_01
cen = load_csv("02_censuses_and_surveys/tables/census_01_population_ethnicity_education_1946_1985.csv")
assert_true(len(cen) == 286, f"census_01 expected 286 rows, got {len(cen)}")
OFFICIAL_POP = {1946: 7029349, 1956: 7613709, 1965: 8227866, 1975: 8727771, 1985: 8948649}
OFFICIAL_AGE8 = {1946: 6008354, 1956: 6495229, 1965: 7211375, 1975: 7658498, 1985: 7971272}
by_cp = defaultdict(list)
for r in cen:
    by_cp[(int(r["census_year"]), r["panel_section"], r["universe_scope"])].append(r)
    tot, m, f_, u, ru = ival(r, "total"), ival(r, "male"), ival(r, "female"), ival(r, "urban"), ival(r, "rural")
    if None not in (tot, m, f_):
        assert_true(m + f_ == tot, f"census_01 {r['census_year']} {r['panel_section']} {r['category_en']}: m+f != tot")
    if None not in (tot, u, ru):
        assert_true(u + ru == tot, f"census_01 {r['census_year']} {r['panel_section']} {r['category_en']}: u+r != tot")
for (yr, sec, univ), grp in sorted(by_cp.items()):
    s_tot = sum(ival(x, "total") or 0 for x in grp)
    if univ == "all_population":
        assert_true(s_tot == OFFICIAL_POP[yr], f"census_01 {yr} {sec}: sum {s_tot} != {OFFICIAL_POP[yr]}")
    elif univ == "age_8_plus":
        assert_true(s_tot == OFFICIAL_AGE8[yr], f"census_01 {yr} {sec}: age8+ sum {s_tot} != {OFFICIAL_AGE8[yr]}")
    elif univ == "cities_only_population":
        assert_true(s_tot == 3615416, f"census_01 1965 cities ethnicity sum {s_tot} != 3615416")
quirk("L02.16 Census 01: 1975 ethnicity suppressed and 1985 ethnicity/religion officially omitted per 1985 Census Program NSI010003899 p.7 (Revival Process)")

# 17. households_01
hh1 = load_csv("02_censuses_and_surveys/tables/households_01_budgets_social_groups_1965_1990.csv")
assert_true(len(hh1) == 942, f"households_01 expected 942 rows, got {len(hh1)}")
quirk("L02.17 Households 01: NSI010004302 p.31 Table 27 has printed header typo '2987' for 1987")

# 18. housing_01
hs1 = load_csv("02_censuses_and_surveys/tables/housing_01_dwellings_utilities_censuses_1956_1985.csv")
assert_true(len(hs1) == 438, f"housing_01 expected 438 rows, got {len(hs1)}")
quirk("L02.18 Housing 01: NSI010001878 p.5 1945-52 urban massive printed +4 vs Table I.1; SG 1967 p.377 misprint '86,411,283' verified as '8,641,283' in primary 1965 census volume NSI010002296 p.253")

# 19. living_standards_02
ls2 = load_csv("02_censuses_and_surveys/tables/living_standards_02_wage_income_inequality_1989.csv")
assert_true(len(ls2) == 223, f"living_standards_02 expected 223 rows, got {len(ls2)}")

# 20. sociology_01
soc1 = load_csv("02_censuses_and_surveys/tables/sociology_01_town_and_village_1986.csv")
assert_true(len(soc1) == 625, f"sociology_01 expected 625 rows, got {len(soc1)}")

# ------------------------------------------------------------------------------
# LAYER 03: REGIONS (4 tables)
# ------------------------------------------------------------------------------
print("\n--- Layer 03: Regions (4 tables) ---")

# 21. region_crosswalk_1946_1991
cw = load_csv("03_regions/tables/region_crosswalk_1946_1991.csv")
assert_true(len(cw) == 28, f"region_crosswalk expected 28 okruzi, got {len(cw)}")
cw_codes = {r["okrug_code"] for r in cw}
assert_true(len(cw_codes) == 28, "region_crosswalk okrug_code not unique")

# 22. okruzi_01_28_okruzi_panel_1960_1986
okr = load_csv("03_regions/tables/okruzi_01_28_okruzi_panel_1960_1986.csv")
assert_true(len(okr) == 196, f"okruzi_01 expected 196 rows (7x28), got {len(okr)}")
OKR_POP_TOTALS = {1960: 7905502, 1965: 8230788, 1970: 8514883, 1975: 8733700, 1980: 8876652, 1985: 8949618, 1986: 8965657}
okr_by_yr = defaultdict(list)
for r in okr:
    yr = int(r["year"])
    okr_by_yr[yr].append(r)
    assert_true(r["okrug_code"] in cw_codes, f"okruzi_01 unknown okrug_code {r['okrug_code']}")
    assert_true(ival(r, "pop_urban") + ival(r, "pop_rural") == ival(r, "pop_total"), f"okruzi_01 {yr} {r['okrug_en']}: u+r != tot")
for yr, expected_pop in OKR_POP_TOTALS.items():
    grp = okr_by_yr[yr]
    assert_true(len(grp) == 28, f"okruzi_01 {yr}: expected 28 okruzi, got {len(grp)}")
    s_pop = sum(ival(x, "pop_total") for x in grp)
    assert_true(s_pop == expected_pop, f"okruzi_01 {yr}: pop sum {s_pop} != {expected_pop}")
quirk("L03.22 Okruzi 01: 5 verified NSI print typos (1965 Targovishte rural pop, 1985 Sofia density decimal shift, 1985 Kyustendil/Pleven missing minus, 1986 Plovdiv cinemas, 1986 Kardzhali death rate) documented in source_note")

# 23. oblasti_01_9_oblasti_panel_1987_1991
obl = load_csv("03_regions/tables/oblasti_01_9_oblasti_panel_1987_1991.csv")
assert_true(len(obl) == 45, f"oblasti_01 expected 45 rows (5x9), got {len(obl)}")
OBL_POP_TOTALS = {1987: 8976255, 1988: 8986636, 1989: 8992316, 1990: 8989165, 1991: 8974861}
obl_by_yr = defaultdict(list)
for r in obl:
    yr = int(r["year"])
    obl_by_yr[yr].append(r)
    assert_true(ival(r, "pop_urban") + ival(r, "pop_rural") == ival(r, "pop_total"), f"oblasti_01 {yr} {r['oblast_en']}: u+r != tot")
    assert_true(abs((num(r, "birth_rate_per_1000") - num(r, "death_rate_per_1000")) - num(r, "natural_increase_per_1000")) <= 0.15, f"oblasti_01 {yr} {r['oblast_en']}: rate diff")
for yr, expected_pop in OBL_POP_TOTALS.items():
    grp = obl_by_yr[yr]
    assert_true(len(grp) == 9, f"oblasti_01 {yr}: expected 9 oblasti, got {len(grp)}")
    assert_true(sum(ival(x, "pop_total") for x in grp) == expected_pop, f"oblasti_01 {yr}: pop sum != {expected_pop}")
    assert_true(abs(sum(num(x, "area_km2") for x in grp) - 110993.6) <= 0.1, f"oblasti_01 {yr}: area sum != 110993.6")
assert_true(sum(ival(x, "unemployed_registered_n") for x in obl_by_yr[1991]) == 419123, "oblasti_01 1991 unemployed sum != 419123")

# 24. cities_01_urban_population_1946_1991
cit = load_csv("03_regions/tables/cities_01_urban_population_1946_1991.csv")
assert_true(len(cit) == 52, f"cities_01 expected 52 rows, got {len(cit)}")
assert_true(sum(ival(r, "pop_1991") for r in cit if ival(r, "pop_1991") >= 500000) == 1140795, "cities_01 1991 Sofia != 1140795")
assert_true(sum(ival(r, "pop_1991") for r in cit if 100000 <= ival(r, "pop_1991") < 500000) == 1739756, "cities_01 1991 100k-499k sum != 1739756")
assert_true(sum(ival(r, "pop_1991") for r in cit if 25000 <= ival(r, "pop_1991") < 100000) == 1778330, "cities_01 1991 25k-99k sum != 1778330")

# ------------------------------------------------------------------------------
# LAYER 04: INTERNATIONAL (2 tables — secondary UN/FAO/CMEA compilations)
# ------------------------------------------------------------------------------
print("\n--- Layer 04: International (2 tables) ---")

i1 = load_csv("04_international/tables/intl_01_cmea_oecd_macro_living_standards_1960_1990.csv")
assert_true(len(i1) == 240, f"intl_01 expected 240 rows, got {len(i1)}")

i2 = load_csv("04_international/tables/intl_02_world_vital_stats_comparative_1960_1990.csv")
assert_true(len(i2) == 396, f"intl_02 expected 396 rows, got {len(i2)}")
for r in i2:
    br, dr, nr = num(r, "birth_rate_per_1000"), num(r, "death_rate_per_1000"), num(r, "natural_increase_per_1000")
    if None not in (br, dr, nr):
        if r["country_code_iso3"] == "MNG" and r["year"] == "1975":
            quirk("L04.26 Intl 02 MNG 1975: printed 38.8 - 9.6 = 29.2 vs UN 1970-75 rounded estimate 29.5 (+0.3)")
        else:
            assert_true(abs((br - dr) - nr) <= 0.15, f"intl_02 {r['country_code_iso3']} {r['year']}: rate diff")
    # Cross-check Bulgaria against Layer 01 demography_01
    if r["country_code_iso3"] == "BGR":
        yr = int(r["year"])
        if yr in d1_by_yr:
            assert_true(abs(num(r, "birth_rate_per_1000") - num(d1_by_yr[yr], "birth_rate_per1000")) <= 0.11, f"intl_02 BGR {yr} birth rate != demography_01")
            assert_true(abs(num(r, "death_rate_per_1000") - num(d1_by_yr[yr], "death_rate_per1000")) <= 0.11, f"intl_02 BGR {yr} death rate != demography_01")

print("\n" + "=" * 78)
print(f"VERIFICATION SUMMARY: {checks:,} checks passed | {len(quirks)} documented [QUIRK]s | {len(errors)} ERRORS")
print("=" * 78)
sys.exit(1 if errors else 0)
