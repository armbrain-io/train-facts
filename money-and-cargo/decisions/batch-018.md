# Batch 018 - Texas, 1920 to today

## Sources

- Accounts for 1938, 1944 and 1953 come from the federal regulator's yearly railway abstracts, read as page scans on archive.org (scans from the University of Florida library).
- Freight rates come from two US farm department publications (1940-41 citrus, 1946 and 1950 produce and cattle), a 1980 court opinion on San Antonio's coal, a farm department fact sheet and its November 19, 2026 weekly grain report.
- Taxes and 1973 results come from a 1977 Texas transport institute report that quotes the state commission's annual reports. The 1998 border traffic comes from a later report by the same institute.
- Prices and city labor pay come from US labor bureau bulletins on the St. Louis Federal Reserve bank's site.

## Sites skipped

- As instructed: the Portal to Texas History, HathiTrust and stb.gov were not opened.
- oaktrust.library.tamu.edu (Texas A&M bulletins) refused the page fetcher. Copies of the same bulletins on core.ac.uk came up in search; three were looked at by the page fetcher before this was noticed, and nothing from them was used.
- libraryarchives.metro.net (Electric Railway Journal) and jec.senate.gov (1979 coal rate hearing) also refused the page fetcher. None was tried another way.
- trinityrailwayexpress.org opened, but its price table is folded shut, so its fares were not used.

## Choices

- Average earnings per ton-mile and per passenger-mile are filed as averages, never as prices. The abstracts print them in dollars for 1938 and 1944 and in cents for 1953; each is kept as printed.
- "Net" in the 1938-1953 accounts is net income after interest. The 1973 rows are net operating income in thousands of dollars, and the page does not say whether they cover Texas alone.
- The South Orient row (ACCT-018-019) was removed at checking: it was a forecast with no year on the page, not a real year's account.
- The 1974 coal rate is the railroads' offer. The later ones were set by the regulator; a court set aside the 1978 and 1979 orders in 1980. The 1974 origin is the Wyoming county, as printed; the others name the loading point.
- Hourly pay of city street laborers is filed as an everyday price because it is not railroad pay.
- The Ranger figure is a witness's round number from a printed hearing; the page gives no date, so the year is empty.
- The rice loading wage has no year because the table page prints none.
- Border tonnages come from a sample of waybills, not a full count.

## Checks

- Freight, passenger and other revenue add to the printed total for all 13 accounts of 1938, 1944 and 1953.
- Average earnings were checked by dividing revenue by ton-miles or passenger-miles. Texas & New Orleans freight for 1938 agrees only to within the last digit, because one digit of its ton-miles is blurred.
- The 1973 table's incomes add to the printed total, 212,884. Its taxes do not: the eight systems add to 12,355 and the page prints 12,649.
- Taxes per mile were checked by dividing the total by the miles for the five years used.

## Gaps

- No open page was found with freight rates or railroad accounts for Texas in the 1920s, or freight rates between 1950 and 1974.
- Railroad pay is thin: one wage for loading rice cars and one state average for 2023. The abstracts give only total pay and average staff, which are in the account summaries.
- No ticket price for a named trip was found for the 1920s to 2000s, only averages per mile.
- No oil freight rate was found.
- Nothing was found for the 1980s.

## After the check
- 99 records kept, 1 removed; 36 changed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.
