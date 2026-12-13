# Exercise 4 · Cleaning report

Sara Lo Russo · Data Visualization 2026/27 · Status: **draft** (13 December 2026)

> **To do before this report is final (Sara)** — delete this box when done.
> 1. Do the spot check in section 5.2 and fill in its table.
> 2. Download again the full export of the ECDC Atlas (section 2, step E0) and keep it outside the repository.
> 3. Read the whole report again: it must describe what was really done, in my own words where I give a judgement.

**My question (Q1):** do EU/EEA countries that use more antibiotics have a higher share of antibiotic-resistant bacteria? Secondary questions: trends 2016-2025 (Q2) and Italy in 2025 (Q3). See `project-work/01-research-questions.md`.

**My data:**
- **EARS-Net (resistance)**, ECDC Surveillance Atlas, exported 6 December 2026: 3,552 rows, 9 columns, long format (one row per country × bacterium|antibiotic × indicator × year). Not published in this repository (licence: see `raw/README.md`).
- **ESAC-Net (consumption)**, ECDC Antimicrobial consumption dashboard, copied 6 December 2026: 30 rows (29 countries + the EU/EEA median), 11 columns (country + one column per year 2016-2025), DDD per 1 000 inhabitants per day, ATC J01, total care.

**Tool:** Python 3 with pandas. Every step is a script in `transformations/`, run from the repository root; the numbers of this report come from these scripts.

**How this report was made (honestly).** The first cleaning was done on 6 December 2026, together with the download, before I had the instructions of this exercise; the steps were written in `transformations/CLEANING-LOG.md`. On 13 December I wrote the cleaning plan below in the format of the exercise, based on a new inspection of the raw files (`00_inspect_raw.py`), added an explicit duplicates check to the scripts, and ran all the scripts again: their outputs are identical, byte by byte, to those of 6 December.

## 1. Cleaning plan

**What I looked at.** I opened both raw files without changing them and ran `transformations/00_inspect_raw.py`, which lists, for each column, the distinct values, the empty cells, the duplicates and the country-years that are missing. I also checked entire rows by hand against the source (section 5.2). The data fit my question: both sources are ECDC, cover the same countries and years and use the same country names; resistance has the counts behind each percentage, so I can recompute and check it. Two things do not fit perfectly: consumption is for the whole population while resistance is measured on hospital isolates, and some country-years are missing in one of the two sources (section 4).

