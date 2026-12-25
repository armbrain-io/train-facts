# Batch 213 decisions: Switzerland 1855 to 1950

## Sources used
- Swiss statistical yearbook with a preface dated February 1904 (archive.org, openly hosted Google scan, no "Original from" mark on the pages opened): accounts, traffic, salt and grain prices.
- Weissenbach, Das Eisenbahnwesen der Schweiz, part 1, 1913: accounts 1868-1885 per kilometre and 1900-1911 in total. This part is the history only; the contents pages show no chapter on tariffs or pay.
- Baedeker, Switzerland, 17th edition, 1897: fares, coach fares, postage.
- German statistical yearbooks, 1936 and 1939 files (Mannheim University Library): Swiss Federal Railways 1933-1935 and 1937-1939.

## Choices
- Years are given as printed. No fiscal year end is printed in the tables used, so that field is empty.
- Baedeker prices have no year of their own, so year is empty and the summary names the 1897 guide.
- Baedeker prints two or three fares without naming classes. The class field gives the position ("first fare printed") and does not claim a class.
- "3 fr. 5" and "8 fr. 5" are read as 3.05 and 8.05 francs; each fits the other fares on its line.
- _words is set on the fare rows only, because "9 fr. 30" does not match 9.30 in the script's check.
- Money for 1868-1885 is per kilometre of line and is labelled that way in the currency and railway fields.
- Freight revenue covers baggage, animals and goods in the Swiss tables. In the German tables passenger revenue includes baggage.
- Prices for coach, letter, telegram, salt and grain are everyday prices.

## Sums checked
- Every accounts row: revenue parts against total, and total revenue minus cost against surplus, where the table prints them. Tonne-kilometres 1886-1901 were added up too.
- 1891, all Swiss railways: the three receipt columns add to 94,192,075 but the page prints 94,192,055. The printed total fits the printed surplus and is kept.
- 1900, cable railways: the book prints a surplus of 623,758, but revenue minus cost gives 625,758. The surplus is left out.

## Skipped
- sses.swiss (food prices of October 1911): the site showed a "Please wait while your request is being verified" screen. The PDF then opened by itself and its first page was seen, but the batch rule is to skip sites with a bot check, so nothing from it was used.
- Swiss statistical yearbook 1928 on bfs.admin.ch, and a second file on the same site: the browser only downloads them, so no page could be read. A text summary from the fetch tool gave page numbers only.
- HathiTrust was not opened.

## Gaps
- No railway pay and no freight rates were found in the pages read.
- Nothing for the 1920s, 1936 or the 1940s, and no company accounts from before 1868.

## After the check
- 98 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
