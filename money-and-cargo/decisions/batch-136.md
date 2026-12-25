# Batch 136 decisions: Canada, second round of unused leads

- Sources read on the scan: Railway Transport 1975 Part II and 1979 Part III (publications.gc.ca), the Canada Year Books for 1869, 1933 and 1952-53, and Historical Statistics of Canada, Section E (statcan.gc.ca).
- No site refused. publications.gc.ca first shows an "archived" notice; a page link lands on it, and "Continue to publication" opens the PDF at page 1. The page number in the link is the PDF page. The page fetcher sees only that notice.
- Money is written only as the page prints it: "dollars", "$" or "cts.".
- 1867-8: the table names lines by initials in the same order as the table above it. The twelve months run July 1867 to June 1868 (the half-year totals on pages 45 and 46 add up to it). Every row adds up; the year is kept as printed. Page 44 of the book warns that monthly receipts are subject to correction on audit, and gives calendar-1867 receipts that differ a little (Great Western $3,758,978 to January 31, 1868). Those are left as a lead.
- 1867-8: the Port Hope and the European and North American lines keep the shortened names the page prints, since no opened page prints them in full.
- 1975: totals and nets are from Table 1; freight and passenger income is from Table 2 and leaves out switching, sleeping cars, mail and express. Losses are printed "Dr." and are written with a minus sign. The Cartier Railway is not covered.
- 1975 rates and fares are income divided by traffic, not tariffs, so rate_kind is left empty.
- 1979 ties, rails and fuel: tie counts, tie costs and rail columns were added up and averages divided; all agree. The metric block of the fuel table prints "6 000" as the cost of electricity where the first block prints 452,084; only the first block is used for amounts.
- October 1952 shop prices: only that month is used, because page 1013 says prices for other months were worked out backwards from October 1952.
- Weekly pay 1940 to 1975: the table changes industry classification at 1957. The general note (section E web page) says firms with 15 or more employees were covered before January 1971 and 20 or more after. The 1940 row has no coverage entry because the note dates payroll data from 1941.
- Farm pay is an estimate by crop correspondents, as the table says.
- Gaps: no pay by job, no 1850s and no 1980s rows.
- Check: RATE-136-002 and FARE-136-009 were removed as repeats of batch 051. ACCT-136-010 and RATE-136-010 overlap batch 051 but give different figures, so they stay with a note.

## After the check
- 79 records kept, 2 removed. `tools/build.py` must not be rerun for this batch from the old data file.
