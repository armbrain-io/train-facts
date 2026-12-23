# Batch 072 - Canada, 1900 to 1969, thin decades

- All sources are yearly federal railway statistics on publications.gc.ca, read from the scanned pages: volumes for 1908, 1922 and 1940, plus Railway Transport 1958 part V and 1965 parts II and VI.
- Link page numbers are pages of the PDF. In the 1940 volume the PDF page is the printed page plus 2; in 1965 part II also plus 2; in 1958 part V plus 2.
- Money is Canadian dollars or cents as printed. National rows use "All steam railways in Canada" up to 1940 and "All railways in Canada" after that, as in batch 051.
- Average receipts per ton-mile, per ton, per passenger and per mile are averages, not tariffs or printed fares, and are labelled so.
- The 1908 figures are for the year ended June 30. The 1917 and 1918 tie and fuel figures are for years ended June 30. Later years are calendar years.
- In accounts, passenger_revenue is the whole passenger service (mail, express and so on), because that is the column that adds up to the printed total. net_result is earnings less running costs, before interest.
- The 1935 to 1940 tables print English labels on the left page and French labels on the right. Years 1938 to 1940 are on the right page, so those rows quote the French line with a translation and cite the English page for the cargo or job name.
- The 1965 accounts table prints "Canada Pacific"; the revenue table prints "Canadian Pacific". The record uses Canadian Pacific, the name on page 9 of the report.
- "Tons" are left as printed. The 1908 volume heads its freight total "2,000 lbs." (page 16); no such note was seen in the later volumes.
- Clearing snow is filed under repairs because no closer kind exists.

## Totals and checks

- Every account row adds up across (passenger + freight + other = total; total - expenses = net). Whole columns of the company tables were not added down.
- Every 1922 rate and fare was checked by dividing revenue by ton-miles or passenger-miles. Every 1921, 1939 and 1965 wage was checked by dividing pay by hours.
- Cargo columns used for 1908, 1922 forest and manufactures, 1937 agriculture, and 1940 were added and match. The 1922 mines column adds exactly when anthracite is read as 4,571,101.
- 1908 maintenance of way items add to $20,753,598.18; the printed total is $20,778,609.78. Difference $25,011.60, not explained on the pages read.
- 1908 fuel: the text says $3.19 a ton, but the totals on the same page divide to $2.97. The printed price is kept and the summary says so.
- 1922 Kent Northern fare (5.946 cents) does not match its own revenue and passenger-miles (6.36), so it was left out. Sydney and Louisburg was left out because one digit of its total is unclear.
- 1965 freight and passenger rates could not be checked by division (ton-miles are in another volume). Two footnotes on water transfers are printed under that table; no mark could be seen on the figures used.

## Sites skipped

- None refused. publications.gc.ca shows an "archived" page before each PDF; one click opens it.

## Gaps

- No station-to-station rate or fare and no Crow's Nest rate. No everyday prices. For the 1950s only shipments; for the 1910s only fuel and ties. No revenue by cargo and no from-to flows.

## After the check
- 114 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
