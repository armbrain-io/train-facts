# Batch 187 decisions: Ireland 1920 to 1945

Read on December 25, 2026. Every cited page was opened in the browser. The page fetcher also opened all four sources.

## Sources used

- Craigavon Historical Society, journal article of 1991 on railway transport in Northern Ireland: Great Northern Railway accounts, traffic and pay. It is typed web text, not a scan, and names a 1934 report as its source.
- Doctoral thesis on Dundalk, 2000 (Maynooth University), Table 3.3 on printed page 102: works pay on the Great Northern Railway.
- Doctoral thesis on farm workers, 2007 (Maynooth University), printed pages 503, 504, 506, 509 and the notes on 510.
- Doctoral thesis on wartime rationing, 2014 (Maynooth University), printed pages 105, 111, 115 and 123. Batch 161 used other tables of it.

## Choices

- Money is written as printed ("£ (as printed)", "shillings and pence (as printed)"), because no page says which pound.
- Great Northern accounts: the article prints merchandise and livestock receipts apart, so the freight receipts column is empty. The balance is not printed, so the net result is empty.
- Livestock has no printed unit, so the unit is empty.
- Works pay on the Great Northern: the table prints no time unit, so it is empty.
- The Great Northern's 1920 pay bill is a company total and sits in the wages file.
- Farm and road pay are everyday prices, not railway wages. The 1937 to 1944 farm rates are legal minimums; only wage group 1 (Dublin area) was taken after 1937, because the thesis numbers the other groups differently in its table and its notes.
- Repeated prices in neighbouring years (bread 1941, sugar 1941 and 1942, butter 1941 and 1944, tea 1940 and 1944) were left out to avoid padding.
- 1939 tea and butter differ from batch 161 (tea 2s 8d a pound here, 2s there; butter 1s 6 1/2d here, 1s 6d there). They come from different tables of the same thesis, and the batch 161 rows have no printed unit. Both are kept.

## Checks

- Great Northern spending divided by receipts gives the printed 80% and 94%.
- Road pay: the 26 counties average 36.1, 32.6 and 31.0 shillings for 1923, 1924 and 1932, matching the printed 36/-, 32/6 and 31/-.
- Farm minimum of May 1938: the printed increase is 11/-, but the two wages differ by 9/-.
- Works pay table: a few printed percentages do not fit the columns beside them (wireman 224% fits 1910, not 1914; labourer 46% fits 1937, not 1939). Percentages were not used.

## Sites skipped

- www.tara.tcd.ie (Trinity College Dublin): the 1938 paper's file timed out three times in the browser (error 522, the site's own server not answering), and the fetcher could not read it twice. The site's rules file did load and does not bar file pages. This is an outage, not a refusal. The 1936 and 1946 papers and the paper on the finances of Irish railways were not opened as files for the same reason.
- Sites barred by the brief were not opened.
- No CAPTCHA was met.

## Gaps

- No freight rates and no fares for 1920 to 1945 were found on an open page.
- No Great Southern Railways accounts: the known sources are on the site that timed out, or on sites barred by the brief.

## After the check
- 86 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
