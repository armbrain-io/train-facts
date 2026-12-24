# Batch 007 - United States, 1900-1909

- Three sources, all read from page images: the ICC report for the year ending June 30, 1901, the Statistical Abstract of the United States for 1909, and an undated travel handbook whose preface uses the 1900 census.
- Railroad names are kept as the ICC table abbreviates them, with the fuller name in the summary. Baltimore and Ohio and Erie rows cover only part of each road (east of the Ohio River, east of Salamanca), as the table says.
- Company rates per ton-mile and fares per passenger-mile are averages of all traffic, not posted prices. `rate_kind` is empty for the rates because the page does not print the word average.
- St. Louis to New York rates are marked `published`: the footnote says the figures are published rates since 1894. The table title also calls them average, so they are yearly averages of published rates.
- Chicago to Europe rates cover rail and steamer together. One wheat rate is by lake and rail.
- Fares from New York and the hotel price come from a handbook that calls them present but gives no date, so the year is empty. Ranges are kept as printed. The Philadelphia fare is printed 2 1/4 and stored as 2.25.
- 1901 shipments count tons on the road where they started. The 1902 to 1907 rows are totals that include tons received from other roads. Do not compare the two sets.
- The 1901 report does not say which ton it uses, so the unit is `tons`. The Statistical Abstract states short tons of 2,000 pounds.
- The 1900 national net figure is before interest and taxes and includes income from investments.
- Bituminous coal prices for 1902 and 1903 carry a source warning, repeated in the summaries.

## Totals

- The 1901 commodity column was added up: 521,337,833 tons, equal to the printed total, and its six group subtotals match.
- Total earnings of all eight companies equal the sum of their parts. The 1900 national account also adds up. No mismatch found.

## Skipped and missing

- Handbook editions of 1893 and 1899 were found and not used: wrong decade.
- Missing: operating cost, passengers, tonnage and route length by company; company accounts after 1901; livestock, meat, coal and lumber rates by route; fares not starting in New York; shop prices such as bread; farm day pay; seasonal figures.
- Independently checked against the scans; changes are in batch-007-check.csv. The handbook scan has no title page among the leaves opened. Its bound-in book list gives the fourth edition as 1909, but that list also names books of 1928 and 1929, so this copy was issued later. The recheck of Dec 24, 2026 therefore dropped "1909 edition" from the rows.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
