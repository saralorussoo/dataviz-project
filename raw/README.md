# raw/
Original data files, **unchanged**, exactly as downloaded (name the file after the source and keep the download date).
If a source may not be redistributed, put here only the link and the steps to download it.

## Files

Each data file has a companion `.md` file with the same name: a short description of the data, the columns, the unit, the source and the changes. The CSV files themselves contain only the table, so GitHub shows them as tables and any program can open them.

### `antibiotic-resistance_ecdc-ears-net_2016-2025_downloaded-2026-12-06.csv` · antimicrobial resistance (EARS-Net)
> **Not published in this repository.** The data disclaimer of the ECDC Surveillance Atlas asks the recipient to «refrain from distributing or selling the datasets […] without the written consent of ECDC» (https://atlas.ecdc.europa.eu/public/disclaimer.htm; see `sources/README.md`). To reproduce my work, download the data with the steps below, keep only the rows listed under «What this file keeps», and save the file in this folder with this name: the scripts in `transformations/` then run as they are. The file I used has 3,552 rows.
- **Source:** ECDC, Surveillance Atlas of Infectious Diseases, https://atlas.ecdc.europa.eu/public/index.aspx
- **Retrieved:** 6 December 2026, with the help of Claude (see `ai-conversations/2026-12-06-data-collection.md`).
- **How:** Health topic *Antimicrobial resistance* → any subpopulation and indicator → *Load data* → download icon → *Export options*: All time periods, All regions, **All indicators**, format *CSV text*. The full export has 94,868 rows (13.8 MB, years 2000-2025, all bacteria and antibiotics).
- **What this file keeps:** only the rows I use, with the original columns and values:
  - bacteria × antibiotic: *E. coli* | third-generation cephalosporins; *K. pneumoniae* | carbapenems; *K. pneumoniae* | third-generation cephalosporins; *S. aureus* | meticillin (MRSA);
  - indicators: *Total tested isolates*, *R - resistant isolates*, *R - resistant isolates, percentage*;
  - years 2016-2025; all 31 countries in the export (EU/EEA + United Kingdom until 2019).
- **Differences from the export (declared, as the ECDC terms ask):** rows filtered as above; percentages rounded to 4 decimals (counts unchanged); percentages that ECDC does not show (18 rows, Iceland and Liechtenstein, 1 to 17 tested isolates) left empty. A check in `transformations/01_tidy_ears_net.py` recomputes every percentage from the counts and finds no difference above 0.01 points.
- **Full export:** not stored here yet. To store it, repeat the steps above with *CSV file* and save it in this folder as `antibiotic-resistance_ecdc-ears-net_full-export_downloaded-<date>.csv`.

### `antibiotic-consumption_ecdc-esac-net_2016-2025_downloaded-2026-12-06.csv` · antibiotic consumption (ESAC-Net)
- **Source:** ECDC, Antimicrobial consumption (AMC) dashboard, https://amc.ecdc.europa.eu/ (Power BI, since November 2026).
- **Retrieved:** 6 December 2026. Page *EU/EEA overview*, filters: start year 2016, end year 2025, metric *DDD/1 000 inhabitants/day*, sector *Total care* (community + hospital), ATC code *J01* (antibacterials for systemic use), route *All*; *View as: Data*.
- **How:** the dashboard has no download that Claude could reach, so the table «Consumption of antimicrobials from ATC Code(s): J01 … Total care sector, 2016-2025» was **copied by reading it on screen** (values with 2 decimals, as shown). Check: the sum of the 2025 values is 517.81, the dashboard's 2025 table shows a total of 517.82 (difference from rounding).
- **Differences from the dashboard:** decimal comma turned into decimal point; empty cells = no value shown for that year (total care not reported: Austria and Czechia before 2019, Germany before 2023, Cyprus 2023, Iceland 2016, Sweden 2022-2025). Liechtenstein is not in the table.
