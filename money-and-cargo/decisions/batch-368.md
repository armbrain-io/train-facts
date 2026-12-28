# Batch 368 decisions

- Area: Romania and Bulgaria, 1860 to 2026, thin decades.
- Sources: German Reich yearbooks of 1926, 1930 and 1939 (Mannheim scans), the West German country report on Romania of 1986, and two reports of the Bulgarian state passenger train company (for 2021 and for 2023).
- The build script does not know the Bulgarian signs for leva. They were accepted for this run only, without changing the shared script.
- The four company account rows carry the word flag because losses are printed in brackets, not with a minus sign.
- Bulgarian passenger company: "revenue" is total income, state money included. "Passenger revenue" is the line for carriage of passengers, which counts state compensation for reduced fares. The cost lines were added up for all four years and match (2022 is off by 1 thousand). The 2023 figures are marked unaudited. 2020 comes from the comparison column of the 2021 report.
- Average fare 2020 and 2021: the page prints only "Lv" as the unit. Income divided by passenger-kilometers gives the printed figure, so the summary says what it is and the per-unit field is empty.
- Power and fuel prices are for the whole company. The part of the 2023 report on the state contract prints higher power prices (383.64 and 670.80 leva), which fit the price with the network fee added; they are not used.
- Staff cost for 2020 is printed as 113,234 on one page and 113,220 on the next; it is not a record.
- No pay row: the reports give no average pay for the company, only total wages and staff numbers.
- 1937 for Romania is already in batch 066. The 1939 yearbook prints other passenger and freight income for that year (3,240 and 8,022 million lei, against 3,025 and 7,295 in the 1941 edition) with the same total. The 1938 row says so.
- Bulgaria 1938 is already in batch 066, which left out the surplus because its scan is cut. The 1939 yearbook prints + 386.6 million leva.
- Split years are written as printed (1921/22, 1926/27), as in batch 066.

## Skipped
- cfr.ro and cfrcalatori.ro (Romanian track owner and passenger company): their terms forbid copying and commercial use without written permission.
- reports.appk.government.bg (Bulgarian state company reports): refused the browser (403).
- p1.bdz.bg (Bulgarian freight company accounts): client error.
- old2.rail-infra.bg: its rules for automated reading could not be read.
- "Rumania in 1900": permission denied; already barred.
- BDZ group plan 2015-2022 on the Bulgarian transport ministry site: the page is gone (not found), so nothing was taken from it.
- "A handbook of Roumania" (1920): word search for railway and freight showed no fares, rates or railway accounts.
- BDZ special trips tariff: a draft without prices. The BDZ freight tariff page prints no prices.

## Gaps
- No freight rates, no railway pay and no fares between places were found. 1860 to 1920, 1940 to 1974 and 1984 to 2019 stay as thin as before.

## After the check
- 94 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
- p.bdz.bg gave the page fetcher an error on its home page, but every cited report opened normally in the browser. Rows kept; no new use of the site.
- Mannheim University Library marks its yearbook scans Public Domain, so they are not listed in reuse-terms.csv.
