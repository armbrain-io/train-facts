# Batch 172 decisions: New Zealand Government Railways pay, 1897 to 1913

All pages were read on December 25, 2026, on the government's own legislation site. They are the site's typed text, not scans.

## Sources used

- Government Railways Department Classification Act 1896: year set to 1897, because the classification came into force on March 31, 1897.
- Government Railways Department Classification Act 1907: year set to 1908, because the Act came into force on April 1, 1908.
- Government Railways Amendment Act 1912: year set to 1913, because the Act came into force on April 1, 1913.

## Choices

- `_words` is set on every row, because each Act prints the start year in words and shillings and pence stand in separate columns (9 6 is entered as 9s 6d). To make up for the lost automatic check, the data file checks that every number of an amount stands in the row quote in the same order.
- Where a grade has one figure, the page prints it in the "Maximum" column (for the 1896 general manager, in the "Minimum" column). It is entered as a single amount.
- Junior porters and cleaners in 1908 and 1913 have only a "Minimum" figure and yearly raises. The summary says it is starting pay.
- "Per diem" is entered as day, "per annum" as year, "per calendar month" as month.
- "..." in a quote marks left-out rows, or a shared cap cell that was not fully read.
- The Acts name the Government Railways Department; the railway is entered as New Zealand Government Railways, as in batch 160.
- These are pay scales set by law, not wages counted from pay sheets. Under the 1896 Act no one already in the service had their pay cut, and raises depended on good conduct.
- The 1896 Act gave every member at least one week of leave a year. It is noted on one row only (enginemen, grade 1).

## Left out

- Running shed foremen, grade 2, 1896: the page prints 235 to 360, but the raises shown add up to 25. Probably a typing slip on the site.
- General Manager, 1912 Act: printed as "not exceeding" 3,000, an upper limit and not a rate.
- The 1901 Act and the 1908 to 1911 changes were not opened, so pay between the three dates may differ.

## Sites skipped

- None refused. No sign-in and no human check came up.

## Gaps

- No hours of work and no uniform rules were seen in the parts read. No fares, freight rates or accounts.

## After the check
- 69 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