| # | Checklist item | Problem found | Task | Priority |
|---|---|---|---|---|
| 1 | Structure | EARS-Net: the three measures (tested isolates, resistant isolates, % resistant) are stacked in one column (`NumValue`), with `Indicator` saying which is which: one observation is spread over 3 rows. ESAC-Net: one column per year (wide). The full Atlas export has 94,868 rows with all bacteria, antibiotics and years 2000-2025. | Keep only the rows of my question. Pivot EARS-Net to one row per country × bacterium|antibiotic × year, with one column per measure. ESAC-Net: keep the wide table, take one year when I join. | 1 |
| 2 | Type and format | ESAC-Net: the dashboard shows numbers with a decimal comma (`19,81`), which a CSV reader takes as text or as two fields. EARS-Net: `Time` and `NumValue` are read as numbers; `TxtValue` is empty in all 3,552 rows. No spaces at the start or end of text cells. | Turn the decimal comma into a decimal point when copying. Check that every value is read as a number. | 1 |
| 3 | Measurement conventions | EARS-Net mixes two units in one column (`N` = number of isolates, `%` = percentage). The percentage could be computed by ECDC in a different way from what I think. ESAC-Net: DDD per 1 000 inhabitants per day, total care (community + hospital). EARS-Net uses `EL` for Greece and `UK` for the United Kingdom, not the ISO codes `GR` and `GB`. | Separate the measures by unit. Recompute % = resistant / tested × 100 and compare it with ECDC's value. Join the two sources by country **name**, not code. | 2 |
| 4 | NULL values | EARS-Net: 18 empty `NumValue`, all of them the **percentage** (Iceland 4, Liechtenstein 14) in rows where tested isolates are 1 to 17: ECDC does not show a percentage from so few isolates. 56 country × bacterium|antibiotic × year combinations have no row at all (Liechtenstein 26, United Kingdom 24, France 4 = all of 2023, Iceland 2). ESAC-Net: 19 empty cells (Austria and Czechia 2016-2018, Germany 2016-2022, Cyprus 2023, Iceland 2016, Sweden 2022-2025). | Do not fill any missing value. Keep the empty cells empty, flag the percentages based on few isolates, and write the gaps in the limits. Check the reason for the gaps in the ECDC notes (Exercise 5). | 2, check the source |
| 5 | Multiple values in one cell | `Population` holds two values: bacterium and antibiotic, separated by `|` (e.g. «Escherichia coli\|Third-generation cephalosporins»). | Replace it with one short label per pair (4 pairs, one map in `01_tidy_ears_net.py`). I always use the pair together, so I do not split it into two columns. | 3 |
| 6 | Spelling and wording | Labels are long and in two styles (genus in full, antibiotic class capitalised); «Meticillin» is ECDC's spelling. Country names: I compared the two lists. | Short labels for the charts (e.g. «E. coli - 3rd-gen. cephalosporins»), keeping ECDC's words. Check that the country names are written the same way in both sources. | 3 |
| 7 | Disambiguation | ESAC-Net's first row, «EU/EEA median», is not a country. United Kingdom (data until 2019, not EU/EEA after Brexit) and Liechtenstein (EEA, 2 to 13 isolates a year) are in EARS-Net but not in ESAC-Net. | Remove «EU/EEA median» before the join. Keep UK and Liechtenstein in the file with a flag, and leave them out of the charts. | 2 |
| 8 | Duplicates (last) | None expected: one value per country, bacterium|antibiotic, indicator and year. But the pivot keeps the *first* value it finds, so a duplicate would be hidden silently. | Check identical rows and duplicated keys in both files; make the scripts stop if a duplicate appears. | Last |

## 2. Cleaning log

The original files are kept untouched in `raw/` (the EARS-Net one only on my computer, see `raw/README.md`). Each version below is a file, or can be rebuilt exactly from the previous one by running the script named in the step.

**EARS-Net (resistance)**

| Step | What changed | Rows or cells affected | File version (before → after) |
|---|---|---|---|
| E0 | Full Atlas export filtered to my question: 4 bacterium|antibiotic pairs, 3 indicators, years 2016-2025, all 31 countries; percentages rounded to 4 decimals (counts unchanged). Done with Claude on 6 December (section 5). | 94,868 → 3,552 rows | v1 `full export` (**not kept**, see note) → v2 `raw/antibiotic-resistance_ecdc-ears-net_2016-2025_downloaded-2026-12-06.csv` |
| E1 | Duplicates check before reshaping: 0 identical rows, 0 duplicated keys (country, pair, indicator, year). Nothing changed. | 0 | v2 (checked) |
| E2 | Structure: 3 rows per observation → 1 row with columns `tested`, `resistant`, `pct_resistant_ecdc`. `Population` → short label `bug_drug` (4 values); `RegionCode`/`RegionName` → `country_code`/`country`; `HealthTopic`, `Unit`, `TxtValue` dropped (one value or empty). | 3,552 → 1,184 rows | v2 → v3 `transformations/ears_net_tidy.csv` (not published, rebuilt by `01_tidy_ears_net.py`) |
| E3 | New column `pct_resistant` = resistant / tested × 100, compared with ECDC's: 1,166 values compared, maximum difference below 0.01 points. In the 18 rows where ECDC shows no percentage, `pct_resistant` is computed but `pct_resistant_ecdc` stays empty. | 1,184 cells added | v3 |
| E4 | New columns `ci95_low`, `ci95_high` (Wilson 95% interval). | 1,184 × 2 cells added | v3 |
| E5 | Flags, no row removed: `low_n` = fewer than 30 tested isolates (22 rows: Iceland 8, Liechtenstein 14); `not_eu_eea` = United Kingdom and Liechtenstein (30 rows). Rows without either flag, used in the charts: 1,146. | 22 + 30 rows flagged (overlap 14) | v3 |

**ESAC-Net (consumption)**

