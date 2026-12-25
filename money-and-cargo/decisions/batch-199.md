# Batch 199: South Africa 1880-1919 - decisions

- Main source: Cape of Good Hope Statistical Register for 1902 with 1903 supplement (open Google scan on archive.org, no "Original from" mark seen on the pages used). Second source: Natal Province Descriptive Guide and Official Hand Book, 1911.
- Cape accounts 1880-1899 come from a table spread over two facing pages: money on the right page, year, miles, passengers and tons on the left. Rows were matched by position and facts cite the page that prints them. All earnings and working-expense columns were added up for each year and match the printed totals. Passenger and ton columns by system were added for the years 1887-1902 and match, except that one 1899 line (Orange Free State passengers) is hard to read; the printed total was used.
- Right-hand page 237 is folded in the scan after 1899, so 1900-1902 earnings and expenses come from the report text on page vi.
- 1882 Cape passengers and 1898 Natal passengers have an unclear digit: left empty.
- Natal accounts: only years not already in batch 058. Expenses divided by revenue match the printed percentage for every year except 1889 (56.09 worked out, 56.90 printed). The printed return on capital for 1889 fits the revenue and expense figures, so the printed percentage looks like the error.
- Digit separators in the Natal table are faint in the scan; quotes use commas.
- Net result is left empty: the tables do not print it.
- Fares and goods rates are from the printed "Cape Government Railway Tariff, 1903". The exact fractions of the first and second class per-mile scale are hard to read, so only third class per mile was taken. Percentage rules for timber, groceries, iron and machinery were not turned into amounts.
- Bulawayo first class single and return do not fit the printed return rule, so they were not used.
- Town wages, rent and food prices (November 1902) are in costs as everyday prices.
- No railway wages found in the time available, and only one shipment row (salt).
- Decades 1880s-1900s covered; 1910-1919 has no new rows (batch 058 has 1910, 1913, 1914, 1916 and 1918).

## Sites skipped
- HathiTrust and documents.drisa.co.za: not opened, as instructed.
- archive.org register for the half-year to June 1904 (statisticalregi02brangoog): railway pages 236-237 are scanned blank.
- archive.org search-inside replies were cut off, so pages were found by page number. One metadata fetch hit the fetch service's shared limit and was not repeated.

## After the check
- 92 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
- The checker saw that ACCT-058-010 (Natal 1901 passengers, 2,422,409) may read 2,122,409 on this scan; to be rechecked in batch 210.
