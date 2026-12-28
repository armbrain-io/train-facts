# Batch 130: India, second round of unused leads

## Sources used (all archive.org page images, no Google or HathiTrust marks seen; page fetcher also reached each item or its record)
- Statistical Abstract relating to British India 1865 to 1874: printed pages 48 to 52 (receipts, expenses, net earnings, passengers, tons, miles).
- Administration Report on the Railways in India 1899-1900: printed pages 166 to 171 (changes in fares and goods rates).
- Prices and Wages in India, 25th issue, 1908: printed pages 207, 208 and 212.
- Statistical Abstract of India 1962: printed page 324 (private lines in 1960-61).

## Choices
- 1865 to 1874 accounts: the page prints only a £ sign, so the currency is "£ (as printed)". Years to 1868 end 30 June; 1874 ends 31 December.
- Miles open are given at 31 December, so they are used only for 1874, not for the year ended 30 June 1866.
- Rate and fare changes in the 1899-1900 report are dated by its page 166: they are for "the calendar year under review", and the fare table beside them is dated 31 December 1899.
- Goods rates printed in pies keep the printed Indian money, fractions included (such as 1/10 or ¼ of a pie). The pence figure beside them is the report's own conversion, at 1s. 4d. to the rupee and 27.22 maunds to the ton; it is only in the summary and in a separate amount_converted fact.
- rate_kind is empty for these rates: the report says quoted, fixed or charged, not published, paid or average.
- Three lines in Burma are listed under India because the Indian report covers them.
- Bengal paper mill pay is in costs as an everyday price.

## Checks
- Receipts, expenses and net earnings for 1874 and 1866 add up to the printed totals, and receipts minus expenses equals net earnings on every line.
- Passengers for 1874 and 1866 and tons for 1866 add up. Tons for 1874 now add up too (4,696,624): a second recheck found the Rajpootana figure is 116,942, not 116,912.
- All four columns for private lines in 1960-61 add up to the printed totals on page 323.
- Maund rates were checked against the pence per ton printed beside them for salt, lamp oil and grain.

## Left out
- Wardha Coal State fares: page 167 says they were cut from 1 January, but the table on page 172 still shows the old fares at 31 December 1899.
- Fitters at Lahore in 1889: the daily and monthly figures printed do not agree.
- Rates table on pages 172 to 177 (Statement No. 38): used only to check the fares. It prints 15, 7·50 and 3·50 pies for 1st, 2nd and intermediate class on the Bengal and North-Western and Segowlie-Raxaul lines, against 12, 6 and 3 in the text. Both are kept, the table figures as amount_conflicting. Its other fares agree with the rows used.
- Government zones in 1960-61: several digits are broken on the scan.
- Statistical Abstract 1920-21 to 1929-30 (in.ernet.dli.2015.121392): the scan is too faint to trust digits.

## Sites
- No site refused the browser. The page fetcher twice hit its own visit limit on archive.org records and was not pushed; those two items were a blurred book that was not used and the 1962 abstract, whose page then opened normally.

## Gaps
- No cargo shipment rows. Nothing after 1961. Famine rate cuts of 1899 are mentioned on page 166 without amounts.

## Independent check
- All 91 records were checked against the scans and kept. Changes are in batch-130-check.csv.

## After the check
- 91 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
