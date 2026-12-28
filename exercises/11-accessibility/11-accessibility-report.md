# Exercise 11 · Accessibility report

Contrast measured by Sara with the WebAIM Contrast Checker (https://webaim.org/resources/contrastchecker/). Thresholds (WCAG 2.2, used as a reference): text 4.5:1; large text and the parts of the chart needed to understand it 3:1. Colour codes read from the exported PNG files.

**Summary (27 December 2026):** four charts checked (two in Datawrapper, two maps in Python). All colour pairs pass the WCAG reference thresholds after the fixes; all four pass the colour-blindness simulations; each has a short alternative text and a long description, with the Italian text written by Gemini and read by Sara, translated into English with DeepL and wording corrected with Claude. Declared limits: in chart 2 the labels 1.7 and 2.8 spill over their thin segments; in map 1, in greyscale, Fell and Found dots mix where they overlap; Fell on the grey land passes 3:1 only just (3.09:1).

## Chart 1 · Found meteorites pile up in deserts and ice (Datawrapper)
File: `exercises/07-tests/tests/03_datawrapper_q1-climates_value-labels_v3.png`

### Contrast
| Pair | Foreground | Background | Ratio | Threshold | Result |
|---|---|---|---|---|---|
| Land bar (blue) | #18A1CD | #FFFFFF | 2.99:1 | 3:1 | Fails |
| Fell bar (orange) | #FA8C00 | #FFFFFF | 2.38:1 | 3:1 | Fails |
| Found bar (green) | #00DCA6 | #FFFFFF | 1.78:1 | 3:1 | Fails |
| Value labels above the bars | #181818 | #FFFFFF | 17.75:1 | 4.5:1 | Passes |
| Axis numbers (20, 40, 60) | #A2A2A2 | #FFFFFF | 2.55:1 | 4.5:1 | Fails |
| Source line | #888888 | #FFFFFF | 3.54:1 | 4.5:1 | Fails |

Measured by Sara on 27 December 2026 (version 3 of the chart).

Planned fix: bar colours Land #767676 (grey), Fell #D55E00 (vermillion), Found #0072B2 (blue), the same as the Python maps; Datawrapper theme «Datawrapper (high contrast)», which makes grey text darker. The free plan does not allow changing text colours otherwise (custom themes are a paid upgrade: https://www.datawrapper.de/docs/how-to-get-a-custom-design-theme-for-your-visualizations); themes available to free users: https://www.datawrapper.de/docs/layout-tab. To re-measure after the fix.

#### After the fix, measured by Sara on 27 December 2026 (version 4: `exercises/07-tests/tests/10_datawrapper_q1-climates_accessible_v4.png`)
| Pair | Foreground | Background | Ratio | Threshold | Result |
|---|---|---|---|---|---|
| Land bar (grey) | #767676 | #FFFFFF | 4.54:1 | 3:1 | Passes |
| Fell bar (vermillion) | #D55E00 | #FFFFFF | 3.86:1 | 3:1 | Passes |
| Found bar (blue) | #0072B2 | #FFFFFF | 5.18:1 | 3:1 | Passes |
| Value labels above the bars | #333333 | #FFFFFF | 12.63:1 | 4.5:1 | Passes |
| Axis numbers (20, 40, 60) | #5A5A5A | #FFFFFF | 6.89:1 | 4.5:1 | Passes |
| Source line | #545454 | #FFFFFF | 7.57:1 | 4.5:1 | Passes |

### Colour-blind safety
Checked by Sara on 27 December 2026 with Datawrapper's colour-blindness simulation (Preview panel: Deuteranopia, Protanopia, Tritanopia, Achromatopsia) on version 4. No warning triangle appeared. In Achromatopsia (no colour vision at all, very rare) the three bars were almost the same grey and could not be told apart. In Deuteranopia, Protanopia and Tritanopia Sara could tell the three bars apart.

Why: the three colours have similar contrast on white (4.54, 3.86, 5.18), so their greys are close.
First fix tried: Fell #D55E00, Land #636363, Found #003A7A (on white 3.87, 6.01, 11.13, computed by Claude). Rejected: Sara saw that in Achromatopsia Land and Fell still look very alike (computed contrast between them 1.55:1).

Second fix to try: Fell #D55E00, Land #525252, Found #00204D (on white 3.87, 7.81, 15.98; Fell/Land 2.02:1, Land/Found 2.05:1; all computed, to measure by Sara). Result (version 5, `exercises/07-tests/tests/11_datawrapper_q1-climates_accessible_v5.png`): Sara, comparing the bars in Achromatopsia: «much better». Kept. Contrast on white measured by Sara (below); Fell #D55E00 unchanged at 3.86:1. Found #00204D must be used in the maps too, for consistency.

| Pair (version 5) | Foreground | Background | Ratio | Threshold | Result |
|---|---|---|---|---|---|
| Land bar (dark grey) | #525252 | #FFFFFF | 7.81:1 | 3:1 | Passes |
| Found bar (navy) | #00204D | #FFFFFF | 15.98:1 | 3:1 | Passes | Also supporting the reading: the same bar order in every group (Land, Fell, Found), the legend, and a value label on every bar.

### Alternative text
Written on 27 December 2026 (Italian text written by Gemini and read by Sara; English translated with DeepL; wording corrected with Claude; numbers checked against the chart: 65.1, 32.5, 97.6, 43, 12.1). Changes accepted by Sara: "land area" instead of "Earth's surface" (the bars are shares of land, oceans excluded), and the last clause turned into a likely reason, since the chart does not show it.

**Short:** A grouped bar chart comparing land area, observed meteorite falls, and recovered meteorites, expressed as percentages, for five climate groups.

**Long description:** For each climate group—tropical, arid, temperate, continental, and polar—three bars represent the share of land area, the percentage of meteorites whose fall was observed ("Fell"), and the percentage of meteorites found on the ground ("Found"). Almost all recovered meteorites are concentrated in just two climate types: polar regions account for 65.1% and arid regions for 32.5%, together totaling 97.6% of the total. In contrast, observed falls peak in temperate climates at 43%, even though these regions account for only 12.1% of the land area. Overall, the graph shows that while meteorites are sighted more frequently as they fall in temperate regions, those that are recovered are overwhelmingly concentrated in deserts and polar ice caps. A likely reason is that meteorites are easier to spot and better preserved there.

### What I changed
Bar colours changed twice (see above): final Land #525252, Fell #D55E00, Found #00204D; theme «Datawrapper (high contrast)» for darker axis numbers and source text. Final chart: version 5.

## Chart 2 · Meteorites seen falling land near people (Datawrapper)
Version 2 (`exercises/07-tests/tests/05_datawrapper_q2-people_stacked_v2.png`) used green #009076, light yellow #FFE59C and orange #FA8C00; the orange could be confused with the Fell colour of the other charts. Changed before measuring to a sequential purple scale (more people = darker), not used elsewhere, and theme «Datawrapper (high contrast)»: version 3, `exercises/07-tests/tests/12_datawrapper_q2-people_purples_v3.png`.

### Colour-blind safety
Checked by Sara on 27 December 2026 with Datawrapper's simulation on version 3: everything reads well in all simulations.

### Contrast
Text greys of the high contrast theme (axis numbers #5A5A5A, source #545454, group names #333333) were already measured by Sara on chart 1 (6.89, 7.57, 12.63:1). Purples on white, measured by Sara (this also covers the white value labels inside the bars).
| Pair | Foreground | Background | Ratio | Threshold | Result |
|---|---|---|---|---|---|
| Nobody segment / white value labels on it | #A07CB8 | #FFFFFF | 3.45:1 | 3:1 bar, 4.5:1 labels | Bar passes, labels fail |
| Up to 10,000 segment / white labels | #6B4391 | #FFFFFF | 7.4:1 | 3:1 bar, 4.5:1 labels | Passes |
| More than 10,000 segment / white labels | #2E0F4F | #FFFFFF | 16.18:1 | 3:1 bar, 4.5:1 labels | Passes |

Measured by Sara on 27 December 2026 (version 3). Fix to try (version 4): all three purples darker so that the light one reaches 4.5:1 with white labels and the three stay apart in greyscale: #8A62A6, #5A2E7E, #26093F (on white 4.8, 9.87, 17.6:1; between neighbours 2.06 and 1.78:1; computed by Claude, to measure by Sara).

Version 4 (`exercises/07-tests/tests/13_datawrapper_q2-people_purples-darker_v4.png`): Sara checked the colour-blindness simulations again: «it reads well in all». Measured by Sara on 27 December 2026:

| Pair (version 4) | Foreground | Background | Ratio | Threshold | Result |
|---|---|---|---|---|---|
| Nobody segment / white labels | #8A62A6 | #FFFFFF | 4.79:1 | 3:1 bar, 4.5:1 labels | Passes |
| Up to 10,000 segment / white labels | #5A2E7E | #FFFFFF | 9.87:1 | 3:1 bar, 4.5:1 labels | Passes |
| More than 10,000 segment / white labels | #26093F | #FFFFFF | 17.59:1 | 3:1 bar, 4.5:1 labels | Passes |

Limit: the labels 1.7 (Found, top) and 2.8 (Fell, bottom) are taller than their thin segments, so the white digits spill over the edge. Datawrapper's free plan offers no per-label placement for stacked columns, so it is left as it is: both values are in the alternative text.

### Alternative text
Written on 27 December 2026 (Italian text written by Gemini and read by Sara; English translated with DeepL; wording corrected with Claude; the six percentages checked against the chart). Translation fixed: "random points on land" instead of "random impact sites" / "random points across the territory", because nothing fell there.

**Short:** A stacked bar chart showing the number of people living within a 10-kilometer radius of locations where meteorite falls were reported, locations where meteorites were found on the ground, and random points on land.

**Long description:** The graph compares three categories—meteorites observed while falling ("Fell"), meteorites discovered later ("Found"), and random points on land—with each bar divided into areas with no people, up to 10,000 people, and more than 10,000 people within a 10-km radius. Among the meteorites whose falls were observed, 65.6% fell near more than 10,000 people, while only 2.8% fell in uninhabited areas. The picture is reversed for recovered meteorites: 79.4% were recovered in uninhabited areas, and only 1.7% near more than 10,000 people. Random points on land fall between these two extremes: in 35.8% of cases, there is no one within a 10-kilometer radius, while in 17.7% of cases, there are more than 10,000 people. One likely explanation is that meteorites are recorded as "falls" only when there are witnesses nearby who observe the fall, which naturally skews these records toward populated areas.

### What I changed
Colours: green / light yellow / orange → sequential purples, then darker purples (#8A62A6, #5A2E7E, #26093F) so the white value labels pass 4.5:1; theme «Datawrapper (high contrast)». Final chart: version 4. Limit: labels 1.7 and 2.8 spill over their thin segments (see above).

## Chart 3 · Map 1, Meteorites are found in deserts and ice, but seen falling where people live (Python)
File: `exercises/07-tests/tests/14_python_map1_fell-found_v3.png` (version 3, notebook `notebooks/04_maps_python_v3.ipynb`).
Before measuring, version 2 was changed to: Found navy #00204D (the same as chart 1, so it can be told from Fell in greyscale), Found dots less transparent (alpha 0.35 → 0.7, they were too pale on the grey land), grey coastline #8C8C8C between land and sea.

### Contrast
Measured by Sara on 27 December 2026.
| Pair | Foreground | Background | Ratio | Threshold | Result |
|---|---|---|---|---|---|
| Fell dot on land | #D55E00 | #E6E6E6 | 3.09:1 | 3:1 | Passes (just) |
| Found cluster on land | #00204D | #E6E6E6 | 12.8:1 | 3:1 | Passes |
| Single semi-transparent Found dot on land | #3B5374 | #E6E6E6 | 6.28:1 | 3:1 | Passes |
| Source text | #555555 | #FFFFFF | 7.45:1 | 4.5:1 | Passes |
Title and legend text are black on white (21:1). Fell dots also have a white edge and are bigger than Found dots.

### Colour-blind safety
Simulated by Sara on 27 December 2026 with `notebooks/05_colourblind_check_maps.ipynb` (DaltonLens, Machado et al. 2009 model; greyscale for Achromatopsia; runs inside Colab, images not uploaded anywhere). Result sheet: `exercises/11-accessibility/evidence/map1_v3_colourblind-check.png`. Sara (translated): «it takes slightly more effort, but I would say they can be told apart». Passed. Declared limit: in greyscale (Achromatopsia, very rare) Fell and Found dots mix where they overlap, mainly in the eastern United States; the size difference and the legend help, and the overall pattern stays readable.

### Alternative text
Written on 27 December 2026 (Italian text written by Gemini and read by Sara; English translated with DeepL; wording corrected with Claude); numbers checked against the map (52,458; 51,185; 1,273).

**Short:** A dot map of the world showing the locations where meteorites were seen falling (in orange) and those where they were later found (in dark blue).

**Long description:** The map shows the global distribution of 52,458 meteorites, broken down into 51,185 specimens found on the ground (Found) and 1,273 observed during their fall (Fell). Finds are concentrated primarily in large arid and icy expanses—such as the Sahara, Oman, Antarctica, the Atacama Desert in Chile, Australia, and the western United States—where the uniform terrain and climate facilitate the preservation and detection of space rocks. In contrast, observed falls are distributed across the planet's most densely populated areas, particularly in Europe, India, the eastern United States, China, and Japan. Ultimately, this pattern does not indicate where meteorites fall most frequently, but rather reflects where there are enough people to witness them falling or favorable environmental conditions for recovering them.

### What I changed
Version 2 → 3 as described above.

## Chart 4 · Map 2, 99.8% of meteorites lie in the country written in their record (Python)
File: `exercises/07-tests/tests/15_python_map2_country-mismatch_v3.png` (version 3).
Same changes as map 1: sea/coast triangles navy #00204D, grey coastline.

### Contrast
Same colours as map 1, measured by Sara (see above): Different country #D55E00 on land 3.09:1; sea/coast #00204D on land 12.8:1 (on white ocean higher: 15.98:1, measured on chart 1); source text 7.45:1. Colour is not the only cue: the two kinds also have different shapes (X and triangle).

### Colour-blind safety
Same simulation. Result sheet: `exercises/11-accessibility/evidence/map2_v3_colourblind-check.png`. Passed (Sara's judgement above, given for both sheets): the two kinds also differ by shape, X and triangle.

### Alternative text
Written on 27 December 2026 (Italian text written by Gemini and read by Sara; English translated with DeepL; wording corrected with Claude); numbers checked against the map. Changes accepted by Sara: "agree on the country" instead of "show an exact match" (different spellings and disputed territories also count as agreeing); the sentence on the 207 disputed territories made clear; the ending limited to records that have both a country and coordinates (about 32,800 records have no coordinates and could not be checked).

**Short:** This world map shows only those meteorites for which the country listed in the registry does not match their geographic coordinates.

**Long description:** For 99.8% of the 52,453 meteorites examined, the reported country and the location indicated by the coordinates agree. The map highlights only the 82 cases where there is a discrepancy: 32 are located in a country other than the one recorded (orange crosses), and 50 are located at sea or along the coast (blue triangles). The 99.8% includes 207 meteorites in disputed or dependent territories, such as Western Sahara, which are counted as agreeing. Overall, when a record has both a country and coordinates, the two almost always agree. Most of the discrepancies, 50 out of 82, are points at sea or on the coast.

### What I changed
Version 2 → 3 as described above.

## Update of 28 December 2026: new versions after the communication plan (Exercise 10)
The numbers of the charts are those of this report.
- **Chart 1** (version 6, `exercises/07-tests/tests/18_datawrapper_q1-climates_plain-labels_v6.png`) and **chart 2** (version 6, `exercises/07-tests/tests/20_datawrapper_q2-people_percent-description_v6.png`): the names changed, «Fell» → «Seen falling», «Found» → «Found later», and chart 2 has a new line under the title that says the numbers are percentages. Data and colours are the same, so the measurements and the colour-blindness checks above still hold.
- **Chart 3, map 1** (version 5, `exercises/07-tests/tests/17_python_map1_fell-found_labels_v5.png`): seven place labels, and one line under the title: «This map shows where meteorites are seen or found, not where more of them fall.» The dots and their colours are the same. New text colours: labels #222222 on white 15.91:1, line under the title #333333 on white 12.63:1 (both computed by Claude from the colour codes, not measured with WebAIM); threshold 4.5:1, both pass.
- **Alternative texts:** still correct. They describe the same data; «Fell» is now written «Seen falling» on the charts, and «Found» is «Found later».
- **Chart 4, map 2:** not changed.
