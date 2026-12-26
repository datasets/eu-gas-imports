Gas reported as Russian made up 44% of the EU's imports from outside the bloc in 2021 and 14% in 2024, down from 153 to 38 billion cubic metres. Norway became the biggest supplier (85 billion, 30%) and US imports more than doubled, from 20 to 46 billion. This dataset gives Eurostat's annual natural gas imports (pipeline and LNG, million cubic metres) for the EU-27 by country of origin, 1990-2024, and for each member state by partner, including gas traded between member states.

Updated annually from Eurostat (see Upkeep).

## What stands out

- **Russia's share fell by two-thirds.** Russia's gas peaked at 160 billion cubic metres in 2019, 43% of extra-EU imports. After the invasion of Ukraine it fell to 84 billion in 2022 and 33 billion in 2023, then rose slightly to 38 billion in 2024.
- **Norway and the US moved to the top.** Norway's gas rose from 59 to 85 billion cubic metres between 2021 and 2024, a record, and US gas went from nothing in 2015 to 20 billion in 2021 and 57 billion in 2023. Together they made up about half of the fall in Russian gas; the rest came from importing less.
- **The EU imports less.** Imports from outside the EU fell from 375 billion cubic metres in 2019 to 278 billion in 2024, as demand dropped.
- **Russian gas was still arriving in 2024, but the EU is ending it.** [A full ban](https://www.eeas.europa.eu/delegations/ukraine/russian-gas-imports-council-gives-final-greenlight-stepwise-ban_en) covers liquefied gas from the start of 2027 and pipeline gas from autumn 2027. In 2024, France (7.4 billion), Spain (6.4 billion) and Italy (5.7 billion) imported the most gas reported as Russian, followed by Hungary, Belgium, Greece and Slovakia.

## Data

### data/eu-main-suppliers.csv

One row per year and supplier, 1990-2024 (350 rows): Russia, Norway, United States, Algeria, Qatar, Azerbaijan, United Kingdom, Nigeria, "Other and not specified" and "All imports from outside the EU". Columns `imports_mcm` (million cubic metres), `imports_bcm` (billion, one decimal) and `share_of_extra_eu` (%).

### data/eu-imports-by-origin.csv

EU-27 imports from every non-EU partner with a non-zero figure, one row per year and partner, 1990-2024 (498 rows): `partner_code`, `partner`, `imports_mcm` and `share_of_extra_eu`. Partners include Eurostat's residual groups, such as "Not specified" and "Other European countries".

### data/member-state-imports.csv

Each member state's imports by partner, including other member states, one row per year, importer and partner with a non-zero figure (4,045 rows): `importer_code`, `importer`, `partner_code`, `partner` (Total for the member state's total) and `imports_mcm`.

## Caveats

- **Origin is not always known.** Some imports are reported as "Not specified" (in some years more than 50 billion cubic metres), and some countries report none by origin: Austria reports all its 2024 imports, much of them Russian gas, as not specified. Russia's share is therefore a floor.
- **Imports from outside the EU** are the EU-27 total minus imports from the 27 member states, so they include "Not specified" and other residual groups. The EU-27 is the current 27 throughout, so the United Kingdom counts as outside the EU in every year. The EU-27 total also includes gas member states import from each other, which is why shares here use imports from outside the EU only.
- **Member-state file:** each importer has a Total row as well as its partner rows, so don't add them together. Eurostat marks a break in series for Belgium in 2017.

## Source and licence

Source: Eurostat, "Imports of natural gas by partner country" (nrg_ti_gas), annual, million cubic metres, https://ec.europa.eu/eurostat/databrowser/view/nrg_ti_gas/default/table, retrieved 20 December 2026. [`archive/`](https://github.com/datasets/eu-gas-imports/tree/main/archive) holds the SDMX-CSV and Eurostat's partner codelist as downloaded and `sources.json` (URLs, sizes, sha256, date).

Licence: Creative Commons Attribution 4.0 under Eurostat's reuse policy (Commission Decision 2011/833/EU; https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Credit: Eurostat. The data were filtered and reshaped and shares calculated by DataHub; Eurostat is not responsible for these changes or for interpretations of the data.

## Upkeep

Living: a GitHub Actions workflow (`.github/workflows/update.yml`) downloads the table on the 5th of each month and rebuilds `data/`. Eurostat adds each year about a year after it ends and revises earlier years. When the data changed and passes the data gate it is committed to main, and an issue asks an agent to update the figures quoted here. The build stops if the columns change, a partner has no name, or the EU's imports from outside and inside the EU stop adding up to its total. To refresh by hand, run [`scripts/fetch.py`](https://github.com/datasets/eu-gas-imports/tree/main/scripts) and then `scripts/build.py` with Python 3 (standard library only).
