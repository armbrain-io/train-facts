# Batch 001 - United States, 1890-1899 (pilot)

- Sources are scans of government reports, read from the page images: the 1898 USDA bulletin on rail rates (Internet Archive), and Department of Labor bulletins of 1901 and 1903 (FRASER). Links in the facts file point at the page read.
- Route tables that name no railroad are recorded with the railroad field empty.
- Rates the bulletin calls "average rates" are marked `average`, including those built from published tariffs.
- Amounts printed in cents are recorded in `US cents`; amounts printed in dollars in `US dollars`. Units the schema does not list are written `other: <unit>`.
- Metric conversions are given only where the source unit is unambiguous: 100 pounds, long tons and miles. Rates per ton-mile, bushel, barrel, dozen and quart are not converted, because the table does not state the ton or measure used.
- Wage years end June 30. Wage figures are averages for all railways reporting to the Interstate Commerce Commission.
- Prices in the costs file are wholesale averages, not what a worker paid in a shop. They are not tied to one town.
- No record yet for farm day pay, bread or a night's lodging. The 1943 farm wage PDF at ageconsearch.umn.edu loaded blank in the browser and was skipped.
- No accounts or shipments rows in this batch yet: no page with them was opened and read.

## After the independent check

- 105 records checked against their scans, none removed, no number wrong. Most changes made quotes show the value they support. Every change is in `batch-001-check.csv`.
- RATE-001-035: the source prints "Clarendon, Kans.", likely a slip since the other towns are in Pennsylvania and New York. It is recorded as printed.
- `tools/build.py` must not be rerun for batch 001 from the old data file, because that would overwrite the checker's fixes.
- Method for later batches: each field's quote contains that field's value (row or column heading), titles and footnotes are copied word for word, and nothing printed is silently corrected.

## After the second check (current quote rules)

- All 105 records were read again on their scans. No amount or year was wrong and none was removed.
- The passenger tables print only "Rate(s)", not a ticket or a one-way basis, so `per_unit` is empty for FARE-001-005 to 022.
- RATE-001-037 and 038 now use the printed "gross ton"; the metric figures take it as 2,240 pounds.
- The wage bulletin warns that most trainmen's day was counted in miles run and that averages are a rough estimate. Wage summaries now say so.
- The 1903 price bulletin does not print the country beside its tables; the country quote names the New York market instead.
- Table I of that bulletin describes each price series. Only its coal and coke page was read, not the entries for rails, eggs, coffee, cheese and milk.
- Country quotes for the 14 cost rows name the New York market, which is accepted as naming the country.
