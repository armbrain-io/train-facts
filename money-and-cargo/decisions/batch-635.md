# Batch 635 decisions: United States railroads in the 1880 census

## Source

- Tenth Census (1880), volume 4, Report on the Agencies of Transportation. The scan used is the Census Bureau's own copy on www2.census.gov (files 1880v4-02.pdf and 1880v4-05.pdf), a United States government publication. The Census page for the volume names no licence limit that was seen.
- The brief asked for archive.org. The copy there was not found: cu31924070682574 (lead from batch 253) is volume 5, on cotton; cu31924070682566 serves no page images; censusreportste04walkgoog showed a blank leaf and was not identified.
- No earlier batch cites this volume. Batch 462 has Missouri state totals for the same years, which are different rows.
- Printed pages read: 1, 8, 12, 13, 132 and 133. Every figure was read on the page image.

## Choices

- Money is for "the fiscal year ending nearest to June 1, 1880", so each railroad's year may end on a different date. The year is entered as 1880 and fiscal_year_end is empty.
- The railroad column holds the census's own group names (six groups of states) or "Total United States".
- Cost rows are yearly totals in dollars, not prices per unit.
- Net result is filled only for the whole country, where page 8 prints it. For the groups the table prints net earnings and "expenses over earnings" separately; both are in the summary.
- Wages use the corrected averages in the footnote on page 13. The main text's older figures are in the summaries.
- Costs per train mile on page 12 were left out: the page says they rest on an assumed 70/30 split between freight and passengers.

## Totals checked

- All 12 cost columns, and the earnings, expenses, net earnings and miles columns, add up exactly to the printed United States totals across the six groups.
- Earnings by kind fall short of total earnings by $902,054.89 for the country and for Group VI. Footnote b on page 133 explains it: two roads (the Central Branch, Union Pacific, and the Lincoln and Northwestern) gave only a total. Footnote c says the same of their expenses; the scan clips part of that line, and the amount, $621,077.00, was read on page 8. Cost lines for the country and Group VI therefore leave these roads out.
- The three average freight rates match earnings divided by ton-miles. In that table through freight includes the $5,548,425.07 that page 8 calls "All other".
- Employee counts on page 13 add up, both before and after the correction.

## Gaps

- No fuel quantities, fuel prices per ton or cord, pay for single jobs, or cargo tonnage by kind on the pages read. See leads-635.csv.

## After the check
- 97 records kept, none removed. The source scan is on the Census Bureau's own site (www2.census.gov); its folder page shows no rights or licence line. `tools/build.py` must not be rerun for this batch from the old data file.
