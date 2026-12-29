# Batch 004 - United States, 1866-1869, outside Texas

- Paper and gold: each summary says gold, gold-equivalent or "not stated". The 1898 USDA bulletin reduced paper amounts to gold (its page 10, archive.org leaf n13), so its 16 rate rows are gold-equivalent. Never compare them directly with the Pennsylvania Railroad's own 1868 average. Four cost rows give the yearly paper price of a gold dollar; they use the kind "everyday price" because no listed kind fits.
- The bulletin converted its per-railroad table with averages for years ending September 30, but its grain table with calendar-year averages. The four gold-dollar rows are the calendar-year set.
- Wages come from the 1934 BLS bulletin 604, which does not say paper or gold for these years. Railroad jobs there cover Massachusetts only.
- Through fares New York to San Francisco (FARE-004-002 to 007) were removed by the checker: the only source is a website copy of typed notes that dates the letter 1889 though it is addressed to the company's president of 1869. The two local fares kept (FARE-004-008 and 009) come from the same copy, but under a timetable dated December 6, 1869; no scan backs them.
- From the December 1869 timetable on the same page, Omaha to Fremont ($13.60) was left out because it looks too high beside the other fares, and Omaha to North Platte because the site prints "$2l.80" with a letter l.
- California pay and flour prices come from "The New West", page 52. The page is undated, so the year is empty. Only the servant's pay and the flour are stated to be in gold. Pay given as a range was left out.
- Prices quoted as a range are recorded at the low end; the item name and the summary say so. Philadelphia prices are trade prices, not shop prices. Corn and oats were left out because the build script does not accept "c." as proof of cents.
- Individuals named in the North Carolina ledger are left out of the quotes.

## Totals checked

- Lehigh Valley 1867, iron trade table: the tons add up, but the revenue rows add to $176,179.86 and the printed total is $136,179.86. The rows are recorded as printed; one row or the total is wrong.
- Lehigh Valley 1868, coal by region: the 1868 column adds up. The 1867 column is 450,000 short because Hazleton is printed 271,323; the printed increase implies 721,323. No 1867 region figure is recorded, but the 1868 Hazleton quote shows the misprint.
- Lehigh Valley 1868: page 4 gives receipts of $4,465,401.90, page 8 gives $4,270,649.70, with the same expenses. Page 4 is used and page 8 is in the summary.
- Pennsylvania Railroad 1868: the newspaper scan is blurred. The figures recorded are confirmed by the next year's report, which prints the 1868 receipts, passengers, average charges and the changes by source, and by the printed cost of 68 8-10 per cent of receipts. Expense rows as read add up to within 2 cents of the printed total.
- Pennsylvania Railroad 1869: expenses add up. The earnings rows as read come to 5 cents more than the printed total, probably a blurred digit in the emigrant line, which is not recorded.
- Western North Carolina wood account: $1,377.00 on page 17, $1,367.00 on page 16. The entries as read add to $1,376.90.

## Not found or skipped

- No full Union Pacific or Central Pacific accounts, no Crofutt fare table, no hotel or board prices, no bread, no rails or ties by unit price.
- mass.gov "1868 annual report" is the state auditor's, not the railroad returns. The Union Pacific report found covers 1870 only. Two 1869 issues of the Commercial and Financial Chronicle did not load in WebFetch and were not opened in the browser. University of Wisconsin pages refused the reader.
- The Pennsylvania Railroad's 1869 passengers and tons were added in the recheck. They are lower on the same 1870 newspaper page (add ?n=4#page=1&zoom=200,50,1000 to the link).

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 8 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
