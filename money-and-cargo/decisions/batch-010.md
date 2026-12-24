# Batch 010: United States, 1930 to 1939, outside Texas

74 records: 6 rates, 12 fares, 10 wages, 11 costs, 13 accounts, 22 shipments. One game-notes row.

## Sources

- Statistical Abstract of the United States, 1939 and 1934 editions, scans on FRASER. Most rows come from these.
- Commercial and Financial Chronicle, February 4, 1933, page 830, for company accounts.
- Fare table on a 1939 Chicago & North Western timetable scan.

## Choices

- National figures cover all Class I roads and so include their work in Texas. No Texas company, place or state row is used.
- The fare table scan prints neither the year nor the railroad. Both come from the hosting page, which says "January 1939 public timetable" under Chicago & North Western. Each fare says so, and the year and railroad fields link to that page.
- The fare table calls its fares approximate. Berth and seat charges come on top of the ticket and are marked as space charges, not trip fares.
- The mark in front of "Los Angeles" on the fare table points to a note on intermediate class fares, and "(F49.90)" is that kind of fare. The mark cannot be typed, so the row quote starts at the name. "E" beside the Denver berth points to a summer round-trip offer; that berth is not used.
- The three per-mile fares and all six freight rates are averages (income divided by work done), not posted prices.
- Chronicle company rows: "From Jan. 1" in the December table is taken as the calendar year. Running costs are not printed there, so the field is empty. "Net after rents" is used for the result. The paper prints a long dash for a loss; the quotes keep it and the values use a minus sign.
- Pullman: the result is the table's "Operating income", as in batch 009. The 1932 and 1933 deficits are in italics and hard to read, so those years are not used.
- Railway Express 1932: the final result is a deficit of 5 thousand, printed with a footnote mark and no minus sign. It is in the summary and the field is empty.
- Rails, ties and equipment upkeep are yearly totals in thousands of dollars, not unit prices.
- Wages by job group are average straight-time pay for 1938. The daily and hourly groups are kept apart as printed.

## Totals

- Freight by group: the seven parts add up exactly to the printed total for 1930, 1931, 1932, 1933, 1937 and 1938.
- Farm products 1932 (17 lines) and mine products 1932 (13 lines) add up exactly to the printed totals.
- Class I accounts: income parts add up for 1930, 1932, 1933 and 1938, and income minus costs matches the printed net.
- Rails and ties 1937: the three districts add up to the printed totals.
- Average hourly pay matches total pay divided by total hours for 1930, 1932, 1933 and 1938.
- Pullman 1937: income minus costs gives 7,546 and the table prints 7,547. Not used in a row.
- Class I accounts here are not the same as the "all roads" figures in table No. 471, which include smaller roads.

## Second check

All 74 records were compared with the scans again. The 1932 automobiles (2,317) and rails (419) figures are right: the 32 lines of manufactures for 1932 add up exactly to the printed 143,682. Taxes, wages by job group and 1932 wheat were zoomed and match. Changes are in batch-010-check.csv.

## Skipped and missing

- UtahRails timetables of 1931, 1935 and 1937: the browser got a "not found" page for the 1931 file; the others were not tried in the browser.
- The National Park brochures would not open in the page finder and were left.
- Missing: posted freight rates by route and cargo, fares from the slump years by class, fuel and water prices, insurance, farm day pay, a night's lodging, from-and-to shipments, 1939 railroad accounts, and company accounts after 1932.
- No source read here names the cause of any change.

`tools/build.py` must not be rerun for this batch from the old data file once it has been checked.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.


## Third check (tighter quote rules)

All 74 records were compared with the scans again and every number matched. The six freight figures no longer say "average": the page prints freight revenue per ton-mile, so rate_kind is empty. Country quotes now come from the section headings, title pages or a printed state name. The Chronicle rows no longer explain "Net from railway" and "Net after rents", because the page does not. per_unit is empty for the yearly rail, tie and repair totals. Changes are in batch-010-check.csv.
