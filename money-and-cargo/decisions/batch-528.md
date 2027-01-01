# Batch 528 decisions: Ireland, company accounts and traffic for 1873 and 1899

146 rows: 47 accounts, 65 shipments, 34 costs. There are no goods rates, fares, staff pay or coal prices, and nothing dated 1880 to 1898. Research stopped at the usage limit after two dense sources.

## Sources

- Board of Trade Railway Returns for 1899 (archive.org op1254157-1001, an open University of Southampton scan): pages 62 to 65 (n80 to n83) for traffic and income, pages 82 to 85 (n100 to n103) for spending.
- Board of Trade Railway Returns for 1873 (archive.org railwayreturnsr00tradgoog, an open Google scan with no "Original from" mark on the pages read): pages 68 to 71 (n88 to n91). This is not the 1880 government railway statistics volume that is off limits.

## Choices

- Figures were read on enlarged page images on January 1, 2027. The title pages were not opened; the years come from the page headings.
- Company names are as printed, without adding "Railway". The same companies appear in batch 025 with that word added.
- Accounts and shipments for 1899 already in batch 025 (Great Northern, Great Southern and Western, Listowel and Ballybunion, Londonderry and Lough Swilly, Midland Great Western) were not repeated. Only new cost rows were added for them.
- fiscal_year_end is filled only where the page prints a date for that company. year is the year of the return, so Londonderry and Lough Swilly for the year ended 31 January 1874 stands under 1873.
- South Clare: page 64 says fourteen months ended 31 December 1899, page 84 says the year ended 31 October 1899. fiscal_year_end is empty and the summary gives both.
- A printed "Deficiency" is entered as a negative net result.
- 1873 shipments are given for ten lines with minerals and merchandise split in both tons and income. Tonnage printed as one figure for two kinds of goods is in the accounts row.
- The number of season ticket holders is cut from the 1873 quotes with "..." because one digit in that column is unsure.
- Repairs are the printed column "Repairs and Renewals of Carriages and Waggons". Track upkeep is not entered: see Sums.

## Sums

- 1899 miles, passengers by class, mineral tons, merchandise tons, wagon repairs: the lines add up to the printed totals, using this batch's readings of the five batch 025 lines. Light railway income and net result also add up.
- 1899 income by line: passenger plus goods plus other income equals the printed total on every line entered, and receipts less spending equals the net result.
- 1899 rates and taxes: 60 short of the printed 111,150. The Londonderry and Lough Swilly figure reads as 100 or 160, so it is left out.
- 1899 track upkeep: main lines come 9 short of the printed 479,622 and the blurred digit was not found, so the column is not entered. Light railway engine costs and traffic costs are also 9 short each and not entered.
- 1873: miles, passengers, mineral tons (512,850), merchandise tons and every income column add up to the printed totals.

## Sites skipped

- archive.org's search inside the 1873 volume returned a server error; pages were found by number instead. One catalogue search was rate limited and two were refused as too long an address. No site barred the browser.
- The 1899 scan (archive.org op1254157-1001) is licensed CC BY-NC-ND 3.0 on its item page, so the checker pass ended with its rows removed. Earlier rows from the same scan are listed in reuse-terms.csv. Do not use this scan again.

## After the check
- 42 records kept, 104 removed. `tools/build.py` must not be rerun for this batch from the old data file.
