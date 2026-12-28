# Sources

For each data source: publisher, link, licence, terms of use and what was checked (course rules, section 3). Screenshots of the checks are in [`evidence/`](evidence/).

## Source 1 · Meteoritical Bulletin Database (main source, record level)
- **Publisher**: The Meteoritical Society (database hosted by the Lunar and Planetary Institute, USRA)
- **Link to the data**: https://www.lpi.usra.edu/meteor/metbull.php
- **Extracted**: 15 December 2026 (falls) and 16 December 2026 (all records), with "Export CSV" (see `raw/`)
- **Licence**: none stated on the site ("Copyright Meteoritical Society").
- **Written permission**: yes, from the database editor, 16 December 2026: exports may be used "in any way you like", with credit to The Meteoritical Society, the date of extraction and the web address. Copy without personal data in [`permissions/`](../permissions/).
- **Credit line**: Data: The Meteoritical Society, Meteoritical Bulletin Database, https://www.lpi.usra.edu/meteor/metbull.php, extracted 16 December 2026.

## Source 2 · Natural Earth (country borders 1:10m; land 1:110m for the maps)
- **Publisher**: Natural Earth (NACIS)
- **Link to the data**: https://www.naturalearthdata.com/ (files read from the GitHub mirror `nvkelso/natural-earth-vector`: `ne_10m_admin_0_countries.geojson`, `ne_110m_land.geojson`)
- **Licence / terms of use**: public domain — https://www.naturalearthdata.com/about/terms-of-use/ («All versions of Natural Earth raster + vector map data found on this website are in the public domain»; «No permission is needed to use Natural Earth. Crediting the authors is unnecessary.»). Checked 27 December 2026.

## Source 3 · Köppen-Geiger climate map 1991–2020, about 1 km
- **Publisher**: Beck, H.E., et al. (2023), High-resolution (1 km) Köppen-Geiger maps for 1901–2099 based on constrained CMIP6 projections, *Scientific Data* 10, 724, doi:10.1038/s41597-023-02549-6
- **Link to the data**: https://doi.org/10.6084/m9.figshare.21789074 (figshare) and https://www.gloh2o.org/koppen
- **Licence**: figshare shows no licence. The authors' page (checked by Sara on 21 December 2026) says CC BY 4.0, commercial use allowed, with attribution to Beck et al. (2023); **but the «CC BY 4.0» link on that page leads to CC BY-NC 4.0** (https://creativecommons.org/licenses/by-nc/4.0/). The two do not agree, so the more restrictive reading (non-commercial, with attribution) is followed. This repository is non-commercial and cites Beck et al. (2023), which fits both readings. Evidence: `evidence/koppen-licence_gloh2o_checked-2026-12-21.png`, `evidence/koppen-licence-link-points-to-by-nc_checked-2026-12-21.png`.
- **In this repository**: only the climate class of each meteorite point (`transformations/metbull_v10_climate.csv`) and the summary table of chart 1, not the map itself.

## Source 4 · GHSL population grid 2025 (GHS-POP R2023A), 30 arc-seconds
- **Publisher**: European Commission, Joint Research Centre (Global Human Settlement Layer)
- **Link to the data**: https://human-settlement.emergency.copernicus.eu/ghs_pop2023.php
- **Licence**: CC BY 4.0 according to the Registry of Open Data on AWS (https://registry.opendata.aws/ghs-pop/: «GHSL data are provided under the Creative Commons Attribution 4.0 International (CC BY 4.0) license»), checked 27 December 2026. The official GHSL and JRC pages were temporarily unavailable on that day: **to check again on the official page** before the final version.
- **In this repository**: only the number of people within about 10 km of each observed fall (`transformations/q2_fell_population.csv`) and the summary table of chart 2, not the grid itself.

## Other materials
- Fonts of the web article (Exercise 9): Unbounded and Figtree, SIL Open Font License 1.1 (texts in `exercises/09-alternative-output/fonts/`).

## Not used
- NASA "Meteorite Landings" (data.nasa.gov): licence not specified; the MetBull editor advised not to use it (not produced by The Meteoritical Society, out of date).

## Licence of this work
CC BY-NC 4.0, chosen by Sara on 27 December 2026: non-commercial, with credit, so it respects the stricter reading of the Köppen-Geiger licence and the conditions of all the other sources. Details in the main `README.md`.
