# Batch 389 - United States 2000-2026, passenger fares and rail pay by job

## Sources used and terms read
- Surface Transportation Board wage statistics (2002, 2005, 2012): US government work. The home page and its footer policy list show no copyright notice or terms of use. The policies and notices page has disclaimers only, no ban on reuse.
- Bureau of Labor Statistics, May 2023 rail transportation pay table: read bls.gov/bls/linksite.htm, which says everything published is in the public domain and may be used without permission.
- Railroad Retirement Board Statistical Tables, Section D: rrb.gov/Policy says "In general, RRB.gov content (which includes text, documents, graphics and audio files) is not copyrighted or trademarked" and "You may use RRB.gov content for educational or informational purposes, if you acknowledge RRB.gov as its source."
- Sound Transit (Sounder trains): not used. The first pass read only the privacy notice. The terms of use page bans reproduction without permission, commercial use, robots and copying without written consent, so the checker removed all its rows (25 fares, 3 accounts), the game note built on them and the lead. IDs are not reused.
- VRE: the fares page and privacy statement were read in the browser. The footer says only "Copyright © 2026 / Virginia Railway Express"; no terms of use page is linked and no ban on copying was seen.

## Choices
- Surface Transportation Board rows are job groups, not single jobs. The amount is the average straight time (normal) rate; the average overtime rate is in extras. The rate is money paid divided by hours paid: every normal and overtime rate used was recomputed from the two pages and matches. The six groups add up to the printed totals for employees, hours and pay in all three years.
- The Board says the railroads' reports "have not been verified by the Surface Transportation Board"; each summary says so.
- Bureau of Labor Statistics: the amount is the mean hourly wage. The median and the yearly mean are in the summary. Yearly means agree with 2,080 hours.
- Batch 076 has the pay of locomotive engineers in all industries in May 2023 ($36.48). The row here ($36.76) covers rail transportation only. Batch 018 has conductors in Texas only.
- Railroad Retirement Board: "Class I railroads" in table D3 includes Amtrak; in table D5 Amtrak sits with commuter railroads. So the two do not match. "Creditable" pay is pay counted for railroad pensions. The report's notes say foreign employees without a US Social Security number are left out of table D3 for 2020 to 2022. Pay above a yearly limit ($160,200 in 2023) is not counted.
- VRE prints no money sign, so currency is empty. The fares are for the table effective July 1, 2026.
- No inflation-adjusted figures were used.

## Skipped
- Metra (Chicago): the site links to a terms page that could not be opened, one fare document failed to load and the other now leads to the home page. Nothing used.
- VRE tariff of July 1, 2024: page not found.
- Bureau of Transportation Statistics average fare table: only seen through a page summary, so no figure was taken. See leads.
- MBTA: no official fare table was opened.

## After the check
- 51 records kept, 28 removed (Sound Transit's terms ban copying). Do not use soundtransit.org. `tools/build.py` must not be rerun for this batch from the old data file.
