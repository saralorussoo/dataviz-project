# raw/
Original data files, **unchanged**, exactly as downloaded (name the file after the source and keep the download date).
If a source may not be redistributed, put here only the link and the steps to download it.

## Files

### `ecdc-ears-net-atlas-extract_2026-12-06.csv` · antimicrobial resistance (EARS-Net)
- **Source:** ECDC, Surveillance Atlas of Infectious Diseases, https://atlas.ecdc.europa.eu/public/index.aspx
- **Retrieved:** 6 December 2026, with the help of Claude (see `ai-conversations/2026-12-06-data-collection.md`).
- **How:** Health topic *Antimicrobial resistance* → any subpopulation and indicator → *Load data* → download icon → *Export options*: All time periods, All regions, **All indicators**, format *CSV text*. The full export has 94,868 rows (13.8 MB, years 2000-2025, all bacteria and antibiotics).
- **What this file keeps:** only the rows I use, with the original columns and values:
  - bacteria × antibiotic: *E. coli* | third-generation cephalosporins; *K. pneumoniae* | carbapenems; *K. pneumoniae* | third-generation cephalosporins; *S. aureus* | meticillin (MRSA);
  - indicators: *Total tested isolates*, *R - resistant isolates*, *R - resistant isolates, percentage*;
  - years 2016-2025; all 31 countries in the export (EU/EEA + United Kingdom until 2019).
- **Differences from the export (declared, as the ECDC terms ask):** rows filtered as above; percentages rounded to 4 decimals (counts unchanged); `NaN` percentages (0 tested isolates) left empty. A check in `transformations/01_tidy_ears_net.py` recomputes every percentage from the counts and finds no difference above 0.01 points.
- **Full export:** not stored here yet. To store it, repeat the steps above with *CSV file* and save it in this folder as `ecdc-ears-net-atlas-full_<date>.csv`.

### Antimicrobial consumption (ESAC-Net) · **to do**
- **Source:** ECDC, Antimicrobial consumption dashboard, https://amc.ecdc.europa.eu/ (moved to a Power BI dashboard in November 2026).
- **Needed:** consumption of antibacterials for systemic use (ATC J01), total care (community + hospital), DDD per 1 000 inhabitants per day, by country, 2016-2025.
