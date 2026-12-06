# Data Visualization 2026/27 · Project work

Repository of my project work and of the exercises for the course *Data Visualization 2026/27*.
It gives access to my methodology, my raw data and the transformations I applied, so that every chart in the PDF can be followed back to the raw data.

> Work in progress: the structure is ready, the content is added step by step.

## Research questions
Draft, to be confirmed:
- **Q1** (primary): Do EU/EEA countries that use more antibiotics have more resistant bacteria? Hypothesis: the higher the consumption of antibiotics (ATC J01, DDD per 1 000 inhabitants per day), the higher the share of resistant isolates of *E. coli* (third-generation cephalosporins) and *K. pneumoniae* (carbapenems). Independent variable: consumption; dependent variable: % resistant isolates.
- **Q2**: How has resistance changed from 2016 to 2025 (including MRSA)?
- **Q3**: Where does Italy stand, and for which bacteria is it worse?

## Structure

| Folder | What it contains |
|---|---|
| [`raw/`](raw/) | The original data files, unchanged, as downloaded. If a source may not be redistributed: the link and the steps to download it, not the data. |
| [`transformations/`](transformations/) | Scripts, formulas and intermediate/merged files, in order, plus the cleaning log. |
| [`charts/`](charts/) | The data of each chart and the charts themselves (one data file per chart). |
| [`sources/`](sources/) | `README.md` with, for each source: who publishes it, link to the data, licence, link to the terms of use and what I checked in them. |
| [`permissions/`](permissions/) | Written permissions from authors, if a licence does not allow reuse (without the signer's personal data). |
| [`exercises/`](exercises/) | The proof of each exercise (e.g. `01-personal-statement.md`, `04-cleaning-report.pdf`). |
| [`ai-conversations/`](ai-conversations/) | Exports of (or links to) the complete conversations with generative AI tools, one file per row of Appendix A. |

## Method
1. **Collection**: EARS-Net data exported from the ECDC Surveillance Atlas as CSV text on 6 December 2026 (see `raw/README.md`). ESAC-Net consumption data (J01, total care, 2016-2025) copied from the ECDC AMC dashboard on the same day.
2. **Transformations**: the steps, in order, and the cleaning log are in `transformations/` (`01_tidy_ears_net.py`, `02_merge_consumption_resistance.py`, Python 3 + pandas; `CLEANING-LOG.md`).
3. **Charts**: exploratory charts in `charts/exploratory/` (Python 3 + matplotlib). Final charts: to do (at least two different visualization tools).

## Exercises
| # | Exercise | Mandatory / optional | Proof |
|---|---|---|---|
| 1 | Your Learning Agreement | mandatory | [`exercises/01-personal-statement.md`](exercises/01-personal-statement.md) |

## Licence
_«[Title of the work]» by [Name] is licensed under [Creative Commons licence and version]._ The licence must be compatible with the licences of the data (see `sources/`).
