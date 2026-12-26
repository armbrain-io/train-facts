# Batch 315: second check of batch 016 (Texas, 1836-1889 except 1861-1865)

No new records. Every cited page of batch 016 was reopened as a page image, and the amounts were read zoomed or on a clear full page.

## Compared
- All 100 records: amount, railroad, year, kind of year, place, unit, currency, quotes and summaries. No printed figure had been misread.
- Added up: every accounts year taken from the Poor's Manual tables, plus the 1878 cotton list, the cattle list and the 1884 car loads. Average rates and fares for the three lines with yearly tables, and for the Houston and Texas Central, were recalculated from earnings and miles. Where they differ from the print it is by 0.01 cent.
- Mismatches in the print, beyond those already in batch-016.md: International and Great Northern 1883 parts add to one dollar less than the total. Houston and Texas Central 1888 expense lines add to $2,359,949.23, printed total $2,359,947.73.
- Duplicates: railroad, year and item were checked against all other batches. None found. Batch 109 uses the same 1882 state report but other pages and counties.

## Changed
- 77 country quotes were headings that named no state or country. They now name Texas.
- Six rows of town, farm and sawmill pay moved from wages to costs as everyday prices, with new COST IDs.
- Three rows from the railroad president's addresses now have a year, from the dates on the cover.
- `RATE-016-015`: the kind of rate is now empty, because the page only says "freight charges".
- International and Great Northern accounts: the page before the table says the leased Galveston, Houston and Henderson line is not included. Added to four summaries.
- Smaller summary and quote fixes, and one game note that called a line narrow gauge without a row to show it. All are in batch-315-check.csv.

## Notes
- Texas and Pacific 1881 figures are for the year ending May 31. That year is not used.
- The Lone Star guide prints no date for its prices. Its officers page mentions the season of 1878-'79.
- Reuse: the archive.org records of the seven scans show no non-commercial, share-alike or no-copying terms. One carries the Public Domain Mark, two say not in copyright, one says no known restrictions and three state no terms.
- Batch 109 still has seven rows of general local pay in its wages file (`WAGE-109-001` to `WAGE-109-007`). They were not touched here.
- `tools/build.py` must not be run for batch 016 or 315.

## Wage rows moved (26 December 2026)
- Seven general local pay rows were not railway pay. They are now everyday prices in the costs file (new COST numbers; the WAGE numbers are retired).
