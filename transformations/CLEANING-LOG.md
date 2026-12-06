# Cleaning log

## Step 1 · `01_tidy_ears_net.py` → `ears_net_tidy.csv`
Input: `raw/ecdc-ears-net-atlas-extract_2026-12-06.csv` (3,552 rows). Output: 1,184 rows, one per country × bacteria/antibiotic × year.

| What | Why |
|---|---|
| Long format → one row with `tested`, `resistant`, `pct_resistant` | One row per observation is easier to chart and check. |
| Recomputed `pct_resistant` = resistant / tested × 100 and compared with ECDC's value (`pct_resistant_ecdc`) | Check that the data are consistent. Result: 1,166 percentages compared, 0 differences above 0.01 points. |
| Added `ci95_low`, `ci95_high` (Wilson score interval, 95%) | A percentage from few isolates is uncertain: the interval shows how much (Module 3, pill M3.08, uncertainty). |
| Flag `low_n` = fewer than 30 tested isolates | 8 rows, all Iceland for *K. pneumoniae*. Excluded from the charts, kept in the file. |
| Flag `not_eu_eea` for United Kingdom (data until 2019) and Liechtenstein (2-13 isolates a year) | Excluded from the charts, kept in the file. |

## Things to remember (quality and limits)
- **France 2023 is missing** for all four bacteria/antibiotics: there is a gap in the trend lines.
- **Greece 2019**: only 190 *E. coli* isolates instead of about 1,500 in the other years. Its 2019 values are less comparable.
- **Italy 2017 → 2018**: tested isolates more than double (*E. coli* 7,077 → 16,253) probably because the national surveillance started to cover more laboratories (to check in the ECDC country notes). A change in the percentage around 2018 may come from the change in coverage, not from a change in resistance.
- Percentages are of **tested isolates** (invasive isolates, blood and cerebrospinal fluid), not of all infections; laboratories and methods differ between countries.