| Step | What changed | Rows or cells affected | File version (before → after) |
|---|---|---|---|
| C0 | Table copied from the dashboard («View as: Data»); decimal comma → decimal point; cells with no value left empty. Check: sum of the 2025 values 517.81 vs dashboard total 517.82 (rounding). | 30 rows × 10 years = 300 cells (281 with a value, 19 empty) | v1 dashboard table (on screen) → v2 `raw/antibiotic-consumption_ecdc-esac-net_2016-2025_downloaded-2026-12-06.csv` |
| C1 | Duplicates check: 0 duplicated country names. Nothing changed. | 0 | v2 (checked) |
| C2 | Row «EU/EEA median» removed (not a country); only the 2025 column kept, empty cells dropped (Sweden). | 30 → 28 rows | v2 → (in memory, inside `02_merge_consumption_resistance.py`) |

**Join (Q1)**

| Step | What changed | Rows or cells affected | File version (before → after) |
|---|---|---|---|
| J1 | Outer join of consumption 2025 and resistance 2025 (rows without flags), key = country name. 28 countries in both; 1 only in EARS-Net (Sweden, no consumption for 2025); 0 only in ESAC-Net. Countries kept: the 28 in both. | 29 → 28 countries | → v1 `transformations/q1_consumption_resistance_2025.csv` |

*Note on v1 of EARS-Net.* The full export was filtered on 6 December and not saved, so the original file of this source is not kept, against the rule of this exercise. To fix it, I download the export again with the steps in `raw/README.md` and keep it on my computer as `antibiotic-resistance_ecdc-ears-net_full-export_downloaded-<date>.csv` (not in the repository, for the licence). Because ECDC updates the Atlas, the new export may differ slightly from the one of 6 December.

## 3. Before and after

**Files in my repository.** Raw: `raw/` (consumption CSV; resistance: steps to download it). Scripts, in order: `transformations/00_inspect_raw.py` (look), `01_tidy_ears_net.py` (E1-E5), `02_merge_consumption_resistance.py` (C1-C2, J1). Clean files: `transformations/ears_net_tidy.csv` (rebuilt by the script, not published) and `transformations/q1_consumption_resistance_2025.csv`. Older log: `transformations/CLEANING-LOG.md`.

