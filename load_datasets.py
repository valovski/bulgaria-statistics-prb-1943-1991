#!/usr/bin/env python3
"""Quick Python loader for DOI #3: Statistical Dataset Collection of the People's Republic of Bulgaria (1943-1991)."""

import glob
import os
import pandas as pd

REPO = os.path.dirname(os.path.abspath(__file__))


def list_tables():
    out = []
    mp = os.path.join(REPO, "datasets", "01_national_time_series", "prb_master_panel_1943_1991.csv")
    if os.path.exists(mp):
        out.append(("01_national_time_series", "prb_master_panel_1943_1991", mp))
    for p in sorted(glob.glob(os.path.join(REPO, "datasets", "0*", "tables", "*.csv"))):
        layer = os.path.basename(os.path.dirname(os.path.dirname(p)))
        name = os.path.splitext(os.path.basename(p))[0]
        out.append((layer, name, p))
    return out


def load_table(name):
    key = name.replace(".csv", "")
    for _, tname, path in list_tables():
        if tname == key:
            return pd.read_csv(path)
    raise FileNotFoundError(f"Table not found: {name}")


def load_master_panel():
    return load_table("prb_master_panel_1943_1991")


if __name__ == "__main__":
    tbls = list_tables()
    print(f"Found {len(tbls)} primary CSV tables:")
    for layer, name, _ in tbls:
        print(f"  [{layer}] {name}")
    mp = load_master_panel()
    print(f"Master panel: {mp.shape[0]} years x {mp.shape[1]} columns")
