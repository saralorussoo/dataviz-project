# Antibiotic resistance in EU/EEA countries, 2016-2025

Description of the data file `antibiotic-resistance_ecdc-ears-net_2016-2025_downloaded-2026-12-06.csv`. **The file is not published in this repository** (the ECDC Atlas disclaimer asks for written consent to distribute the datasets): the steps to download it are in [`README.md`](README.md).

- **What:** for each country and year, how many bacteria isolated from patients' blood or cerebrospinal fluid (invasive isolates) were tested, how many were resistant, and the % resistant.
- **Bacteria and antibiotics:** Escherichia coli resistant to third-generation cephalosporins; Klebsiella pneumoniae resistant to carbapenems and to third-generation cephalosporins; Staphylococcus aureus resistant to meticillin (MRSA).
- **Columns:** Population = bacterium|antibiotic; Indicator = what is counted; Unit = N (number) or %; Time = year; RegionCode / RegionName = country; NumValue = value; TxtValue = note (empty).
- **Source:** ECDC, Surveillance Atlas of Infectious Diseases (EARS-Net), https://atlas.ecdc.europa.eu/public/index.aspx, exported 6 December 2026. Reuse allowed citing ECDC (https://www.ecdc.europa.eu/en/copyright).
- **Changes from the ECDC export:** only these rows kept, percentages rounded to 4 decimals. Details in raw/README.md.
