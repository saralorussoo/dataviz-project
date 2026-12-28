# Exercise 6 · Merge log: meteorites and country borders

Sara Lo Russo · merge made on 21 December 2026, log written on 28 December 2026 · Project work: «Meteorites are found where they are easy to find»

## 1. The datasets and the key

| Dataset | File in my repository | Rows | Columns used |
|---|---|---|---|
| Meteorites (Meteoritical Bulletin Database, cleaned in Exercise 4) | `transformations/metbull_v8.csv` (v7 for the first merge, kept in Google Sheets) | 85,772 | Lat, Long, country_written, coord_status, country_status, include |
| Country borders (Natural Earth, Admin 0 Countries, 1:10m) | not copied: the notebook reads it from its public address | 258 | ADMIN (name of the country), geometry (its border) |

**Key: the position.** The two datasets share no code. A meteorite has a latitude and a longitude; a country has a border. The merge asks: inside which border is this point? This is called a spatial join.

**Second check: the name.** The meteorite record also has a country written in it. After the merge I compare it with the country found on the map. This comparison answers my Q3.

**Rows that can be merged.** Only real meteorites found on Earth (`include` = TRUE), with usable coordinates (`coord_status` = ok) and a written country (`country_status` = country). The other rows are not deleted: they stay in v8.

**How I merged.** Python (geopandas) on Google Colab, notebook `notebooks/01_integration_countries.ipynb`. Claude wrote the commented code; I ran it. The raw files stay as they are.

## 2. The counts after the first merge (meteorites v7)

| Check | Result |
|---|---|
| Rows that can be merged | 52,673 |
| Rows after the merge | 52,673: no row lost or doubled |
| Points inside a country | 52,623 |
| Points without a match (inside no country) | 50 |
| Written country and map country have the same name | 49,418 (93.8%) |
| Written country and map country have different names | 3,205 |

I read the pairs of names that did not match. They were of four kinds: the same country with two names (United States / United States of America), territories that maps draw in different ways (Western Sahara / Morocco), neighbouring countries (Algeria / Morocco), and one that made no sense: Antarctica / Kenya.

## 3. The corrections

| What | Where | Rows | Reason |
|---|---|---|---|
| Antarctica / Kenya: `coord_status` from «ok» to «error: lat 0» | in a copy: `metbull_v8.csv` (step 8 of the cleaning log) | 220 | All are Yamato meteorites, written «Antarctica», with latitude 0.0, which is the equator. Other Yamato records with the same longitude have latitude -71.5. I treat them as without coordinates and I do not guess a value |
| Eight country names translated from the Meteoritical Bulletin form to the Natural Earth form | in the notebook, cell 7b; the original name stays in `country_written` | 2,746 | Same country, two names: United States / United States of America (2,693), Czech Republic / Czechia (27), Tanzania / United Republic of Tanzania (10), Congo - Dem. Rep. / Democratic Republic of the Congo (5), Serbia and Montenegro / Republic of Serbia (5), Burma / Myanmar (4), Swaziland / eSwatini (1), West Bank / Palestine (1) |
| Disputed or dependent territories put in a class of their own and counted as agreeing | in the notebook, cell 7b | 207 | The map draws them differently, the record is not wrong: Western Sahara / Morocco (205), France / New Caledonia (1), Somalia / Somaliland (1) |

## 4. The counts again, after the corrections (meteorites v8)

| Check | Result | My own recount in Google Sheets |
|---|---|---|
| Rows that can be merged | 52,453 (= 52,673 - 220) | 52,453 |
| Points inside a country | 52,403 | 52,403 |
| Points without a match | 50 | 50 |
| Same name | 49,418 | 49,418 |
| Same country, different name | 2,746 | 2,746 |
| Disputed or dependent territory | 207 | 207 |
| Different country | 32 | 32 |
| **Agree in total** (same name + different name + territory) | **52,371 = 99.8%** | 52,371 = 99.8% |

I recounted with `COUNTA` and `COUNTIF` on `metbull_v9_countries.csv`, imported in Google Sheets, on 28 December 2026. All my counts are the same as those of the notebook.

**Still without a match: 50 points inside no country.** 3 are written «Pacific Ocean», which is no country. 9 are written «Antarctica» and the other 38 are spread over 28 countries. They are probably points near a coast with approximate coordinates; I did not test this.

**Still not in agreement: 32 points in another country.** The most frequent pairs are Algeria / Morocco (6), Tunisia / Libya (3) and United Arab Emirates / Oman (3). I left them as they are: I cannot know if the coordinates or the written country is wrong.

**A limit of my classes.** One of the 32, Leninskoe, is in Crimea: written «Ukraine», but Natural Earth draws Crimea as Russia. It is a disputed territory too, so it could be counted with the 207. The result would not change: 99.8%.

## 5. Why it matters
With the map of the countries we have a clear and true view of the places, because we can see them.

The 220 Yamato records show it. In the table, latitude 0 looks like a normal number and my cleaning had accepted it as «ok». Only when each point was placed inside a country did «Antarctica» appear in Kenya.

## Files
- Before: `transformations/metbull_v8.csv`; the borders from https://www.naturalearthdata.com/
- After: `transformations/metbull_v9_countries.csv`, 52,453 rows, with `country_from_coords`, `q3_result` and `q3_class`. My answer to Q3 and chart 4 use this file.
