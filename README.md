# Data Visualization 2026/27 · Project work

Repository of my project work and of the exercises for the course *Data Visualization 2026/27*.
It gives access to my methodology, my raw data and the transformations I applied, so that every chart in the PDF can be followed back to the raw data.

> Status (28 December 2026): data, cleaning, integration, charts, exercises 1, 4, 5, 6, 7, 9, 10 and 11 and the AI conversations are in; the draft of the PDF is written. Still open: the licence of the GHSL population grid has to be confirmed on the official page (see [`sources/`](sources/)).

## Topic and research questions
**Meteorites on Earth: where they fall, and where we find them.**
Main source: the Meteoritical Bulletin Database of The Meteoritical Society (one row per meteorite), integrated with country borders, a climate map and a population grid (see [`sources/`](sources/)).

- **Q1** Are meteorites found where they fall, or where they are easy to find? (meteorites × Köppen-Geiger climate map; Fell vs Found)
- **Q2** Are the meteorites seen falling close to where people live? (meteorites × GHSL population grid; Fell vs Found vs random points on land)
- **Q3** Does the country written in a record match the country of its coordinates? (meteorites × Natural Earth country borders: a check of the quality of the data)

## Structure

| Folder | What it contains |
|---|---|
| [`raw/`](raw/) | The original data files, unchanged, as downloaded. If a source may not be redistributed: the link and the steps to download it, not the data. |
| [`transformations/`](transformations/) | Intermediate and integrated files, in order (the cleaning log is with Exercise 4). |
| [`notebooks/`](notebooks/) | Python notebooks (Google Colab) for the integrations, the maps and the colour-blindness check. |
| [`charts/`](charts/) | The data of each chart and the charts themselves (one data file per chart). |
| [`sources/`](sources/) | `README.md` with, for each source: who publishes it, link to the data, licence, link to the terms of use and what I checked in them. |
| [`permissions/`](permissions/) | Written permissions from authors, if a licence does not allow reuse (without the signer's personal data). |
| [`exercises/`](exercises/) | The proof of each exercise (e.g. `01-personal-statement.md`, `04-cleaning-report.pdf`). |
| [`ai-conversations/`](ai-conversations/) | Exports of (or links to) the complete conversations with generative AI tools, one file per row of Appendix A. |

## Method
1. **Collect**: two CSV exports of the whole Meteoritical Bulletin Database and one of the observed falls (`raw/`), with written permission of the editor (`permissions/`).
2. **Clean** in Google Sheets, step by step, without deleting rows: new columns for year, Fell/Found, coordinate status, written country, records to include (Exercise 4).
3. **Integrate** in Python on Google Colab (`notebooks/`): spatial join with country borders (Q3), climate class at each point (Q1), people within about 10 km (Q2), with counts of matched and unmatched records.
4. **Visualize** with two tools, Datawrapper and Python, after paper sketches (Exercise 7), then check accessibility (Exercise 11). Final charts in `charts/`.

## Exercises
| # | Exercise | Mandatory / optional | Proof |
|---|---|---|---|
| 1 | Your Learning Agreement | mandatory | [`exercises/01-personal-statement.md`](exercises/01-personal-statement.md) |
| 4 | Quality assessment and cleaning of your data | mandatory | [`exercises/04-cleaning/04-cleaning-report.md`](exercises/04-cleaning/04-cleaning-report.md) |
| 5 | How the publishers of your data judge its quality | optional | [`exercises/05-publishers-quality/05-quality-comparison-report.pdf`](exercises/05-publishers-quality/05-quality-comparison-report.pdf) |
| 6 | Merge different datasets | optional | [`exercises/06-merge/06-merge-log.md`](exercises/06-merge/06-merge-log.md) |
| 7 | Tests with several tools and libraries | mandatory | [`exercises/07-tests/07-log-of-tests.md`](exercises/07-tests/07-log-of-tests.md) |
| 9 | An alternative output | optional | [`exercises/09-alternative-output/09-note.md`](exercises/09-alternative-output/09-note.md) ([article on a web page](https://saralorussoo.github.io/dataviz-project/exercises/09-alternative-output/)) |
| 10 | A communication plan | optional | [`exercises/10-communication-plan/10-communication-plan.md`](exercises/10-communication-plan/10-communication-plan.md) |
| 11 | Accessibility check | mandatory | [`exercises/11-accessibility/11-accessibility-report.md`](exercises/11-accessibility/11-accessibility-report.md) |

## Licence
«Meteorites are found where they are easy to find» by Sara Lo Russo is licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): you may share and adapt it, with credit, but not for commercial purposes.

This licence covers my own work in this repository: texts, charts, notebooks and the files I made (`transformations/`, `charts/`, `exercises/`). **The source data keep their own terms** (see [`sources/README.md`](sources/README.md)): the Meteoritical Bulletin Database files in `raw/` are published with the written permission of its editor (credit: The Meteoritical Society, date of extraction, https://www.lpi.usra.edu/meteor/metbull.php); Natural Earth is public domain; the GHSL population grid is CC BY 4.0 (to be confirmed on the official page, see `sources/`); the Köppen-Geiger map of Beck et al. (2023) is used under the stricter, non-commercial reading of its licence.
