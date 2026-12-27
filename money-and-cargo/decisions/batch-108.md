# Batch 108 - Canada, best unused leads

## Sources used
- Railway Statistics of the Dominion of Canada for the year ended June 30, 1914 (publications.gc.ca). PDF page = roman page number up to page 63. The site shows an "archived" notice first; press "Continue to publication".
- The Canada Year Book 1952-53, page 756 (title page opened: Ottawa, 1953): Canadian National traffic for 1950 and 1951.
- Page 798 of the yearbook that Statistics Canada files under 1968: cargo for 1962 to 1966. The title page was opened by the checker: Canada Year Book 1968, Dominion Bureau of Statistics. The table prints its own years.
- Rail in Canada 1997 (Statistics Canada, dated March 1999). PDF page = printed page + 2.

## Choices
- Money: the pages print "$" and "cts." in Canadian government reports about Canada. No cited page names the currency as Canadian, so the labels are "$ (as printed)", "cts. (as printed)" and "cents (as printed)".
- "All steam railways in Canada" is used for 1914 and before. The report treats electric railways separately.
- Only 1914 is printed as a year ended June 30, so fiscal_year_end is empty for all other years.
- passenger_revenue is ticket sales only for 1914 (the report says so). For 1885 to 1906 it is the "Passengers" column and for 1992 to 1997 the "Passenger transportation" column. Batch 072 used the whole passenger service.
- Averages per ton, ton-mile, passenger and mile are averages, not tariffs. For Canadian National 1950 and 1951 the rate rows do not say "average", so rate_kind is empty.
- The 1914 report warns that its daily pay averages come from an "admittedly imperfect" system. Every such row says so.
- 1914 cargo tons count freight again when it passes to a connecting line (page xxxi: net tonnage 81,490,666 against 101,393,989).

## Totals checked
- 1914 cargo: all five groups add up to the printed class totals. 1966: all groups except animal products were added and match.
- 1914 taxes add up to $2,822,774.35. The income account on page xxiii prints $2,786,331.76. No explanation was seen on the pages read.
- 1914 tie costs add up. 1907 tie costs add to 1,914,505 against 1,912,505 printed. The 1907 cedar price (28.8 cents) does not fit its own cost and number (38.8), so it was left out.
- Oak and hemlock 1914 differ from cost divided by number by 0.1 cent.
- Accounts for 1885, 1895, 1899, 1904 and 1906 add up within 2 dollars. Years where the scan or the print did not add up (1880, 1881, 1882, 1884, 1896, 1898) or where running costs do not fit the printed percentage (1875, 1894) were left out, and so were 1892 and 1893, where two tables print different tons.
- 1885 rate per ton (1.371) does not fit its own figures (1.362) and was left out. Carpenters' pay for 1907 ($2.99, against $2.19 in 1908) and trackmen's pay for 1914 (last digit unclear) were left out.
- 1992 to 1997 income and costs were added across and match exactly in every year. For 1995 the report's text says costs climbed to $7.3 billion while its table prints $8,453,734 thousand; the table figure is kept.

## Sites skipped
- None refused. The page fetcher gets only the archive notice for the 1914 report and garbled text for the two yearbook pages, so all figures were read from the scans in the browser.

## Gaps
- No tariffs, station-to-station fares, everyday prices or French-language sources. Nothing before 1875, and nothing for the 1920s to 1940s, 1970s, 1980s or after 1997.

## After the check
- 90 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## After the second check (batch 341)
- 90 records compared again, none removed. Footnotes and one missing page link were added; see decisions/batch-341.md, which also holds an open question on the reuse terms of publications.gc.ca.
