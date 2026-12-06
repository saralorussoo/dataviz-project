# Sources

For each data source, the check of its licence and terms of use (course rules, section 3). Last check: 6 December 2026.

## Source 1 · ECDC Surveillance Atlas of Infectious Diseases (EARS-Net, antimicrobial resistance)
- **Publisher**: European Centre for Disease Prevention and Control (ECDC). Data reported by EU/EEA countries to the European Antimicrobial Resistance Surveillance Network (EARS-Net), collected through TESSy.
- **Link to the data**: https://atlas.ecdc.europa.eu/public/index.aspx (Health topic: *Antimicrobial resistance*)
- **Licence**: ECDC intellectual property notices, section «Third party data in ECDC databases»: the data «may be downloaded and reproduced for commercial and non-commercial purposes» if the source is acknowledged with the credit line below, and any adaptation is stated. ECDC's own content is under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). https://www.ecdc.europa.eu/en/copyright
- **Terms of use of the page where I took the data**: «ECDC Data Disclaimer for Surveillance atlas of infectious diseases (for the recipient of data)», https://atlas.ecdc.europa.eu/public/disclaimer.htm
- **What I checked** (6 December 2026):
  - Credit line required by ECDC: «Dataset provided by ECDC based on data provided by public health authorities, scientific institutes or health care providers in the relevant reporting countries and/or by WHO.»
  - Changes must be stated «at a suitably prominent place of the work»: see `raw/README.md` and `transformations/CLEANING-LOG.md`.
  - The data are provided «as is»; ECDC is not responsible for the analysis or the conclusions; nothing should be read as ECDC advice.
  - **Restriction**: the Atlas disclaimer asks the recipient to «refrain from distributing or selling the datasets to any other individual, institution, or organization without the written consent of ECDC». The general notice says the data may be reproduced «except where otherwise stated». The two texts do not agree on publishing the dataset itself (as in `raw/`); publishing charts and results with the credit line is allowed by both.
- **Decision** (6 December 2026): I do not ask ECDC for a permission; the EARS-Net data are **not published** in this repository (neither the raw file nor the cleaned `ears_net_tidy.csv`). `raw/README.md` gives the steps to download them. Charts, results and the small table of each chart are published with the ECDC credit line.
- **Written permission needed**: no, because the dataset is not distributed.

## Source 2 · ECDC Antimicrobial consumption dashboard (ESAC-Net)
- **Publisher**: ECDC. Data reported by EU/EEA countries to the European Surveillance of Antimicrobial Consumption Network (ESAC-Net).
- **Link to the data**: https://amc.ecdc.europa.eu/ (presentation page: https://www.ecdc.europa.eu/en/antimicrobial-consumption/surveillance-and-disease-data/database)
- **Licence**: same ECDC notice as source 1, section «Third party data in ECDC databases», https://www.ecdc.europa.eu/en/copyright
- **Terms of use**: the dashboard shows no terms of its own; the ECDC intellectual property notice applies (link in every ECDC footer), https://www.ecdc.europa.eu/en/copyright
- **What I checked** (6 December 2026): reuse and reproduction allowed with the same credit line as source 1; changes stated (table copied by hand, decimal comma → point: see `raw/README.md`).
- **Written permission needed**: no

## Other materials
- **Fonts**: Inter (SIL Open Font License 1.1), in the slides of the course template.
- **Images, icons, maps by others**: none. The ECDC logo is not used (its use needs ECDC's written permission).
- **Code**: written for this project (`transformations/`, `charts/`); it uses Python libraries under their own open-source licences (pandas, matplotlib, SciPy: BSD-style). The parts written with AI are declared in Appendix A.
