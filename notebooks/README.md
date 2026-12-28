# notebooks/
Python notebooks for Google Colab, run by Sara. Run the cells from top to bottom; each one asks for the CSV it needs.

| Notebook | What it does |
|---|---|
| `01_integration_countries.ipynb` | Q3: spatial join of the meteorites with the country borders of Natural Earth → `transformations/metbull_v9_countries.csv` |
| `02_integration_climate.ipynb` | Q1: climate class of each meteorite from the Köppen-Geiger map 1991–2020, and share of land in each climate → `transformations/metbull_v10_climate.csv`, `charts/chart_q1_fell_found_land.csv` |
| `03_integration_population.ipynb` | Q2: people within about 10 km (GHSL 2025) for Fell, Found and random points on land → `transformations/q2_fell_population.csv`, `charts/chart_q2_population_summary.csv` |
| `04_maps_python.ipynb`, `_v2`, `_v3` | The two maps (Exercise 7), three versions; `_v3` is the version after the accessibility check, final for map 2 |
| `06_map1_labels_v4.ipynb`, `07_map1_labels_v5.ipynb` | Map 1 with place labels and its main limit under the title (Exercise 10); `_v5` is the final one |
| `05_colourblind_check_maps.ipynb` | Colour-blindness simulation of the two maps (Exercise 11) |
