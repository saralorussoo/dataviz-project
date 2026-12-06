# 5 · Findings

Draft text for slide 10 of the template (section 5). Status: **draft, to be confirmed**.
Every number comes from `transformations/03_findings_numbers.py` (run it from the repository root). Percentages are shares of tested invasive isolates (ECDC EARS-Net); consumption is in DDD per 1 000 inhabitants per day (ECDC ESAC-Net, ATC J01, community and hospital).

## Q1 · Consumption and resistance, 2025

**Finding 1** · In 2025 the countries that use more antibiotics also have more resistant bacteria, for all four bacteria. Spearman ρ: 0.63 for *E. coli* (3rd-generation cephalosporins), 0.65 for *K. pneumoniae* (3rd-generation cephalosporins), 0.65 for MRSA, 0.48 for *K. pneumoniae* resistant to carbapenems (28 countries, p < 0.01 for all four). The hypothesis of Q1 is not rejected.
Answers: Q1 · From: Spearman rank correlation, consumption vs % resistant, 2025

**Finding 2** · The gap between the extremes is wide. The Netherlands uses the fewest antibiotics (9.4 DDD) and has 2.2% MRSA; Greece uses the most (31.1 DDD, more than three times as much) and has 38.6% MRSA and 62.1% of *K. pneumoniae* resistant to carbapenems.
Answers: Q1 · From: the 2025 table of consumption and resistance

**Finding 3** · There are exceptions. France, Ireland and Spain use a lot of antibiotics (22-23 DDD, among the 8 highest of 28) but have few *K. pneumoniae* resistant to carbapenems (1.3%, 0.2%, 5.1%). Hungary uses fewer (14.6 DDD) but has 45.1% of *K. pneumoniae* resistant to 3rd-generation cephalosporins. Consumption is not the only factor: what it may mean is that hospital hygiene and infection control also count.
Answers: Q1 · From: the 2025 table, countries far from the trend

## Q2 · Change from 2016 to 2025

**Finding 4** · MRSA is falling: the median of the 29 EU/EEA countries went from 13.7% to 10.2%, and it fell by more than one point in 17 countries (Malta −22.5 points, Portugal −19.0).
Answers: Q2 · From: % resistant, 2016 vs 2025, 29 countries

**Finding 5** · *K. pneumoniae* resistant to carbapenems, the "last resort" antibiotics, is spreading: the median went from 0.5% to 3.2% and it rose in 14 countries. The largest rises are in Bulgaria (+65.3 points, to 69.7%), Cyprus (+38.5) and Croatia (+34.3).
Answers: Q2 · From: % resistant, 2016 vs 2025, 29 countries

**Finding 6** · *E. coli* resistant to 3rd-generation cephalosporins is also rising: median from 13.7% to 17.9%, up in 20 countries out of 29.
Answers: Q2 · From: % resistant, 2016 vs 2025, 29 countries

## Q3 · Italy

**Finding 7** · Italy is among the worst in 2025: 3rd of 29 for *E. coli* (28.5%), 4th for MRSA (24.8%), 6th for *K. pneumoniae* resistant to carbapenems (25.4%). It is 10th of 28 for consumption (21.2 DDD), above the median (18.9).
Answers: Q3, Q1 · From: 2025 ranking of the 29 EU/EEA countries

**Finding 8** · Italy is improving: MRSA fell from 33.6% (2016) to 24.8% (2025), almost all after 2020; *K. pneumoniae* resistant to carbapenems fell from 33.9% to 25.4%, the largest fall in the EU/EEA (−8.5 points). *E. coli* is flat (29.8% → 28.5%).
Answers: Q3, Q2 · From: Italy, % resistant year by year, 2016-2025

## What surprised me

- Carbapenem resistance is rising almost everywhere, but it is falling in Italy and Greece, the two countries where it was highest in 2016.
- The link with consumption is weakest (ρ 0.48) for carbapenem resistance, the one that worries doctors most.

## Limits to keep in mind (section 7)

- Correlation is not causation, and these are national averages: they say nothing about single patients (ecological fallacy).
- Italy doubled the isolates it tested from 2017 to 2018 (more laboratories): part of the change around 2018 may come from coverage, not from resistance (see `transformations/CLEANING-LOG.md`).
- Small countries (Iceland, Malta, Cyprus, Luxembourg) test few isolates: their percentages move a lot from year to year.
