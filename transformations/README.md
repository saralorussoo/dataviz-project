# transformations/
Intermediate files, in the order they were made. The full cleaning log is in [`exercises/04-cleaning/cleaning-log.md`](../exercises/04-cleaning/cleaning-log.md).

| File | Made by | What it contains |
|---|---|---|
| (v2 → v7) | Sara, in Google Sheets (steps 1–7 of the cleaning log) | intermediate versions in Google Sheets, not exported |
| `metbull_v8.csv` | Sara, Google Sheets (step 8), exported as CSV | 85,772 records: all original columns + 7 new ones (`year_clean`, `year_approx`, `fall_clean`, `coord_status`, `country_written`, `country_status`, `include`). Nothing deleted. |
| `metbull_v9_countries.csv` | [`notebooks/01_integration_countries.ipynb`](../notebooks/01_integration_countries.ipynb) | 52,453 records usable for Q3 + the country of the coordinates (Natural Earth) and the result of the comparison (`q3_class`) |
| `metbull_v10_climate.csv` | [`notebooks/02_integration_climate.ipynb`](../notebooks/02_integration_climate.ipynb) | 52,458 records with usable coordinates + Köppen-Geiger climate class and group (Beck et al. 2023) |
| `q2_fell_population.csv` | [`notebooks/03_integration_population.ipynb`](../notebooks/03_integration_population.ipynb) | 1,273 observed falls + people living within about 10 km (GHSL 2025) |

The notebooks run on Google Colab: Claude wrote the commented code, Sara ran it and checked the counts (see Appendix A of the PDF).
