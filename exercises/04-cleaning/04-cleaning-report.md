# Exercise 4 · Cleaning report

**Sara Lo Russo** · Data Visualization 2026/27 · version of 27 December 2026 (re-read by Sara on 27 December 2026)

**My question.** Are meteorites found where they fall, or where they are easy to find? (Q1). Are the meteorites seen falling close to where people live? (Q2). Does the country written in the record match the country of its coordinates? (Q3)

**My data.** The Meteoritical Bulletin Database (The Meteoritical Society), https://www.lpi.usra.edu/meteor/metbull.php: one row for each meteorite, 14 columns (Code, Name, Abbrev, Status, Fall, Year, Place, Type, Mass, MetBull, Antarctic, Lat, Long, Comment). Exported with «Export CSV» on 16 December 2026 in two searches (years starting with 1, years starting with 2): 31,049 + 54,723 = 85,772 rows. A third export of the observed falls only (15 December 2026, 1,430 rows) is used to check completeness. Tool: Google Sheets, locale United States.

> A first source, the NASA «Meteorite Landings» table (45,716 rows), was inspected on 15 December 2026 and then dropped: it has no licence, and the editor of the Meteoritical Bulletin Database advised not to use it because it is not produced by The Meteoritical Society and is out of date (see `sources/`). The first look at that file taught two lessons used below: Google Sheets with Italian settings reads the decimal point as a thousands separator, and coordinates 0,0 can stand for «unknown».

## 1. Cleaning plan (written before changing anything)

**What I looked at.** I opened the two files without changing them and did random checks on entire rows (14 meteorites, among them Kamenetsk, Vredefort, Tana River, the Grove Mountains and Österplana series). I compared the total with the statistics on the home page of the database (80,790 valid names and 6,300 provisional names). The structure is right: one row for each record, one column for each variable. The file fits my questions: it has the place, the coordinates and whether the meteorite was seen falling or found.

| # | Problem | Task (checklist item) | Priority |
|---|---|---|---|
| 1 | The data come in 2 files | Structure: append them; check that no Code appears twice | 1 |
| 2 | Google Sheets with Italian settings misreads decimals | Type and format: import with locale United States | 1 |
| 3 | Year has numbers and text in the same column: crater ages («214 ± 1 Ma»), decades («1960s») | Type and format: new column with a clean year | 3 |
| 4 | Fall is empty for found meteorites; Y, Yc, Yp, Np, Nd for the others | NULL values: here empty means «Found», not «missing» | 1 |
| 5 | 32,807 rows with no coordinates; some coordinates may be impossible | NULL values + Type and format: flag, do not delete | 1 |
| 6 | Place has region and country in one cell («Nordrhein-Westfalen, Germany»); some give only a region («(Northwest Africa)») or an uncertain country («Morocco?») | Multiple values in one cell: new column with the country, and its status | 1 (Q3) |
| 7 | Not all rows are meteorites found on Earth: craters, pseudo-meteorites, discredited names, meteorites found on Mars and the Moon | Disambiguation: flag the rows to include | 1 |
| 8 | Mass empty in 533 rows (e.g. the Österplana fossil meteorites) | NULL values: no action, mass is not used | Low |
| 9 | Many names repeat a place and a number («Allan Hills 03541», «Asuka 8601») | Duplicates: checked, they are not duplicates (official naming for dense collection areas) | Last, no action |

## 2. Cleaning log

The original CSV files are untouched (`raw/`). No row was deleted: every step adds a column or, in two cases, corrects cells by hand.

