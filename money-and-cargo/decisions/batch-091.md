# Batch 091 - Newfoundland, Mauritius, Hawaii, Cyprus and Trinidad, 1880s to 1960

See the CSV files for the records.

## Sources used
- Province of Newfoundland: Statistical Background, Dominion Bureau of Statistics, 1949 (publications.gc.ca): railway accounts, prices, pay. The site first shows a notice page saying the document is archived; press "Continue to publication" to reach the file. PDF page = printed page + 10. The page fetcher only sees the notice page, so a checker needs the browser.
- Newfoundland National Convention debate, 8 January 1947 (University of Victoria, typed copy of the 1995 printed edition): freight rates and coal price quoted by members in debate. These are speakers' figures, not a rate book, so rate_kind is empty.
- Colonial reports on Mauritius for 1931 and 1937 (archive.org, Wellcome Library scans): accounts, pay, rice.
- A Handbook of Cyprus, 1907, and A Guide to Trinidad, 1888 (archive.org): fares, mule and carriage charges, prices.
- Hawaii Data Book 1970 and Statistical Abstract 1962, transport sections (files.hawaii.gov): passengers and income.

## Choices
- Split years: Newfoundland accounts use the ending year, as printed. Mauritius rows keep the split year as printed. Passengers and tons for 1939-40, 1944-45 and 1947-48 sit in the 1940, 1945 and 1948 rows.
- The Newfoundland tables print only "$" and do not say which dollar.
- Newfoundland years 1925, 1927, 1929, 1932, 1934, 1936 and 1938 were read but left out to keep the batch short.
- Mauritius: the printed total income includes a line called net revenue; only the net result for 1930-31 is printed, so the others are empty.
- Cyprus fares and Trinidad prices are not dated in their books, so the year is empty.
- Pay printed only as a range was left out, except where one figure is given as the average or as the pay.
- Table "Hawaii, railroads, 1950 to 1960": the companies are not named, so no company is given.

## Sums
- Newfoundland: earnings less expenses differ from the printed result by 1 dollar in 1941 (also 1925, 1927, 1932 and 1938, not used) and by 4 dollars in 1946 (printed deficit 1,035,624, sum 1,035,620). Printed figures kept.
- Mauritius: all income and spending columns for 1929-30 to 1936-37 add up.
- Hawaii 1960: income less cost gives the printed net income.

## Sites skipped
- cylaw.org (Cyprus railway tariffs of 1939 to 1943): the browser met a security check. Three pages had been read by the page fetcher before that; nothing from them is used.
- dspace.lib.hawaii.edu and evols.library.manoa.hawaii.edu (Oahu Railway reports, Hawaiian annuals): security check.
- search.library.wisc.edu: browser not allowed.
- archive.org colonial reports for Cyprus 1946 and Trinidad 1948, and the Mauritius blue book for 1946: the item records say they are Google scans. Sister items by the same uploader (Trinidad 1947, 1951, 1952, Trinidad blue books 1916 and 1919, Mauritius 1949, Cyprus 1951) were not opened.
- stb.gov, forgottenbooks.com, qdl.qa: not opened.

## Gaps
No rows for Puerto Rico, Barbados, Fiji, Isle of Man, Malta, Corsica, Sardinia, Reunion. No rate book for any island. No railway fares or accounts for Trinidad. Nothing after 1960.

## Check
- All 87 records were reopened on their source pages; all numbers match. Changes are in batch-091-check.csv.
- The 1941 (1 dollar) and 1946 (4 dollars) mismatches are really printed that way.
- 1923-24 loss: 11,662 dollars in the 1949 bulletin, 6,500 in the 1947 debate. Both kept.
- The Trinidad guide of 1888 is a Cornell scan paid for by MSN, not a Google scan.

## After the check
- 87 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 10 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
