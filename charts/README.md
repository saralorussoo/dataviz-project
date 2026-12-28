# charts/
The four final charts, made with **two tools**: Datawrapper and Python (geopandas + matplotlib). All tests, including the dropped ones, are in [`exercises/07-tests/`](../exercises/07-tests/).

The numbers in the file names follow the order in which the charts were made; the PDF shows them in the order of the story. The report of Exercise 11 uses the numbers of the file names.

| Number in the PDF | Chart | Tool | Data |
|---|---|---|---|
| Chart 2 | `chart1_q1-climates_datawrapper.png` — Found meteorites pile up in deserts and ice | Datawrapper (free plan) | `chart_q1_fell_found_land.csv` («Fell» is shown as «Seen falling», «Found» as «Found later») |
| Chart 3 | `chart2_q2-people-within-10km_datawrapper.png` — Meteorites seen falling land near people | Datawrapper (free plan) | `chart_q2_population_summary.csv` (middle class = 100 minus the other two; same new names) |
| Chart 1 | `chart3_map-fell-found_python.png` — Meteorites are found in deserts and ice, but seen falling where people live | Python, `notebooks/07_map1_labels_v5.ipynb` | `transformations/metbull_v10_climate.csv` |
| Chart 4 | `chart4_map-country-mismatch_python.png` — 99.8% of meteorites lie in the country written in their record | Python, `notebooks/04_maps_python_v3.ipynb` | `transformations/metbull_v9_countries.csv` |

Colours, contrast and alternative texts: [`exercises/11-accessibility/11-accessibility-report.md`](../exercises/11-accessibility/11-accessibility-report.md).
