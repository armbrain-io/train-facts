# Batch 076: United States, 2000 to 2026

Adds to batches 013 and 018. No railway, year and item is repeated.

## Sources read

- Union Pacific 2014 Fact Book: yearly figures 2011 to 2014, cars and average income per car by cargo.
- Burlington Northern Santa Fe (BNSF) Form 10-K for 2003 on sec.gov: 2001 to 2003.
- Alaska Railroad: annual reports for 2005 and 2024, freight tariffs 3001-E and 4105-AJ (both effective January 1, 2026), and a notice of proposed fares for summer 2017.
- South Shore Line fare table of July 1, 2025.
- Bureau of Labor Statistics, wages of locomotive engineers, May 2023. Railroad Retirement Board, Table D5, 2013.
- Amtrak ridership table for fiscal 2019.

## Choices

- Income per car is an average, never a posted price. Tariff rates are published rates.
- The 2017 Alaska fares come from a notice that proposes them. Every summary says so. Whether they were adopted was not checked.
- The South Shore table prints no money sign, so the currency field is empty.
- The inside pages of tariff 3001-E are headed 3001-D. The title page says 3001-E and every page read says effective January 1, 2026.
- Alaska rates from Seattle: the routing pages of the tariff were not read, so the summaries do not say how the cars travel.
- Union Pacific prints no expense total in the pages read, so running cost is empty and operating income is in the summary.
- Alaska Railroad income includes grants, as printed in its totals. Riders and tons for 2020 to 2024 come from charts with printed numbers. The tons by cargo have no printed numbers and were not used.
- Amtrak prints fiscal 2019 as FY19; the year is written out.
- Employee pay from the Railroad Retirement Board is the average for all employees, not only those with 12 months of work.

## Sums checked

All agree: Union Pacific cars and income by quarter and by cargo (2013, 2014); BNSF income, cars and expenses (2001 to 2003); Alaska Railroad income, expenses and net result (2004, 2005, 2022 to 2024; the list of expenses for 2024 only); Railroad Retirement Board employees; Amtrak riders by group.

## Sites skipped

- rosap.ntl.bts.gov (Class I Railroad Statistics, 2010): the browser only downloads the file, so the page could not be read.
- up.com 2005 fact book: page not found.
- rta.org: the 2006 tie cost study is gone (page not found); a 2013 market article was refused to the page finder (client error).
- metra.com and metrarail.com: the 2019 fare booklet leads to the home page, the January 2024 chart is not found, and the February 2024 booklet was refused to the page finder.

## Gaps

No everyday prices, no tie or rail prices, no short line income per carload after 2001, no Class I totals after 2009.

## After the independent check

- Removed COST-076-008, 009 and 010 (Tennessee tie, rail and scrap prices): tn.gov refused the browser (403) on the recheck.
- Union Pacific's coal group includes petroleum coke; the summaries now say so.
- Neither the South Shore Line fare table nor Railroad Retirement Board Table D5 prints the name of the country. The money for South Shore stays empty.
- All changes are in batch-076-check.csv.

## After the check
- 92 records kept, 3 removed (the source refused the checker). `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
