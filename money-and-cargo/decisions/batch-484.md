# Batch 484 - Britain and Ireland, company accounts, 1854 and 1855

## Source used
- Comparative Statement of Railway Accounts for the Years 1854 & 1855, London, 1856, "compiled from the published accounts of the railway companies" (open scan on archive.org). It is a stockbroker's book, not an official return. Pages used: title page, 38, 98, 100 and the summary tables on 108 to 111.

## Choices
- One row per company and year. Revenue is the "Traffic" column. Sundry income and the balance brought forward are only in the summary text.
- Cost is the column "Working Charges, Renewals, Duty, Rates, Taxes, &c.". It is wider than the "Total Working Expenses" used for the same book in batch 020, so the two batches should not be compared on cost. Revenue can be compared.
- The year is the book's own label. Half-years do not all end at the same time: the Glasgow and South Western's 1855 ran to 31st January, 1856. The closing date is filled in only where the company page was opened.
- Names are as printed, with "Railway" added and ditto marks written out. North Eastern is listed in three parts, as in the book.
- The book does not print a country per line. Irish lines are marked Ireland by this batch.
- Smudged commas and points between digits are written as commas.
- Norfolk and Eastern Union show the same revenue because each got one seventh of the joint earnings (pages 98 and 100).

## Left out
- 13 company years already in batches 020 and 025.
- Five rows with a blurred digit in a figure: Kendal and Windermere 1854, Oxford, Worcester and Wolverhampton 1854, Eastern Counties 1855, London and South Western 1855, Newcastle and Carlisle 1855.
- Lancaster and Carlisle with Lancaster and Preston (bracketed together, and the 1855 cost is 2 pounds off), and N. and S. Western Junction (to keep to the size limit).

## Sums
- Every row was checked: traffic plus sundries, cost plus preferential charges, and the closing balance. Columns were added up against the printed totals.
- Glasgow and South Western 1855: page 108 prints 334,892 of traffic, 30,000 more than its own total allows. Page 38 prints 304,892, used here.
- Table 2, 1855 cost: the lines add up to 248,280, the printed total is 257,345. The gap of 9,065 is the Eastern Union's share of joint liabilities.
- Table 3, 1855 cost: the lines add up to 610,451, the printed total is 600,451; preferential charges are off by 10,000 the other way.
- Table 1, closing balance 1854: the lines add up to 487,643; the total reads 487,613.
- The preferential charges of 1854 in tables 2 and 3 are cut off by the fold, so that sum was not checked there.

## Sites
- First report on Irish railways, 1868 (archive.org, op1249268-1001): licence is non-commercial and bars changed versions, so it was not used. Only its machine text was looked at. Batch 025 lists it as a lead.
- No site refused the browser and no bot check appeared.

## Gaps
- No passengers by class, and miles for one company only. Nothing new for the 1840s, 1860s or 1870s. See leads-484.csv.

## After the check
- 110 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
