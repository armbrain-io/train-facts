# Batch 045 - India, 1948 to today

- Sources, all read on the page: the government's Statistical Abstract for 1953-54, 1978 and 1998 (page images on archive.org), Economic Survey tables for 1999-2000, 2006-07 and 2025-26, the railway statements in the 2026-27 budget, and the Seventh Pay Commission report.
- Where the scans come from: archive.org says the 1953-54 book is from the Bureau of Applied Economics and Statistics, Government of West Bengal, and the other two are from the Central Secretariat Library, Government of India. The archive.org record dates the 1998 book 1987; the page foot prints "Statistical Abstract, 1998".
- Money: rupees, annas and pies up to the mid 1950s (16 annas to the rupee, 12 pies to the anna), then rupees of 100 paise. The 1978 book prints older years in paise; those are kept as printed there. Nothing was converted.
- "Indian rupees (thousands)" means the printed figure is in thousands of rupees. A crore is 10 million. Indian comma grouping is kept: 2,72,80,94 thousand is 2,728,094 thousand.
- Rates and fares are averages the railways worked out, not tariff prices. No published tariff was found on an open site.
- Years such as 1953-54 are kept as printed and the year end is left empty.
- The 1978 table still says "3rd class" after 1974, when it was renamed second class; the row says so.
- Quotes join a column heading to a row; "..." marks what was left out.
- For salt, sugar and the 1975-76 cargo rows the source covers rail and river together. That is in the railroad field and the summary.
- Miners' pay and wholesale grain prices are yardsticks, not railway pay or shop prices.
- Pay Commission page: the old trackman scales print no date, currency or period, so those fields are empty.
- The build script did not know the marks "paise", "paisa" and the rupee sign. They were added from the data file, not in the shared script.

## Total checks
- 1948-49 to 1997-98: gross earnings less working expenses equals the printed net for every national row used (1990-91 is one crore out, from rounding).
- 1965-66: the summary table prints expenses as 5,683,410; the accounts table prints 5,863,410, which fits gross less net. The second is used.
- 1953-54 broad gauge: the five zones add to the printed totals for passenger and goods earnings.
- Salt 1953-54 and 1948-49 add to the printed totals. Sugar 1953-54 adds to 20,395 against 20,394 printed.
- 2024-25: the cargo tonnes add to 1,614.90 and the goods revenue lines add to 171,163.15, both as printed.

## Left out on purpose
- Average goods rate for 1952-53 and 1953-54 (11.2 and 11.3 pies): both carry a mark whose footnote says "Suburban only", which makes no sense for goods.
- First and second class fares for 1953-54: the two figures look swapped (first class cheaper than second).
- 1993-94 working expenses print as 151422 crore, a misprint. The year was not used.
- Zone rows for 1997-98: the names in the printed table have slipped against the figures.
- The December 2025 fare change (press release 2208532): it gives only the size of the rises, not fares.

## Sites skipped
- eparlib.sansad.in and eparlib.nic.in (parliament library, all railway budget speeches): the browser could not connect. The page fetcher gave summaries only, so nothing was used, and copies on archive.org were not opened.
- indianrailways.gov.in: the browser could not connect. This holds the Year Books and annual statements.
- indianlabourarchives.org: the domain is now a parked page.
- dspace.gipe.ac.in, HathiTrust and the World Bank repository were not opened, as instructed.

## Gaps
- Little pay by railway job, and none that is dated. No published tariffs or station-to-station fares. Nothing on fuel, water, ties or taxes. No metro or hill line on its own, no milk trains, no tea. Tonnages by cargo for the 2000s and 2010s were not taken.

## Checker notes
- The 1998 book: archive.org says 1987, but the page foot prints "Statistical Abstract, 1998" and the columns run to 1997-98. The printed page is trusted.
- 1960-61 passengers: the classes as printed add to 1,633,886 thousand against 1,613,886 printed. The printed total is used. 1976-77 classes add to 20 thousand more than the total.
- Narrow gauge 1953-54: the passenger rows add to 30,074 thousand against 30,075 printed.
- 2020-21 and 2024-25 goods rates: earnings divided by paying tonne-kilometers in the same table give about 162.9 and 176.3 paise against 160.8 and 173.3 printed. The printed figures are kept and the rows say so.

## After the check
- All 97 records kept; 23 changed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.

## Moved to batch 401 (28 December 2026)
- 6 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
