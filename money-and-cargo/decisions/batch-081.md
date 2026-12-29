# Batch 081 - Netherlands, 1900 to 1990

- Main source: scans of the weekly journal Economisch-Statistische Berichten (1919 to 1983) on esb.nu, the journal's own site. Every number was read on the scanned page. The page fetcher opened the journal's site; three of the scan files were also tested directly with it and opened.
- Money: guilders and cents. The journal prints guilders as "f". Accounts for 1955, 1962 and 1967 are in millions of guilders.
- The yearly figures for 1921 to 1926 come from articles that compare Swiss and Dutch railways. The first figures in each printed row are Swiss; only the Dutch ones are used. The sign "÷" in those tables means minus.
- Freight and passenger fares for 1926 come from the tariff that started on 1 July 1926. The old goods rates beside them applied until then and are labelled old. Both carry the year 1926.
- The letters in the goods tariff: A 5 means class A with at least 5,000 kg, A 10 at least 10,000 kg, A 15 at least 15,000 kg, and so on. The new rates were recalculated from the printed base prices for 100 km and agree.
- Receipts for November 1918 are for one month, so they are shipment rows with a season, not yearly accounts. The 1917 column has a footnote mark and was left out.
- Pay ranges ("f 12 to f 16") are two rows, lower end and upper end. A lowest railway wage of f 30 in larger towns was left out because its sentence does not print the period.
- Average income per passenger-kilometer (1977 and 1981) is in the fares file and marked as an average.
- Passenger income for 1967 includes a state contribution of 35.0 million and 2.7 million for baggage.
- The data file sets a dummy table text ("f = gulden") because the build tool does not know "f 28" or "f. 60,50" as a money mark. That text is never written to the output; every field has its own quote.

## Totals checked

- 1921 cost list: the items add up to 47,509,397 and 64,541,589 as printed.
- 1925 and 1926 income by kind adds up to the printed totals (162,668,000 and 163,389,000).
- Income and costs per kilometer for 1921 to 1926 divide out to the same route length in all three tables.
- 1967: both tables add up.
- 1925 to 1926 coal: the price drop (2.44) times 731,000 tons is 1,783,640, but 1,711,000 is printed. The price of 12.17 for 1925 may be a misprint. Kept as printed and said in the summary. The same journal printed 11.33 for 1925 on 1 September 1926, for coal used to pull trains; both figures are kept.

## Sites skipped

- nbn-resolving.org, the route to the Hamburg copy of the 1907 yearbook: refused the page fetcher (bot protection). Not tried any other way.
- Delpher was not searched.

## Gaps

- 1900s: only total tons for 1906. 1940s: nothing. 1930s: one fare.
- No shipments by product in tons, no named jobs with pay outside 1922, no everyday prices.

## After the check
- 102 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 6 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
