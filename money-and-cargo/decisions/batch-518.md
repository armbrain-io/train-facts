# Batch 518 decisions: Britain and Ireland, 1850s and 1860s (seven companies in the 1867 commission returns)

144 records: 123 rates, 17 fares and 4 extra charges. All numbers were read on page images on January 1, 2027.

## Source

- Royal Commission on Railways, Appendices to Evidence, Vol. II, Returns from Railway Companies, printed 1867 (archive.org item B-001-002-977). The pages read say only "Digitized by Google", with no "Original from" line.
- Title page (n5) and index (n7), then: South Devon pages 262 and 263 (n278, n279); Londonderry and Loughswilly page 368 (n384); Waterford and Tramore page 372 (n388); Redruth and Chasewater page 461 (n479); Forth and Clyde Junction pages 503 and 504 (n521, n522); Highland pages 505 to 507 (n523 to n525); Monkland pages 510 and 511 (n528, n529).

## Choices

- Only the Inquiry 9 tables print years, so only their rows are dated: 1865 for four companies, plus 1853 for Waterford and Tramore and three 1856 rows for Forth and Clyde Junction. All other rows have an empty year and the summary says so.
- rate_kind is "average" for the Inquiry 9 rows, whose heading asks for average rates, and empty elsewhere. The flat Waterford and Tramore charges are called a "terminal rate", so their rate_kind is empty too.
- Country is "Britain", as in earlier batches. The index page lists these companies under "Scotland" or "England and Wales".
- Company names follow the page: "Londonderry and Loughswilly" in the return, "Londonderry and Lough Swilly" in the index. "Cropolites" is the page's spelling.
- Timber on the Forth and Clyde Junction uses the 1856 column, because the labels "Steelyard weight" and "Measurement" are printed only there.
- Goods classes on the Highland table print no "per ton", so the unit is only "mile".
- The Monkland dues and wagon delay charge are in costs as tolls. The crane and wharf charges print no unit.
- The Monkland totals used (4 rows) equal the toll, wagon and engine charges added together.

## Conflicts

- Highland third class: 1¾ pence in the 1865 column on page 507, above second class (1½). The fares table on page 505 prints a lower average and a legal maximum of 1½. The 1¾ is kept as printed; the page 505 figure was left out because its fraction is not clear.
- Monkland free time for wagons: 12 hours on page 511, 24 hours on page 510. The row uses page 511.

## Left out

- Manure, hay and mangold wurzel on the Londonderry and Loughswilly: a rate is printed, followed by "None carried".
- Forth and Clyde Junction: parcels at "1½ per lb." for 10 miles, which does not fit the parcels table on page 503; iron castings and goods classes 1, 3, 4 and 5, printed as double fractions; the 3-shilling half truck from Stirling to Gargunnock, because page 503 appears to print a 5-shilling minimum for a half truck.
- South Devon rates in the company's own trucks (page 262) and the Highland parcels tables were seen but not used.

## Gaps

- No large English company is covered. Pages not listed above were not read.

## After the check
- 144 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
