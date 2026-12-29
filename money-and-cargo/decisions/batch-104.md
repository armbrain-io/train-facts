# Batch 104 - Mexico, 1870 to 2026, best unused leads

## What was used

- A US diplomatic report of August 1877 on the Mexican Railway (US State Department site): rates, fares, income, costs and tonnage for 1874 to 1877.
- "Geographical and Statistical Notes on Mexico" (title page 1898): yearly income of the Mexican Central with its Pachuca branch and of the Mexican National, and monthly traffic of the Mexican Southern. The years batch 052 already holds for the Central (1885, 1890, 1896) and the National (1889, 1896) were left out.
- The 1941 statistical yearbook, pages 746 to 758: freight loaded and unloaded by station. Only 1941 is used.
- Historical statistics volume, pages 184 to 187: lowest daily wage in mining and in industry.
- The 2005 annual report of the parent of Kansas City Southern de México: carloads and income by product for 2004 and 2005.

## Choices

- Money: the 1877 report and the 1898 book print only $ in the tables used (the other Central table, on page 196, is headed "Mexican currency"), so the currency field says "$ (as printed)". The 1877 income table is in British pounds.
- The 1898 book lumps freight with other income as "miscellaneous receipts" for the Central and the National, so freight income is left empty. For the Central, the page before (196) prints another table with freight income and slightly different totals; the 1895 totals are 100,000 apart. Both totals are kept as facts and named in the summaries.
- The wage tables move in very smooth steps between a few years with round figures, which looks like filled-in estimates. Only years with round figures were used. They are not railway wages. The second half of each table (pesos of 1900) was not used.
- Station figures cover four railways together and full carloads only.
- Railway charters printed in the US diplomatic report of January 1879 were read but not used: the maximum rates belong to contracts that Congress had not approved.
- `tools/build.py` was not changed.

## Totals checked

- Mexican Central 1881 to 1895: every column and every row adds up.
- Mexican Southern 1893 and 1894: every column adds up. Passenger and freight income are less than total income; the page does not explain the rest.
- Mexican National 1873 to 1895: passengers, passenger income and tons add up. Miscellaneous and total receipts add up to 11,000 more than the printed totals. The 1890 row and the bottom line are each 10,000 out across. 1890 is not used.
- Mexican Railway 1874: passengers plus freight give £460,515 10s 3d against a printed total of £469,515 10s 3d. The printed cost share (52.18 per cent) fits the printed total. The other two years add up. Passenger, mileage and tonnage tables add up. The fares by class add up to more than the passenger income printed above them; the class totals are kept as conflicting facts for 1875 and 1876.
- 1941 yearbook: the 1941 station figures add up to the printed state figure for the maize, wheat, beans, sugar, coffee and ore rows used. For wheat to Monterrey, the printed Nuevo León stations add up.
- Kansas City Southern de México: products add up to the printed totals in both years.

## Sites and pages skipped

- No site refused the browser or the page fetcher in this batch, and no human check came up.
- repositorio.colmex.mx and www.gob.mx came up in searches and were not opened, because batch 053 met a CAPTCHA and a refusal there.
- The Wisconsin library pages in the search results were not opened, because batch 052 was refused there.
- The 1994 and 2005 yearbook files named in earlier leads hold only the first 80 or so pages; the railway tables are in later parts whose addresses were not found by search.
- Yucatán 2009 freight by product was read (four products add up to 773,906 tonnes) but not entered, because no page read there names the country.
- Revista de Estadística, March 1950, page 324 (May and June figures by company) was read but not used: its heading says only "1948-1949".

## Gaps

- No fuel, tie, rail or repair costs, and no railway wages. No rows for the 1910s, 1920s or 1970s to 1990s.

## After the check
- 91 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 12 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
