"""Step 1 · Tidy the EARS-Net extract (raw/) into one row per country, bug-drug pair and year.

Input : raw/antibiotic-resistance_ecdc-ears-net_2016-2025_downloaded-2026-12-06.csv  (long format, as exported by the ECDC Surveillance Atlas)
Output: transformations/ears_net_tidy.csv

What it does (see CLEANING-LOG.md for the reasons):
1. keeps the counts (tested isolates N, resistant isolates R) and ECDC's percentage;
2. recomputes the percentage as R / N * 100 and checks that it matches ECDC's value;
3. adds a 95% confidence interval for the percentage (Wilson score interval);
4. adds flags: low_n (< 30 tested isolates), not_eu_eea (United Kingdom after Brexit and Liechtenstein, kept but flagged).
Run from the repository root:  python transformations/01_tidy_ears_net.py
"""
import math
import pandas as pd

RAW = "raw/antibiotic-resistance_ecdc-ears-net_2016-2025_downloaded-2026-12-06.csv"
OUT = "transformations/ears_net_tidy.csv"

SHORT = {
    "Escherichia coli|Third-generation cephalosporins": "E. coli - 3rd-gen. cephalosporins",
    "Klebsiella pneumoniae|Carbapenems": "K. pneumoniae - carbapenems",
    "Klebsiella pneumoniae|Third-generation cephalosporins": "K. pneumoniae - 3rd-gen. cephalosporins",
    "Staphylococcus aureus|Meticillin (MRSA)": "S. aureus - meticillin (MRSA)",
}
IND = {"Total tested isolates": "tested", "R - resistant isolates": "resistant",
       "R - resistant isolates, percentage": "pct_resistant_ecdc"}


def wilson(r, n, z=1.96):
    if not n or n == 0 or pd.isna(r):
        return (float("nan"), float("nan"))
    p = r / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (100 * max(0, centre - half), 100 * min(1, centre + half))


raw = pd.read_csv(RAW, dtype={"NumValue": float})
# Duplicates check (checklist item 8): one value per country, bug-drug pair, indicator and year.
# pivot_table below keeps the "first" value, so a duplicate would be hidden: stop instead.
KEY = ["RegionCode", "Population", "Indicator", "Time"]
assert not raw.duplicated(KEY).any(), f"{raw.duplicated(KEY).sum()} duplicated keys in the raw file"
raw["measure"] = raw["Indicator"].str.strip().map(IND)
wide = (raw.pivot_table(index=["RegionCode", "RegionName", "Population", "Time"],
                        columns="measure", values="NumValue", aggfunc="first")
           .reset_index())
wide.columns.name = None
wide = wide.rename(columns={"RegionCode": "country_code", "RegionName": "country", "Time": "year"})
wide["bug_drug"] = wide["Population"].map(SHORT)
wide = wide.drop(columns="Population")

wide["pct_resistant"] = 100 * wide["resistant"] / wide["tested"]
diff = (wide["pct_resistant"] - wide["pct_resistant_ecdc"]).abs()
assert (diff.dropna() < 0.01).all(), "recomputed percentage differs from ECDC's"

ci = wide.apply(lambda r: wilson(r["resistant"], r["tested"]), axis=1, result_type="expand")
wide["ci95_low"], wide["ci95_high"] = ci[0], ci[1]
wide["low_n"] = wide["tested"] < 30
wide["not_eu_eea"] = wide["country_code"].isin(["UK", "LI"])

cols = ["country_code", "country", "bug_drug", "year", "tested", "resistant",
        "pct_resistant", "ci95_low", "ci95_high", "pct_resistant_ecdc", "low_n", "not_eu_eea"]
wide = wide[cols].sort_values(["bug_drug", "country_code", "year"])
wide[["tested", "resistant"]] = wide[["tested", "resistant"]].astype("Int64")
wide.to_csv(OUT, index=False, float_format="%.2f")
print(f"{len(wide)} rows written to {OUT}")
print(wide.groupby("bug_drug").size())