| | Before | After |
|---|---|---|
| EARS-Net rows | 94,868 (full export) → 3,552 (my extract) | 1,184 (one per country × pair × year) |
| Rows usable in the charts | — | 1,146 (22 with few isolates and 30 not EU/EEA are flagged, still in the file) |
| Percentages that can be checked against the counts | 0 (only ECDC's value) | 1,166, all within 0.01 points |
| Empty percentages | 18 | 18 in ECDC's column (kept empty); computed in mine, but all 18 rows are flagged and stay out of the charts |
| Countries in the consumption table | 30 rows (29 countries + EU/EEA median) | 28 countries with a 2025 value |
| Countries in the Q1 chart | — | 28 |

**What changed in the charts.** Without the flags, the trend and ranking charts (`charts/exploratory/q2-trends-2016-2025.png`, `q3-italy-2025.png`) would show values from tiny samples as if they were as reliable as the others: Liechtenstein MRSA at 20% in 2022 and 2024 (1 resistant isolate out of 5), Iceland *K. pneumoniae* resistant to carbapenems at 0% in 2016 and 2018 (1 isolate tested). After cleaning these points are out, and in `q3-italy-2025.png` each percentage has its 95% interval. The Q1 chart (`q1-consumption-vs-resistance-2025.png`) has 28 dots, one per country with both measures. Still to fix: in `q2-trends-2016-2025.png` the line of France goes straight from 2022 to 2024, hiding that 2023 is missing; the final chart must show the gap.

## 4. Limits of the data

- **Hospital isolates, not infections.** EARS-Net counts invasive isolates (blood, cerebrospinal fluid) sent to the laboratories that take part in the surveillance. The share of resistant isolates is not the share of resistant infections in the population, and the laboratories, their coverage and their methods differ between countries.
- **Two different populations.** Consumption is for the whole country (community + hospital); resistance comes from hospital patients. Comparing national averages says nothing about individual patients (ecological fallacy), and a correlation is not a cause.
- **Changes of method and coverage.** Italy: tested isolates more than double between 2017 and 2018 (*E. coli* 7,077 → 16,253), probably because more laboratories joined; a change in the percentage around 2018 may come from this. Greece 2019: only 190 *E. coli* isolates instead of about 1,500. I check these in the ECDC country notes (Exercise 5).
- **Missing data.** France 2023 (all four pairs); United Kingdom after 2019; Liechtenstein for most years and with 2 to 13 isolates when present; Iceland *K. pneumoniae* in some years. Consumption: Austria and Czechia before 2019, Germany before 2023, Cyprus 2023, Iceland 2016, Sweden 2022-2025; Liechtenstein never. So Q1 has 28 countries, not 30.
- **Hand-copied consumption.** The ESAC-Net values were read on screen (2 decimals) and typed into the CSV: a typing error is possible. The check on the 2025 total limits it, but does not exclude two errors that cancel out.
- **Small numbers.** Below 30 tested isolates a percentage moves a lot with a single isolate: these rows are flagged, not removed. Malta, Cyprus, Iceland and Luxembourg have few isolates also in the other years: their intervals are wide.
- **The Atlas changes.** ECDC updates the data; numbers downloaded on another day may differ.
- **What is missing.** Consumption by sector (community vs hospital) and by antibiotic class, which would match each resistance better; population and number of hospitals per country.

## 5. Use of AI in this exercise

### 5.1 What Claude did

I used Claude (Anthropic, Claude Code) for this exercise. Under the Learning Agreement:
- **Restricted:** on 6 December Claude downloaded the EARS-Net export from the Atlas and filtered it (step E0), and wrote and ran the cleaning scripts (steps E1-E5, C2, J1). On 13 December it inspected the raw files again (`00_inspect_raw.py`) and drafted this report. I chose to use AI because the Atlas export is large (94,868 rows) and the steps had to be repeatable from my repository.
- **Criteria I set and checked** (all in the scripts, so every change can be repeated and is listed in section 2): keep only 4 pairs, 3 indicators, 2016-2025; never fill a missing value; never remove a row from the tidy file, only flag it; threshold 30 tested isolates; join by country name.
- **Data given to the AI:** the ECDC data are public; Claude worked on them in its own environment, and the EARS-Net files are not published in the repository.
- Conversations: `ai-conversations/2026-12-06-data-collection.md` and the conversation of 13 December (to add). They are declared in Appendix A of my project work.

### 5.2 My spot check

> **To fill in (Sara).** Open the ECDC Atlas, find each row below and write the value you see. 10 rows, picked at random (pandas, `random_state=4`) among the 1,146 usable rows of `ears_net_tidy.csv`.

| Country | Bacterium and antibiotic | Year | Tested (file) | Resistant (file) | % (file) | % in the Atlas | Same? |
|---|---|---|---|---|---|---|---|
| Austria | K. pneumoniae - carbapenems | 2025 | 1,651 | 15 | 0.91 | | |
| Norway | E. coli - 3rd-gen. cephalosporins | 2018 | 3,879 | 262 | 6.75 | | |
| Sweden | E. coli - 3rd-gen. cephalosporins | 2022 | 10,563 | 793 | 7.51 | | |
| Iceland | E. coli - 3rd-gen. cephalosporins | 2021 | 278 | 29 | 10.43 | | |
| Poland | K. pneumoniae - 3rd-gen. cephalosporins | 2021 | 1,432 | 1,002 | 69.97 | | |
| Czechia | K. pneumoniae - carbapenems | 2020 | 1,232 | 6 | 0.49 | | |
| Spain | E. coli - 3rd-gen. cephalosporins | 2024 | 10,427 | 1,755 | 16.83 | | |
| Cyprus | K. pneumoniae - 3rd-gen. cephalosporins | 2022 | 199 | 127 | 63.82 | | |
| Cyprus | K. pneumoniae - carbapenems | 2021 | 141 | 37 | 26.24 | | |
| Bulgaria | K. pneumoniae - carbapenems | 2024 | 466 | 315 | 67.60 | | |

Result: [x of 10 rows match the Atlas; differences and their reason]. I also checked [n] values of the consumption table against the dashboard: [result].
