# Exercise 4 · Cleaning plan for the Meteoritical Bulletin data (draft, 16 December 2026)

Written by Sara Lo Russo after random checks on entire rows in Google Sheets (locale: United States), before changing anything.
Data: `metbull-all_years-starting-1_downloaded-2026-12-16.csv` + `metbull-all_years-starting-2_downloaded-2026-12-16.csv` (85,772 rows), and `metbull-falls_meteoritical-society_downloaded-2026-12-15.csv` (1,430 falls).
The NASA file is no longer used (advice of the Meteoritical Bulletin Database editor, 16 December 2026).

| # | Problem | Task (checklist item) | Priority |
|---|---|---|---|
| 1 | The data come in 2 files (years starting with 1, years starting with 2) | 1 · Structure: append the two files into one table; check that no Code appears twice | High |
| 2 | About 1,300 records are missing: the search by year does not return meteorites with no year, a 3-digit year or a negative year | 1 · Structure: check completeness against the site's statistics; the falls file is complete (use it for Q2) | Medium (about 1.5% of the data, Q1; written in the limits) |
| 3 | 38 rows are impact craters, not meteorites (Status = Crater, Comment = "From EIDB", Year = age like "214 ± 1 Ma") | 7 · Disambiguation: filter out rows with Status = Crater; keep them in the raw file | High (they are not meteorites; Q1, Q2) |
| 4 | Other Status values that are not real meteorites: Pseudo (not a meteorite), Doubtful, Discredited, Artifact, Undocumented | 7 · Disambiguation: keep only Official, Provisional and Relict; count what is excluded | High (Q1, Q2, Q3) |
| 5 | 32,807 rows have no coordinates (empty Lat, Long) | 4 · NULL values: mark as missing, keep the rows, count them | High (Q1, Q2, Q3 need the location) |
| 6 | The Fall column is empty for meteorites that were found; Y, Yc, Yp, Np, Nd for falls | 4 · NULL values: an empty cell here means "Found", not "missing": recode empty → Found, Y/Yc/Yp → Fell (check the meaning of Np and Nd on the "Fall categories" page) | High (Q1 compares Fell and Found) |
| 7 | Mass is empty for some meteorites (e.g. the Österplana fossil meteorites, Status = Relict) | 4 · NULL values: mark as missing | Low (no question uses the mass) |
| 8 | MetBull (number of the issue) is empty for 13,895 rows, mostly provisional names and records that come from other catalogues | 4 · NULL values: no action, it does not mean an error | Low (not used) |
| 9 | Antarctic column: name of the expedition (CARE, ANSMET, NIPR...), empty for non-Antarctic finds | 5 · Multiple values in one cell (e.g. "29(2) ANSMET" = issue + programme): split if used | Medium (useful context for Q1) |
| 10 | Year has values that are not years: crater ages ("2.0-2.1 Ga", "21400 ± 9700 a"), decades ("1960s") | 2 · Type and format: the crater ages go with row 3; decades: keep the first year and flag it as approximate | Low (only Q1 description) |
| 11 | Place has region and country in one cell ("Nordrhein-Westfalen, Germany") | 5 · Multiple values in one cell: split the country into its own column | High (Q3 compares this country with the coordinates) |
