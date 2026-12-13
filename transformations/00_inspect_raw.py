"""Step 0 · Look before cleaning: inspect the two raw files without changing them (Exercise 4, cleaning plan).

Input : raw/antibiotic-resistance_ecdc-ears-net_2016-2025_downloaded-2026-12-06.csv  (not published, see raw/README.md)
        raw/antibiotic-consumption_ecdc-esac-net_2016-2025_downloaded-2026-12-06.csv
Output: nothing is written; the script prints the counts used in exercises/04-cleaning-report.md
        (rows, columns, distinct values, empty cells, duplicates, missing country-years, random rows to check by hand).
Run from the repository root:  python transformations/00_inspect_raw.py
"""
import pandas as pd

EARS = "raw/antibiotic-resistance_ecdc-ears-net_2016-2025_downloaded-2026-12-06.csv"
ESAC = "raw/antibiotic-consumption_ecdc-esac-net_2016-2025_downloaded-2026-12-06.csv"

print("=== EARS-Net (resistance) ===")
r = pd.read_csv(EARS)
print(f"rows {len(r)}, columns {r.shape[1]}: {list(r.columns)}")
for col in ["HealthTopic", "Population", "Indicator", "Unit", "Time", "RegionCode"]:
    print(f"{col}: {r[col].nunique()} distinct -> {sorted(r[col].astype(str).unique())}")
print("Column types:", dict(r.dtypes.astype(str)))
print("Cells with spaces at the start or end (text columns):",
      sum((r[c].astype(str) != r[c].astype(str).str.strip()).sum() for c in ["HealthTopic", "Population", "Indicator", "Unit", "RegionCode", "RegionName"]))
print("Empty NumValue:", r["NumValue"].isna().sum())
print(r[r["NumValue"].isna()].groupby(["Indicator", "RegionName"]).size().to_string())
print("Empty TxtValue:", r["TxtValue"].isna().sum(), "of", len(r))
key = ["Population", "Indicator", "Time", "RegionCode"]
print("Duplicates: identical rows", r.duplicated().sum(), "| same key", key, r.duplicated(key).sum())
print("Rows per country:")
print(r.groupby(["RegionCode", "RegionName"]).size().to_string())

combos = r.groupby(["RegionName", "Population", "Time"]).size()
full = pd.MultiIndex.from_product([r.RegionName.unique(), r.Population.unique(), r.Time.unique()])
missing = full.difference(combos.index)
print(f"Country x bug-drug x year combinations: {len(combos)} present, {len(missing)} missing")
print(pd.Series([m[0] for m in missing]).value_counts().to_string())

print("\n=== ESAC-Net (consumption) ===")
c = pd.read_csv(ESAC)
print(f"rows {len(c)}, columns {c.shape[1]}: {list(c.columns)}")
print("Rows that are not a country:", [x for x in c.country if "EU/EEA" in x])
print("Duplicate country names:", c.country.duplicated().sum())
empty = [(i, col) for i in c.index for col in c.columns[1:] if pd.isna(c.loc[i, col])]
print(f"Empty cells: {len(empty)} ->", [(c.loc[i, 'country'], col) for i, col in empty])
print("Min and max per year:")
print(c.drop(columns="country").agg(["min", "max"]).to_string())

print("\n=== Names in the two sources ===")
print("Only in ESAC-Net:", sorted(set(c.country) - set(r.RegionName)))
print("Only in EARS-Net:", sorted(set(r.RegionName) - set(c.country)))
