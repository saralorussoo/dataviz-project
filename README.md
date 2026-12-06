# Data Visualization 2026/27 · Project work

Repository of my project work and of the exercises for the course *Data Visualization 2026/27*.
It gives access to my methodology, my raw data and the transformations I applied, so that every chart in the PDF can be followed back to the raw data.

> Work in progress: the structure is ready, the content is added step by step.

## Research questions
Draft, to be confirmed (full text, variables and audience: [`project-work/01-research-questions.md`](project-work/01-research-questions.md)):
- **Q1** (primary): Do EU/EEA countries that use more antibiotics have a higher share of antibiotic-resistant bacteria? Hypothesis: in 2025, the higher a country's antibiotic consumption (independent variable), the higher its share of resistant isolates (dependent variable).
- **Q2**: How has the share of resistant bacteria changed in the EU/EEA from 2016 to 2025: which resistances are falling and which are rising?
- **Q3**: Where does Italy stand among EU/EEA countries in 2025, and has it improved since 2016?

## Structure

| Folder | What it contains |
|---|---|
| [`raw/`](raw/) | The original data files, unchanged, as downloaded. If a source may not be redistributed: the link and the steps to download it, not the data. |
| [`transformations/`](transformations/) | Scripts, formulas and intermediate/merged files, in order, plus the cleaning log. |
| [`charts/`](charts/) | The data of each chart and the charts themselves (one data file per chart). |
| [`sources/`](sources/) | `README.md` with, for each source: who publishes it, link to the data, licence, link to the terms of use and what I checked in them. |
| [`permissions/`](permissions/) | Written permissions from authors, if a licence does not allow reuse (without the signer's personal data). |
| [`project-work/`](project-work/) | The text of each section of the project work PDF, in draft. |
| [`exercises/`](exercises/) | The proof of each exercise (e.g. `01-personal-statement.md`, `04-cleaning-report.pdf`). |
| [`ai-conversations/`](ai-conversations/) | Exports of (or links to) the complete conversations with generative AI tools, one file per row of Appendix A. |

## Method
1. **Collection**: EARS-Net data exported from the ECDC Surveillance Atlas as CSV text on 6 December 2026 (see `raw/README.md`). ESAC-Net consumption data (J01, total care, 2016-2025) copied from the ECDC AMC dashboard on the same day.
2. **Transformations**: the steps, in order, and the cleaning log are in `transformations/` (`01_tidy_ears_net.py`, `02_merge_consumption_resistance.py`, `03_findings_numbers.py` for the numbers of section 5, Python 3 + pandas; `CLEANING-LOG.md`).
3. **Charts**: exploratory charts in `charts/exploratory/` (Python 3 + matplotlib). Final charts: to do (at least two different visualization tools).

## Exercises
| # | Exercise | Mandatory / optional | Proof |
|---|---|---|---|
| 1 | Your Learning Agreement | mandatory | [`exercises/01-personal-statement.md`](exercises/01-personal-statement.md) |

## Licence
_«[Title of the work]» by [Name] is licensed under [Creative Commons licence and version]._ The licence must be compatible with the licences of the data (see `sources/`).
