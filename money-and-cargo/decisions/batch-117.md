# Batch 117 - British Guiana, Puerto Rico and Fiji, 1897 to 1962 (nothing found for the Dominican Republic or Haiti)

## Sources used (read on the scanned page in the browser)
- Transport and Harbours Department (British Guiana), Annual Report 1962, parliament.gov.gy: PDF pages 2, 3, 7, 8, 9, 17, 20, 22, 34, 35 and 39.
- Report on the Island of Porto Rico, US Special Commissioner, October 6, 1899, archive.org item reportonislandof00unit: title page and printed pages 38, 39, 48, 157, 158, 174, 175 and 176.
- Bulletin of the Bureau of Labor no. 61, November 1905, FRASER: printed pages 820, 832 and 833 (PDF pages 102, 114 and 115).
- The Cyclopedia of Fiji, archive.org item cyclopediaoffiji00cycl: printed page 250. Its title page was not opened, so no publication date is stated.

## Choices
- British Guiana money is "$ (as printed)": the report does not name the dollar. Appendix IV and the repairs table print no money sign, so the currency quote comes from other tables of the same report.
- British Guiana accounts for 1953 to 1960 come from the ten-year table (whole dollars); 1961 and 1962 come from the detailed statements (dollars and cents). The report calls the 1962 results provisional.
- Deficits are printed without a sign under "Deficit"; they are entered with a minus, so those rows use the "_words" switch.
- Commodity tonnage is printed as tons.hundredweight (712.5 is 712 tons 5 hundredweight). Both years add up to the printed totals only when read that way. The quantity is kept as printed, the unit is "other: tons.hundredweight" and each summary explains it.
- "Lime & Manure" and "Sundries" are left out of the cargo rows, and so are 1962 coal and wood (under half a ton each).
- Total goods receipts by cargo are higher than goods receipts in the accounts because, as the table's note says, they include through traffic on the Berbice Ferry.
- The report's average receipt per ton of goods is left out: dividing its own receipts by its own tons does not give the printed figure. The average receipt per passenger journey is left out for the same reason (1961) and because the unit is not printed.
- Fuel and water are whole-year totals, not unit prices; per_unit is empty because the table prints none.
- Puerto Rico rates and fares have no year: the pages do not date them. The report is of October 1899. Only the Yauco hearing is dated (March 6, 1899).
- In that report the "$" of the railroad pages stands for pesos (the first-class fare is 4.95 under "Pesos" on one page and "$4.95" on another). The currency stays "$ (as printed)" where only the sign is printed.
- rate_kind is empty for Puerto Rico: the pages do not say published, paid or average.
- Fares have no per_unit where the page prints none.
- Wages of 1905 are for "Street railway and electric lighting" firms, given only by number and town. The table itself has no year; page 820, which introduces it, says 1905.
- The Fiji figure is "over 2,400 tons", given as the largest crushing of the estate; the page says the cane goes by tram.

## Checks
- Cargo table: 13 rows of 1961 add up to 52,591 tons 18 hundredweight and $144,855.75; 14 rows of 1962 add up to 54,957 tons 17 hundredweight and $158,702.93. Both match the printed totals.
- Receipts for 1961 and 1962 add up to the printed totals on both lines. Locomotive running expenses add up for both lines and both years.
- Passengers 1954 to 1962 add up to the printed totals; 1953 is 8 short of the printed total.
- East Coast deficit for 1953 is printed as 552,274; the two figures beside it give 552,374. A few other deficits differ by 1 or 2 dollars.
- The 1962 total for all passenger receipts is printed as $1,018,948.81 in one table and $1,018,984.81 in others; the line figures used add up to the second.

## Gaps
- Dominican Republic and Haiti: no open page with railroad rates, fares, pay or accounts was found. The Haiti 1926-27 receiver's report and the 1892 Haiti handbook give no railroad traffic or charges on the pages looked at.

## Sites and sources skipped
- parliament.gov.gy, annual report for 1967: the page fetcher got a client error. Not opened in the browser.
- search.library.wisc.edu (US commercial relations volumes): "Browser not allowed" in the page fetcher. Not opened.
- HathiTrust and core.ac.uk results were not opened.

## After the check
- All 98 records were read again on the scans. 98 kept, none removed. Every change is in batch-117-check.csv.
- The four Puerto Rico class rates printed as "a ton per mile" have no unit now: the page's own charges for 100 km fit only per kilometer.
- The railroad wage table for 1897, 1902 and 1905 in the 1905 bulletin was missed in research; it is in leads-117.csv.
- `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## After the check
- 98 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
