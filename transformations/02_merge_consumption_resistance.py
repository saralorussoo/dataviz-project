"""Step 2 · Join antibiotic consumption (ESAC-Net) and resistance (EARS-Net), year 2025.

Input : raw/antibiotic-consumption_ecdc-esac-net_2016-2025_downloaded-2026-12-06.csv  (DDD per 1 000 inhabitants per day, ATC J01, total care)
        transformations/ears_net_tidy.csv                (from step 1)
Output: transformations/q1_consumption_resistance_2025.csv
Key   : country name (the two ECDC sources use the same English names).
Run from the repository root:  python transformations/02_merge_consumption_resistance.py
"""
import pandas as pd

YEAR = 2025
cons = pd.read_csv("raw/antibiotic-consumption_ecdc-esac-net_2016-2025_downloaded-2026-12-06.csv")
assert not cons.country.duplicated().any(), "a country appears twice in the consumption table"
cons = cons[cons.country != "EU/EEA median"][["country", str(YEAR)]]
cons = cons.rename(columns={str(YEAR): "consumption_ddd"}).dropna()

res = pd.read_csv("transformations/ears_net_tidy.csv")
res = res[(res.year == YEAR) & (~res.not_eu_eea) & (~res.low_n)]
res = res.pivot(index="country", columns="bug_drug", values="pct_resistant").reset_index()

merged = cons.merge(res, on="country", how="outer", indicator=True)
print(merged["_merge"].value_counts().to_string())
print("Only in one source:", merged.loc[merged._merge != "both", "country"].tolist())
merged = merged[merged._merge == "both"].drop(columns="_merge")
merged.to_csv("transformations/q1_consumption_resistance_2025.csv", index=False, float_format="%.2f")

print(f"\n{len(merged)} countries in both sources, {YEAR}")
for col in merged.columns[2:]:
    rho = merged["consumption_ddd"].rank().corr(merged[col].rank())  # Spearman = Pearson on ranks
    r = merged["consumption_ddd"].corr(merged[col])
    print(f"{col:42s} Spearman rho = {rho:.2f}   Pearson r = {r:.2f}")
