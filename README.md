UK net migration fell from 944,000 at its peak to 77,000 in the year to June 2026, and Canada's from 1.1 million to 150,000; all three countries surged after the pandemic and then fell back. Net international migration to the United States, the United Kingdom and Canada: people arriving minus people leaving, for each 12 months to June, with rates per 1,000 people. Annual series from 2011 (US), 2012 (UK) and 1972 (Canada), plus rolling UK figures by nationality and quarterly Canadian components.

## What stands out

All three countries saw a migration surge after the pandemic, and all three have since seen it collapse. UK net migration peaked at 944,000 in the year to March 2023 and fell to 77,000 in the year to June 2026. Canada's fell from 1.1 million in the year to June 2024 to 150,000 two years later. US net international migration fell from 2.7 million to 1.3 million in the year to June 2025. At the peak Canada was adding 27 migrants per 1,000 people a year, more than three times the US rate.

## Data

- `net-migration-annual`: one row per country and year to June: net migration, end-of-period population and net migration per 1,000 people.
- `uk-rolling-by-nationality`: ONS rolling 12-month estimates each quarter from the year to June 2012, with immigration, emigration and net migration for British, EU+ and non-EU+ nationals.
- `canada-quarterly`: Statistics Canada quarterly components from July 1971: immigrants, net emigration, net change in non-permanent (temporary) residents and their sum.

## Coverage and method

Each agency measures migration its own way, so compare trends and rates, not exact levels. US figures are Census Bureau estimates of net international migration from two vintages: 2011–2020 from Vintage 2020, 2021–2025 from Vintage 2025, which revised the earlier method; the US series ends in June 2025 because Vintage 2026 is not yet out. The Census Bureau's own projection of about 321,000 for the year to July 2026 is not included. UK figures are ONS long-term international migration (people moving for at least 12 months), rounded to the nearest 1,000; estimates from the year to March 2025 on are provisional and will be revised. ONS changed its method in 2021 and advises caution when comparing estimates before and after June 2021 (and not comparing British nationals' figures across that date at all). Canadian net international migration is immigrants minus net emigration plus the net change in non-permanent residents, Statistics Canada's own definition; it includes temporary workers, students and asylum claimants. Canadian figures for 2025/26 are preliminary and for 2023/24 and 2024/25 updated, as Statistics Canada labels them. Rates use the population at the end of each period.

Run `python3 scripts/build.py` (needs openpyxl) to rebuild the CSVs from the source files in `archive/`. This is a frozen snapshot retrieved on 13 December 2026.

## Source and licence

- [US Census Bureau population estimates](https://www.census.gov/programs-surveys/popest.html), Vintage 2025 and Vintage 2020: public domain (works of the US federal government).
- [Office for National Statistics, Long-term international migration, provisional: year ending June 2026](https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/internationalmigration/datasets/longterminternationalimmigrationemigrationandnetmigrationflowsprovisional) and [UK mid-year population](https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationestimates/timeseries/ukpop/pop). Source: Office for National Statistics licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
- Adapted from Statistics Canada, [Table 17-10-0008-01](https://doi.org/10.25318/1710000801-eng), [Table 17-10-0009-01](https://doi.org/10.25318/1710000901-eng) and [Table 17-10-0040-01](https://doi.org/10.25318/1710004001-eng), reference periods 1946 to June 2026, released 23 September 2026 and retrieved 13 December 2026, under the [Statistics Canada Open Licence](https://www.statcan.gc.ca/en/terms-conditions/open-licence). This does not constitute an endorsement by Statistics Canada of this product.

Compiled by DataHub.
