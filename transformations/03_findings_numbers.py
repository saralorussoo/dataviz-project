"""Compute the numbers quoted in section 5 (Findings) of the project work.

Run from the repository root:  python3 transformations/03_findings_numbers.py
Needs: pandas, scipy.
Inputs: transformations/ears_net_tidy.csv (step 1), transformations/q1_consumption_resistance_2025.csv (step 2).
"""
import pandas as pd
from scipy.stats import spearmanr

q1 = pd.read_csv("transformations/q1_consumption_resistance_2025.csv")
ears = pd.read_csv("transformations/ears_net_tidy.csv")
ears = ears[~ears["not_eu_eea"]]

print("Q1 · Spearman rank correlation, consumption vs % resistant, 2025, n =", len(q1))
for col in q1.columns[2:]:
    r = spearmanr(q1["consumption_ddd"], q1[col])
    print(f"  {col}: rho = {r.statistic:.2f}, p = {r.pvalue:.4f}")
q1["consumption_rank"] = q1["consumption_ddd"].rank(ascending=False)
print(q1.sort_values("consumption_ddd", ascending=False).round(2).to_string(index=False))

print("\nQ2 · Change 2016 -> 2025, countries with data in both years")
for bug, g in ears.groupby("bug_drug"):
    wide = g.pivot(index="country", columns="year", values="pct_resistant")[[2016, 2025]].dropna()
    change = wide[2025] - wide[2016]
    print(f"  {bug}: n = {len(wide)}, median {wide[2016].median():.1f}% -> {wide[2025].median():.1f}%, "
          f"up > 1 point: {(change > 1).sum()}, down > 1 point: {(change < -1).sum()}")
    print("    largest rises:", change.nlargest(3).round(1).to_dict())
    print("    largest falls:", change.nsmallest(3).round(1).to_dict())

print("\nQ3 · Italy")
italy = ears[ears["country"] == "Italy"].pivot(index="year", columns="bug_drug", values="pct_resistant")
print(italy.round(1).to_string())
y25 = ears[ears["year"] == 2025].copy()
y25["rank"] = y25.groupby("bug_drug")["pct_resistant"].rank(ascending=False)
print(y25[y25["country"] == "Italy"][["bug_drug", "pct_resistant", "rank"]].round(1).to_string(index=False))
print("  countries per bacterium in 2025:", y25.groupby("bug_drug").size().to_dict())
