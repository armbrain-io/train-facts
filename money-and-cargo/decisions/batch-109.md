# Batch 109 - Texas railroads, from the best unused leads

## Sources

- Texas state report of 1882, The Resources, Soil, and Climate of Texas (archive.org scan from Cornell University Library): freight costs, farm pay, prices and goods received. Batch 016 used three county pages; this batch used other counties.
- First annual report of the Railroad Commission of Texas, 1892 (archive.org): pay on two more railroads in 1891, and the Texas and Pacific's account of supply prices around January 1873. Batch 017 used pay on other lines.
- Federal railway statistics for 1950 (archive.org scan from the University of Florida): accounts, average earnings and taxes of 12 lines. Batch 018 used 1938, 1944 and 1953.
- US labor bureau bulletin 418 of October 1926 (St. Louis Federal Reserve bank site): Houston food prices for 1925. Batch 018 used Dallas for 1924.

## Sites and sources skipped

- The Portal to Texas History was not opened: earlier batches met its robot check. That closes off its Texas Almanacs and newspapers.
- Texas Almanac for 1858 (archive.org, texasalmanacand00kinggoog): opened, a few county pages looked at. The scan is stamped "Hosted by Google" and comes from the University of Michigan library, so it was left alone to stay clear of the rule on such scans. Nothing from it was used.
- US labor bureau bulletin 540 (union pay, May 1930): its street railway table lists no Texas city, and its train crew pay is for "Western railroads" without naming Texas, so nothing was used.
- The word search inside archive.org books failed with a server error for both books tried, so pages were found by reading.

## Choices

- Figures from the 1882 report have no year, because the county pages do not date them. The summaries say so.
- Where the page prints a range, the low end is the amount and the high end is in the summary.
- "Per hundred" is kept as printed where the page does not add "pounds".
- Angelina County's freight charge to Galveston was left out: the page says its railways were still being built, so it is not a railroad rate. Farm pay there was left out because the type is broken.
- Galveston cotton receipts are filed with no railroad. The table does not say how the cotton arrived.
- Average earnings per ton-mile and per passenger-mile are filed as averages, not prices.
- The Burlington-Rock Island row covers five months only, to May 31, 1950. Its averages were not filed as rates or fares.
- The 1891 pay of clerks and trainmen on one more line (printed page 196) was left out: figures such as 24 cents a day for enginemen look like a share of pay split between linked companies, and the page does not explain them.
- The Texas and New Orleans page also prints 4 42 a day for carpenters, far above its machinists at 2 31. It was left out as a likely misprint.

## Checks

- Freight, passenger and other revenue add to the printed total for all 12 accounts of 1950, and the three expense columns add to total operating expenses for all 12.
- Average earnings were checked by division for all lines. All agree but one: Texas & New Orleans passenger earnings work out at 2.26 cents and the page prints 2.25. The printed figure is kept and the summary says so.
- Monthly Houston prices for eggs, coffee and round steak average to the printed yearly figures.
- The errata page of the 1882 report was read. None of its corrections touches a figure used here.

## Gaps

- Nothing was found for the 1850s, and only one cotton figure for 1860.
- No cattle rate or cattle shipment was found in the pages read.

## Independent check

- The other figures were read again on the scans and all numbers matched. The changes are in batch-109-check.csv.
- The 1892 railroad commission report (archive.org, `annualreport00texagoog`) is a Google scan hosted openly on archive.org, with Google's usage notice on its first leaf. It is used: the dataset bars only HathiTrust copies (marked "Original from" a library), because HathiTrust refuses this browser. The checker first removed its 17 rows; they were restored and checked again.

## After the check
- 90 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Wage rows moved (26 December 2026)
- Seven general local pay rows were not railway pay. They are now everyday prices in the costs file (new COST numbers; the WAGE numbers are retired).
