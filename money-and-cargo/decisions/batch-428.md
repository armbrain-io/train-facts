# Batch 428: seasonal traffic, month by month

120 shipment rows, all with the month filled, from five printed tables. No rates, fares, wages, costs or accounts were taken.

## Sources
- Year Book of Canada 1868, page 66 (scan on the Statistics Canada site; earlier batches recorded its open licence): Great Western Railway traffic in money, 1866. 12 rows.
- Koloniaal Verslag 1881, Bijlage Z (archive.org, marked public domain): Java State Railways, eastern lines, 1880. Goods and passengers, with receipts. 24 rows.
- Peking-Suiyuan Railway statistics 1912 to 1922, tables 10 and 12 (Wikimedia Commons scan): 1919, goods and passengers, with receipts. 24 rows.
- French transport ministry statistics for 1966, page 122 (INSEE library): SNCF tonnes by month for fuels, building materials and fertilizers. 36 rows.
- Interstate Commerce Commission, monthly revenues of large steam roads, pages 3, 6 and 7 (archive.org, marked not in copyright): freight and passenger revenue, 1915. 24 rows.

## Choices
- Canada: the table prints "$" only, so the currency is "$ (as printed)". One faint digit of November 1866 (318,238) is fixed by the half-year total. 1865 was left out because two digits are unreadable and the total cannot settle both.
- Java: the receipts are on the facing page (n368) without month names; rows were matched by their order. A small raised 5 means half a cent, so those sums have three decimals. The report had no figures for goods carried for the railway itself (footnote 1); government goods are included, mostly building material for the line (footnote 2).
- China: the month names are on the left page and the 1919 figures on the right page. The tables print no currency; yuan comes from table 7 of the same book (pay per hundred yuan of income); table 13 (income) repeats the 1919 totals of tables 10 and 12, so it is the same money. Tons are metric, as the note under table 12 says.
- France: the headings are split by hyphens on the page and are written as whole words. S.N.C.F. is printed with wide spacing.
- United States: large steam roads means yearly revenues above $1,000,000 (page 3). That page also says later, corrected figures were used.

## Totals checked
- Agree: Canada both half-years; Java goods weight, passengers and passenger receipts; China goods tons, goods receipts and passenger receipts; the three French cargoes.
- Java goods receipts: the months add up to 347,257.17, printed 347,257.11. The March line is also 0.06 over its own printed row total, so March is probably 26,828.01. The printed 26,828.07 is kept and the row says so.
- China passengers: the months add up to 1,208,846, printed 1,210,846. The May line across all years is also 2,000 short of its printed total, so May 1919 may be meant as 109,277. The printed 107,277 is kept.
- United States: the page prints no year total. The three districts add up to the national figure in every month except April, where two Southern figures are faint; the digits that can be read fit the difference.
- Canada: the page also gives receipts of 3,364,404 for "the year" in a statement dated February 1867. The twelve months of 1866 add up to 3,264,402. The two are not explained.

## Repeats
Earlier rows were searched by railway, year and month. The yearly SNCF totals for 1966 are in batch 078; these rows are the months. The Java line's yearly cargoes for 1878 and 1879 are in batch 373.

## Gaps
Russia, Japan, India, Germany, Scandinavia and Latin America were not reached. Crop-movement reports were not reached either. No site refused.

## Reuse terms
- INSEE library (terms of 29 April 2026): publications of the official statistical service "can be reused, including for commercial purposes, without a licence", keeping the data intact and naming the source. The page for this yearbook also lists its rights as public domain.
- Statistics Canada open licence: "use, reproduce, publish, freely distribute, or sell the Information".
- archive.org: the Dutch report carries the Public Domain Mark; the US report is marked NOT_IN_COPYRIGHT.
- Peking-Suiyuan book: the Wikimedia Commons file page could not be opened; a copy of that page on another site shows public domain tags.

## After the check
- 120 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
