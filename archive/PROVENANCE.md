# Provenance

Retrieved 23 December 2026 with `python3 scripts/build.py --save-raw`, User-Agent `DataHub (+https://datahub.io)`. No key or login. Data to November 2026.

| File | URL | Last modified (server) | sha256 |
| --- | --- | --- | --- |
| All_Country_Data.xlsx | https://www.policyuncertainty.com/media/All_Country_Data.xlsx | 10 December 2026 | 6183c14b3e067e70aa059fafe42a596272898ea06a467a28f9acbf7bbf747b64 |

Landing page: https://www.policyuncertainty.com/all_country_data.html ("updated only once per month").

Licence: the footer of the home page, the all-country page, the global page and each country page checked says "This work is licensed under a Creative Commons Attribution 4.0 International License", linked to https://creativecommons.org/licenses/by/4.0/. No country page checked states terms of its own; the all-country page asks users to cite the authors of each series. No consent notice on the home page. robots.txt: none (404).

Estimated values: the workbook marks them only by a yellow cell fill ("Yellow-highlighted entries are imputed following the method described in Davis (2016)"). For China the footnote adds "Hybrid China is constructed by smooth splicing together rescaled SCMP and Mainland Data"; the yellow China cells are 1997 to 1999. `scripts/build.py` turns the fill into the `estimated` column.

The `Mainland China` column equals `China` from January 2000, so it is not repeated in the data.

## Cross-check

The country columns were compared with the source's own country files on 23 December 2026. All common months match within 0.5 for the US, Canada, India, Russia, Australia, Japan, Singapore, Germany, France, Italy and the UK (European file). Two countries have a different series on their own pages: the UK's 11-newspaper index (record also July 2016, at 558) and Spain's older two-newspaper index in the European file (record April 2025, at 529, against May 2020 in the series used here).

## Ireland's author

The workbook's note credits Ireland to Zalla. The figures are Jonathan Rice's: all 492 counted months (January 1985 to December 2025) match his file `media/Ireland_Policy_Uncertainty_Data_Rice.xlsx` within rounding, while Zalla's file differs in nearly every month and ends in April 2023. Cite Rice (2023), "Economic Policy Uncertainty in Small Open Economies: A Case Study of Ireland", Economic and Social Review 54(4).
