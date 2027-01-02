# Batch 514 - Mexico, 1881 to 1895

96 records: 59 freight rates, 9 fares, 28 yearly accounts, plus 2 game notes.

## What was used

- Reseña histórica y estadística de los ferrocarriles de jurisdicción federal, printed 1895 (archive.org item reseahistricaye00mexigoog): printed pages 105, 109, 110, 111, 113 and 114, and the unnumbered result pages on scans n153 and n163. Batches 052, 184, 351 and 474 used other pages.
- The title page (scan n6) is cited for the country and the 1895 date. It was read for earlier batches and not reopened here.

## Choices

- The tariffs carry no date, so year is empty.
- The book prints only "$", so the currency is "$ (as printed)".
- Mexican Central goods rates are the printed total price at the end of each distance step. Rates per kilometer with a small fraction are left out of the quotes ("...").
- Left out because of a fraction or a smudge: all third-class fares, the Hidalgo first-class fare, the Veracruz to Alvarado second-class goods rate, and the Hidalgo freight tonnage of 1888.
- "Productos diversos" (other receipts) is not entered as freight revenue; the amount is in the summary.
- Years already held for the Mexican Central (1881, 1882, 1884, 1885, 1887, 1890, 1892) and the Hidalgo Railway (1890, 1892, 1894) were not repeated.
- The result pages n153 and n163 print no railway name. Each closes the section of the railway before it; the summaries say so.
- The book does not say whether a year is a calendar or a company year, so fiscal_year_end is empty.

## Checks and mismatches

- All price steps of the Mexican Central tariff add up to the printed totals.
- First-class goods in less than a full car: the first step prints 1 to 100 kilometers at 0 06 but a price of 9 00. That step was not entered, and the later rows of the class say so.
- Mexican Central 1894: the parts add to 8,426,025.30, the page prints 8,426,025.28.
- Veracruz to Alvarado 1888: the parts add to 59,723.51, the page prints 59,724.51.
- Veracruz to Alvarado 1894: 32,964 passengers against 73,705 the year before, with almost the same passenger receipts. Kept as printed.
- All other years read on the three result tables add up.

## Sites skipped and gaps

- search.library.wisc.edu: showed "Browser not allowed" and was not used.
- The word search inside two Google-scanned books (1891 handbook, 1907 Campbell guide) gave a server error.
- No railway pay, no tonnage by commodity and no fares between named places were found in the pages read.

## After the check
- 96 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
