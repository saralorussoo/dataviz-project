# Cleaning log

The cleaning report of Exercise 4 (plan, log in the course format, before and after, limits) is in `exercises/04-cleaning-report.md`; this file is the working log of 6 December.

## Step 1 · `01_tidy_ears_net.py` → `ears_net_tidy.csv`
Note: the input and the output of this step are not published in the repository (ECDC Atlas terms, see `sources/README.md`); running the script on the downloaded file creates the output again.
Input: `raw/antibiotic-resistance_ecdc-ears-net_2016-2025_downloaded-2026-12-06.csv` (3,552 rows). Output: 1,184 rows, one per country × bacteria/antibiotic × year.

| What | Why |
|---|---|
| Long format → one row with `tested`, `resistant`, `pct_resistant` | One row per observation is easier to chart and check. |
| Recomputed `pct_resistant` = resistant / tested × 100 and compared with ECDC's value (`pct_resistant_ecdc`) | Check that the data are consistent. Result: 1,166 percentages compared, 0 differences above 0.01 points. |
| Added `ci95_low`, `ci95_high` (Wilson score interval, 95%) | A percentage from few isolates is uncertain: the interval shows how much (Module 3, pill M3.08, uncertainty). |
| Flag `low_n` = fewer than 30 tested isolates | 22 rows: Iceland 8 (*K. pneumoniae*) and Liechtenstein 14. Excluded from the charts, kept in the file. |
| Flag `not_eu_eea` for United Kingdom (data until 2019) and Liechtenstein (2-13 isolates a year) | Excluded from the charts, kept in the file. |

## Step 2 · `02_merge_consumption_resistance.py` → `q1_consumption_resistance_2025.csv`
Join of consumption (ESAC-Net, J01, total care, DDD per 1 000 inhabitants per day) and resistance (step 1), year 2025. Key: country name (same English names in both ECDC sources).

| What | Why |
|---|---|
| Removed the row «EU/EEA median» from the consumption table | It is not a country. |
| Outer join, then kept the countries in both sources | 28 matched; 1 only in EARS-Net: Sweden (no consumption data for 2025). United Kingdom and Liechtenstein were already excluded in step 1. |
| Spearman correlation (Pearson on ranks) and Pearson correlation, printed by the script | A first, exploratory measure of association. E. coli / 3rd-gen. cephalosporins ρ = 0.63; K. pneumoniae / carbapenems ρ = 0.48; K. pneumoniae / 3rd-gen. cephalosporins ρ = 0.65; MRSA ρ = 0.65. |

## Things to remember (quality and limits)
- **France 2023 is missing** for all four bacteria/antibiotics: there is a gap in the trend lines.
- **Greece 2019**: only 190 *E. coli* isolates instead of about 1,500 in the other years. Its 2019 values are less comparable.
- **Italy 2017 → 2018**: tested isolates more than double (*E. coli* 7,077 → 16,253) probably because the national surveillance started to cover more laboratories (to check in the ECDC country notes). A change in the percentage around 2018 may come from the change in coverage, not from a change in resistance.
- Percentages are of **tested isolates** (invasive isolates, blood and cerebrospinal fluid), not of all infections; laboratories and methods differ between countries.
- Consumption is **total** antibiotic use (J01) in the whole country, while resistance is measured on hospital isolates; comparing national averages does not say anything about individual patients (ecological fallacy). Correlation is not causation.