| Step | What changed | Rows or cells affected | File version |
|---|---|---|---|
| 1 | Imported the two CSV files with locale United States and appended them; removed the second header row; `=COUNTA(A2:A)` and `=COUNTUNIQUE(A2:A)` both give 85,772 | 85,772 rows | v1 (raw CSVs) → v2 |
| 2 | Column `year_clean`: 4-digit year → number; decade («1960s») → first year; anything else → empty. Column `year_approx` = TRUE for decades | 38 empty (all impact craters); 10 decades | v2 → v3 |
| 3 | Column `fall_clean`. Definitions from the MetBull page «Fall categories»: blank = Find; Y = Fall (before 2015); since 2015 Yc = confirmed fall, Yp = probable fall, Np = find, possible fall, Nd = find, doubtful fall. Blank, Np, Nd → Found; Y, Yc, Yp → Fell | 84,365 Found; 1,407 Fell (incl. 22 probable falls) | v3 → v4 |
| 4 | Column `coord_status`: «missing» if Lat or Long is empty; «impossible» if \|Lat\| > 90 or \|Long\| > 180; else «ok» | 32,807 missing; 2 impossible; 52,963 ok | v4 → v5 |
| 5 | Fengning (Hebei, China): Lat 116.67 and Long 41.56 were swapped; corrected by hand to Lat 41.56, Long 116.67 | 1 row, 2 cells | v5 (corrected in place) |
| 6 | Column `country_written` = text after the last comma of Place; column `country_status`: «region only» if it starts with «(», «uncertain» if it contains «?» or « or », else «country» | 12,329 region only; 19 uncertain; 73,424 country | v5 → v6 |
| 7 | Column `include` = TRUE for Status Official, Provisional or Relict and country not Mars or Moon | 85,198 TRUE; 574 FALSE (557 not meteorites, 15 on Mars, 2 on the Moon) | v6 → v7 |
| 8 | Found during the integration with the country borders: 220 «Yamato» records in Antarctica have Lat 0.0 (they fall in Kenya). Marked «error: lat 0» in `coord_status`; no value estimated. Meru (Kenya) is really at Lat 0 and stays «ok» | 220 rows | v7 → v8 |

Every count was checked in Google Sheets with `COUNTIF`.

## 3. Before and after

Files: `raw/` (the three original CSV files); `transformations/metbull_v8.csv` (cleaned table: all original columns plus the 7 new ones, so every step can be followed column by column); the plan and the log in `exercises/`.

| | Before (v1) | After (v8) |
|---|---|---|
| Rows | 85,772 (two files) | 85,772 (one table, none deleted) |
| Real meteorites found on Earth | not known | 85,198 |
| Rows with usable coordinates | not known (0,0 and swapped values hidden) | 52,744 (32,807 missing, 220 errors, 1 impossible) |
| Fell / Found | empty cells and 5 codes | 1,407 Fell / 84,365 Found |
| Country | mixed with region in Place | a separate column; 73,424 with a certain country |

What changed in the counts: before cleaning, a chart of «meteorites by country» would have counted 38 craters, 17 meteorites found on Mars and the Moon, and 220 Antarctic meteorites in Kenya.

## 4. Limits of my data

- **Completeness.** The search by year does not return records with no year, a 3-digit year or a negative year: about 1,300 records are missing from my table (85,772 against about 87,000 on the site). For the observed falls I use the complete falls export (1,430 rows).
- **Missing coordinates.** 38% of the records (32,807) have no coordinates, and 220 lost their latitude: Q1 and Q2 use only the 52,458 meteorites with good coordinates.
- **Approximate coordinates.** In dense collection areas many meteorites share the coordinates of the area (e.g. 5,013 Yamato meteorites at -71.5, 35.67): the position is right to tens of kilometres, not to the metre.
- **Where found, or where registered.** 12,329 records give only a region («(Northwest Africa)», «(Sahara)»): many are bought from dealers, and the place of the find is not known.
- **Change of method.** In 2015 the categories of falls changed from 2 to 5. I count probable falls (Yp, 22) as falls: my choice.
- **The bias is the subject.** The database records only meteorites that someone recognised and reported. This is not an error to correct: it is what Q1 measures.
- **Population of today, falls of the past.** The population grid is for 2025, while many falls happened decades or centuries ago, when fewer people lived in most places. Q2 compares falls with where people live now.
- **Climate of today.** The climate map is for 1991-2020; deserts and ice have not moved much in the last centuries, but 84 meteorites (0.16%) fall on a cell with no climate (coast or floating ice).
- **What is missing.** The database has no information on how and where people searched: I use climate and population as indirect measures (integration).

## AI use in this exercise (for Appendix A)
Claude suggested the cleaning steps and wrote the formulas (Allowed); I applied them myself in Google Sheets and checked every count. Claude drafted this report from my plan and log (Encouraged); I re-read it and corrected it. Claude counted some values on the raw files to check my results (numbers computed by AI: Restricted): every number in this report was recomputed by me with `COUNTIF`.
