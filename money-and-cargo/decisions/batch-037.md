# Batch 037 - Austria, 1919 to today

100 records: 26 rates, 19 fares, 12 wages, 12 costs, 17 accounts, 14 shipments, plus 9 game notes. Every figure was read from a page image in the browser.

## Sources used
- Federal law gazette (ris.bka.gv.at): rail tariffs of 1951, 1972, 1977 and 1992, and the federal railway pay table for 1982 (published in December 1981).
- Monthly reports of the Austrian economic research institute (wifo.ac.at): 1938, 1945, 1949, 1953, 1972, 1989.
- League of Nations: report on Austria's public finances, September 1937 (railway accounts 1929-1936, wagon loadings), and a booklet on intellectual work in Austria with prices in crowns. Both scans are from the National Library of Scotland.
- Council of ministers minutes of 19 March 1921 (Austrian State Archives edition).
- Fare table from Vienna in an address directory (findbuch.at), pages 236, 239, 240.
- ÖBB figures table for 2025, ÖBB-Infrastruktur network terms 2026, ÖBB-Produktion price list 2026, union pay tables valid from 1 December 2025.

## Choices
- Money: Austrian crowns (kronen) up to the booklet and 1921 rows, Schilling and Groschen from the 1928-1936 rows on, euros today. There are no rows in Reichsmark: the 1938 rows count wagons only.
- Year is left empty where the page prints none: the crown prices in the League booklet, the grain price example, the fare table from Vienna (its section holds 1932 tourist figures and the site files it under 1934), and the old tariff in the 1949 comparison. New-tariff rows are 1949 because the article dates the rise to early June 1949.
- The 1949 rates are the institute's worked examples "nach dem Regeltarif"; they are marked published.
- Accounts 1929-1936: revenue is passenger plus goods receipts only, so all eight years match. Total operating receipts are printed only for 1935 (410.8 million) and 1936 (409.8). Net result there is the loss after depreciation; the loss before it was 67.9 and 74.2 million.
- Accounts 1966-1970 use the upper block of the table (with the state payment). 1971 and 1972 were left out because they are budget figures.
- 1948 figures sit beside a dark, spotted margin; the last digits were read in a close-up. Difference between spending and receipts: 354,440 thousand Schilling.
- 1988 is the federal budget account, not a profit and loss account, so net result is empty.
- ÖBB 2024 and 2025: revenue is sales (Umsatzerlöse), operating cost is total expenses, net result is profit before income tax. Passengers include buses.
- Pay tables name groups, not jobs. No job was guessed. The pay rows from the December 1981 gazette carry 1982: page 3 prints a table for 1 January to 30 June 1982 and page 4 says the page 2 table starts on 1 July 1982. The four amounts used are the same in both.
- The union pay tables run from 1 December 2025. A newer two-year deal was due to start on 1 December 2026 (orf.at/stories/3448597, read 23 December 2026); a search found no newer pay table.
- The network terms and price list are the 2026 editions (the price list says to 31.12.2026). On 23 December 2026 the infrastructure site also listed 2027 and 2028 network terms, which were not read.
- The words "Schilling" and "EUR" are missing from the money words in tools/build.py. They were added inside the data file for this run only; the shared tool was not changed.
- _words is used on seven account rows with losses printed without a minus sign (1935, 1936, 1966-1970).

## Checks and mismatches
- 1929-1936: receipts and all expense lines were added up for each year and match the printed totals.
- 1966-1970: receipts minus expenses match the printed loss each year. In the lower block (not used) the line for 1968 repeats most of the 1967 figures, a probable misprint.
- Wagon loadings 1936: imports, exports and transit add to 564.5 thousand, but foreign traffic is printed as 565.2. For 1935 inland plus foreign gives 2,009.7 against 2,009.8 printed.
- August 1937 and August 1938 wagons: the differences match the changes printed on the next page.

## Sites skipped
- digital.wienbibliothek.at: the page viewer showed a browser verification screen to the page fetcher, so nothing from this library was used.
- parlament.gv.at: two PDFs failed in the page fetcher; not tried again.
- wifo.ac.at: old /upload-... links gave "not found" in the browser; the institute's own archive list gave working links.
- salzburg-ag.at fare table for the Salzburger Lokalbahn: every page is marked "intern / internal", so it was not used.
- static.web.oebb.at route fares of 13 December 2026: the file did not finish loading.

## Gaps
- No present-day ticket prices, no private or narrow gauge line of its own (only the Vienna-Aspang route in the fare table), no salt or mail, no rates before 1949, nothing in Reichsmark. The 1954 hourly wage table prints no currency and has cost-of-living extras, so it went to the leads.

## After the check
- All 100 records kept; 23 changed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.
