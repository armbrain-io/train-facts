# Batch 044 - India, 1900-1947

- Sources, all read from page images on archive.org: the railway administration report for 1905, the Statistical Abstract relating to British India 1907-08 to 1916-17, the Statistical Abstract for British India 1936-37 to 1940-41, the 1931 report of the Royal Commission on Labour, and two books of the time on Indian railways and railway rates (1921 and 1937).
- Money: rupees, annas and pies (16 annas to the rupee, 12 pies to the anna). The 1907-17 abstract prints railway earnings in pounds, so those rows are in pounds. Nothing was converted.
- Indian digit grouping is kept: 24,41,74 thousand rupees is 244,174 thousand.
- Years such as 1913-14 are kept as printed. The year end is left empty because the pages used do not print it.
- The 1905 report scan garbles some digits and drops commas and decimal points. Only rows that read clearly were used. The four sugar totals were checked by adding the grades. For the accounts of 1901, 1903 and 1936-41, gross less expenses equals the printed net. Refined sugar for the Great Indian Peninsula also adds up. Tea tonnages are printed twice (Indian and total) and agree. Coal and cotton tonnages for 1905 have no cross-check but read clearly. Unclear earnings were left empty. Quotes from this scan keep blanks where the commas have faded.
- The average goods rate for 1905 (5¼ pies a ton-mile) has a faint fraction. It agrees with earnings divided by tons and average distance (about 5.26).
- Coal rates from Jharia in 1926 are headed "Rates per maund". Rs 7 to 16 a maund cannot be right against a Bombay coal price of about Rs 17 a ton, so the unit is left empty and the summary says what is printed.
- The coal tonnage table for 1923-28 prints only "tons." and "Rs." with no scale. No scale was guessed; use the figures only to compare rows.
- Average fares in the 1903 report are printed in pies with no distance, so the per-unit field is empty.
- The East Indian third class fare for over 300 miles was left out because the fraction is unclear.
- 1920 fares name railways by initials. They were written out as Great Indian Peninsula, Assam-Bengal, and Madras and Southern Mahratta.
- Pay by job is for a woollen mill and postal runners, not railway staff. The only railway pay row is the share earning under Rs 20 a month in 1930.
- Full column totals in the long railway tables were not added up.

## Sites skipped
- dspace.gipe.ac.in (most Railway Board reports 1913-1939) and digi.econbiz.de (labour commission) both show a bot check. It was not worked.

## Gaps
- Nothing after 1940-41. No pay by railway job. No cargo by type for the 1910s, 1930s or 1940s. No rails, ties, water or tax costs. Bradshaw guides, railway tariffs, and the Acworth (1921) and Wedgwood (1937) reports were not opened.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 8 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
