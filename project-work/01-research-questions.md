# 1 · Research questions

Draft text for slide 6 of the template (section 1). Status: **draft, to be confirmed**.

## Primary research question

**Q1** · Do EU/EEA countries that use more antibiotics have a higher share of antibiotic-resistant bacteria?

- **Hypothesis** (testable, Module 3, pill M3.03): in 2025, the higher a country's consumption of antibiotics, the higher its share of resistant isolates.
- **How it can be refuted**: if the countries that use more antibiotics do not show higher shares of resistant isolates (rank correlation, Spearman ρ, close to zero or negative), the hypothesis is rejected. A positive ρ corroborates it, but does not show cause and effect.
- **Unit**: the country (28 EU/EEA countries with both measures in 2025; Sweden has no consumption data for 2023-2025).

## Secondary questions

**Q2** · How has the share of resistant bacteria changed in the EU/EEA from 2016 to 2025: which resistances are falling and which are rising?

**Q3** · Where does Italy stand among EU/EEA countries in 2025, and has it improved since 2016?

## Variables

| Variable | Role | Measure | Type | Level of measurement |
|---|---|---|---|---|
| Antibiotic consumption | independent (predictor), Q1 | antibacterials for systemic use (ATC J01), community and hospital sector, defined daily doses (DDD) per 1 000 inhabitants per day, ECDC ESAC-Net | continuous | ratio |
| Share of resistant isolates | dependent (outcome), Q1-Q3 | % of tested invasive isolates (blood, cerebrospinal fluid) that are resistant, ECDC EARS-Net | continuous (a share of counts) | ratio |
| Bacterium and antibiotic | grouping | *E. coli* and *K. pneumoniae* resistant to 3rd-generation cephalosporins, *K. pneumoniae* resistant to carbapenems, *S. aureus* resistant to meticillin (MRSA) | — | nominal |
| Country | unit of analysis | 29 EU/EEA countries in EARS-Net | — | nominal |
| Year | time, Q2-Q3 | 2016-2025 | discrete | interval |

## Context and audience

Bacteria that resist antibiotics cause about 35 000 deaths a year in the EU/EEA, according to ECDC, and Italy is among the countries most affected.
Consumption of antibiotics is the factor that each of us, and each health system, can change most directly.
Audience: Italian readers who are not specialists, who want to know whether "using fewer antibiotics" matters and how Italy compares with the rest of Europe.

## How this differs from other uses of the same data

ECDC publishes these two datasets separately. This project crosses them (consumption × resistance, country by country), follows four resistances over ten years, and focuses on Italy.

## Which chart answers which question (to be completed in section 6)

| Question | Exploratory chart (first draft) |
|---|---|
| Q1 | `charts/exploratory/q1-consumption-vs-resistance-2025.png` |
| Q2 | `charts/exploratory/q2-trends-2016-2025.png`, `charts/exploratory/q2-slope-kpneumoniae-carbapenems.png` |
| Q3 | `charts/exploratory/q3-italy-2025.png` |

Source of the 35 000 figure: ECDC, *35 000 annual deaths from antimicrobial resistance in the EU/EEA*, 17 November 2022, https://www.ecdc.europa.eu/en/news-events/eaad-2022-launch
