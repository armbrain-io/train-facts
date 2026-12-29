# Batch 069: Soviet Union, 1917 to 1991

## Choices
- Money is kept as printed. The cited pages do not say which rubles, so the rows make no claim about the 1961 reform; readers should not compare money before and after 1961 directly. The 1924-1927 page says only "rubles", and the 1920 page does not say which rubles. The 1975 yearbook heads its cost table "in prices of the corresponding years", 1950 included.
- Average earnings per tonne-kilometer and per passenger are averages, not tariff-book rates or ticket prices.
- The average cost of carriage uses the kind "other: operating cost", as in an earlier batch.
- Split years (1924-25 and so on) are kept as printed, because the source prints them that way in both the pay and the accounts tables.
- The 1928 book is a web transcription with scanning slips in the running text. The figures used come from its tables. In its passenger and tonnage rows the 1913 column is blank, so the three figures belong to 1924-25, 1925-26 and 1926-27; dividing tonne-kilometers by tonnes gives steady trip lengths of about 570, 592 and 608 km.
- The 1931-1938 and 1935 rates come from a modern lecture that names the printed books it copied. The 1940 and 1947 costs come from the same lecture, which gives no source for them.
- The two Petrograd pay rows (typist and nurse) are not railway jobs. They are there to compare with the prices.
- The 1970 account joins money from the 1990 book with traffic from the 1975 yearbook; each figure cites its own page.
- Overlap with batch 054: nothing is repeated for the same year, railway and item. Coal, grain and oil for 1928, 1940, 1945 and 1957 were left to that batch.

## Total checks
- 1935 rates: rate divided by cost agrees with the printed percentage, within rounding of the inputs, for 13 cargoes. Building stone does not (1.27 / 1.89 is 67.2, printed 57.1), so it is left out.
- 1931-1938: rate less cost equals the printed gain or loss in all eight years.
- 1936 book: grain lines add to the printed total for 1928 and 1932; round and sawn timber add up for 1932; suburban and other passengers add up for every year used. The book itself notes that some 1933 and 1934 part totals differ slightly from their parts.
- 1975 yearbook: the cargo columns for 1965, 1970 and 1975 add exactly to the printed totals.
- 1990 book: freight and passenger columns for 1987 and 1988 add exactly to the all-transport totals; revenue divided by traffic gives each printed average; profit divided by full cost gives each printed percentage. Cargo lines for 1980 and 1988 add to their totals where every part is printed on the pages seen; the road line for grain was not seen, so grain is not used.
- 1987 and 1988: freight plus passenger revenue is less than cost plus profit. The book gives no total revenue, so that field is empty.

## Sites skipped
- scbist.com (a 1935 book of railway figures): refused the browser with 403. No other copy was used.
- digi.econbiz.de: bot-protection page. Skipped.
- paperspast.natlib.govt.nz: bot-protection page. Skipped.
- dspace.ut.ee: the connection timed out in the browser three times, so the 1938 tariff handbook is only a lead.
- cia.gov: the pages asked for showed only a front page or a maintenance notice, so nothing was used.
- base.garant.ru and one digar.ee file did not open for the page reader.
- cdn.ruarxive.org keeps saved copies of istmat.org files and was not used.
- istmat.org does not say on the page read where its scans come from; the scans show the printed books themselves.

## Gaps
- No published ticket prices by class or distance, no pay by railway job, no fuel, rail or tie prices, no railway figures for 1917-1923, no everyday prices after 1920, and nothing for 1989-1991.

## After the check
- 104 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 2 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
