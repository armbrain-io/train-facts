# Batch 090 - Syria, Lebanon, Iraq, Iran, Jordan and Arabia, 1890 to 1990

See the CSV files for the records.

## Sources used
- Statistical handbook of Middle Eastern countries, 1945 (archive.org, scan from the UCLA Library): railway accounts of Iraq and of Syria with Lebanon, prices and pay. It copies figures from other statistics; it is not a railway report.
- Baedeker's Palestine and Syria, fifth English edition (archive.org, scan from the Boston Public Library): fares. The archive's own record says 1906 and fourth edition, but the title page prints fifth edition, 1912.
- Syria: an economic survey, 1918 (archive.org, scan from the University of California): Hejaz and Jaffa-Jerusalem traffic, camel loads.
- The economic position of Persia, 1926 (archive.org, Digital Library of India scan): coal price before and after pack-animal carriage.
- West German Federal Statistical Office country reports: Iraq 1959, Lebanon 1959 and 1975, Iran 1959 and 1970, Saudi Arabia 1973 (German statistical offices' shared library).

## Money
- Kept as printed: Iraqi dinars and fils, Syro-Lebanese pounds and piastres, Lebanese piastres, Iranian rials, Saudi riyals, gold francs, French francs, pounds sterling, and Ottoman piastres and para. Nothing was converted between currencies.
- Ottoman railways counted at their own rate: 110 piastres to the pound sterling on the Damascus-Hama company's lines, 109 pi. 10 pa. on the Haifa branch of the Hejaz Railway.

## Choices
- Split financial years stay as printed (such as 1930/31), as in batch 065.
- The 1912 guide's fares and the coal prices are not dated by their pages, so year is empty.
- Fares keep the printed piastre and para form. Where the guide prints two fares without naming the class, the class field says so.
- The lower Beirut to Damascus fare and the Haifa to Damascus fares are already in batch 065 and are not repeated. This guide clears up batch 065's unexplained higher fare: it is 110 piastres 10 para.
- Pay ranges: the amount is the low end and the summary gives the range.
- Lebanese pay for 1964 is a minimum rate and later years are averages; the summaries warn about this.
- No profit was worked out where the page prints only receipts and spending.
- Traffic-only account rows (1948 onward) have no money on their pages.
- The Jaffa-Jerusalem line is under Syria because the 1918 book treats Palestine as part of Syria.

## Sums
- Iraq: passenger, goods and sundry receipts add to the printed total in six of seven years. For 1939/40 they add to 711,356, while the page prints 711,306. Printed figures are kept.
- Iraq: the page prints the same spending (839,780) for 1938/39 and 1940/41. One may be a slip; both are kept with a warning.
- Syria and Lebanon: from 1939 to 1942 passenger plus goods receipts equal the total exactly. For 1931 to 1938 the total is larger; the note says it includes sundry receipts, which are not printed apart.
- Lebanon: 331 km and 84 km add to the printed 415 km.

## Left out
- Kerosene at Damascus in December 1940 (700 piastres): far out of line with Beirut (400) and the years around it.
- "Gross profits" of the Jaffa-Jerusalem line for 1895 and 1911: the book does not say whether these are receipts or profit.
- The book's estimate of 45 million francs of freight receipts for all Syria: it covers all carriers, not railways.

## Sites skipped
- www.qdl.qa: not opened, as instructed. It has the Iraqi State Railways reports and many Persian trade reports.
- www.entreprises-coloniales.fr: typed copies of old newspapers; not used.
- archive.org search page: one long search address was refused by the page fetcher for its length; a shorter one worked.

## Gaps
- No freight rates at all: no page read prints a railway freight tariff for these countries.
- No cargo by type. No Jordan rows (batch 065 has some). Nothing before the 1910s and nothing after 1973.

## After the check
- 95 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 7 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
