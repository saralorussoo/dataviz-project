# Exploratory charts

Quick prototypes for me, to explore the data (Module 3, pill M3.01): **not** the charts of the PDF. Titles describe what is shown; they do not state a result yet.

| File | Question | What it shows |
|---|---|---|
| `q2-trends-2016-2025.png` | Q2 | % resistant isolates 2016-2025, one line per EU/EEA country, Italy highlighted, four bacteria/antibiotics |
| `q2-slope-kpneumoniae-carbapenems.png` | Q2 | *K. pneumoniae* resistant to carbapenems, 2016 vs 2025 (slope chart) |
| `q3-italy-2025.png` | Q3 | 2025, countries sorted by % resistant, with 95% confidence intervals, Italy highlighted |

Data: `transformations/ears_net_tidy.csv`. Tool: Python 3 with pandas and matplotlib (`make_exploratory_charts.py`; run it from the repository root).
Q1 (consumption vs resistance) needs the ESAC-Net data, which are not downloaded yet.
