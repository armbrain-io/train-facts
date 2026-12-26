# Batch 293: United States, 1920 to 1975, freight rates by cargo

## Choices
- 84 freight rate rows and no other kinds. Main source: US Department of Agriculture Circular 847 (April 1950), read on page images at archive.org.
- Table 5 (1948): 17 cargoes, average revenue in cents per short-line ton-mile. "Distance" is the average haul printed in the same row. The cents-per-hundredweight and tons-per-car columns are in the summaries, not separate rows.
- Table 6 (1928 to 1949): four cargo groups for 1928, 1932, 1936, 1940, 1944 and 1948. The table calls the figure "transportation cost per ton"; page 14 says it is railroad revenue divided by tons originated, so rate_kind is average. 1949 was left out because it is marked preliminary.
- Tables 7 and 9 (June 30, 1946 and January 15, 1950): the column says "Actual", but the note says the rates came from railroad tariffs, so rate_kind is published, not actually paid. The unit is 100 pounds, in dollars.
- Rows already in batch 018 (Texas cabbage, tomatoes and cattle) were not repeated. Clarksdale to Boston cotton was left out because it went by rail and water.
- Bureau of Land Management coal note (November 25, 1969): three routes that batch 012 left. Only the Carbondale whole-train rate is tied to 1969 in the table, so the year is empty on the others. The unit is empty on the Sunnyside rows because that row does not print it. The month in "Dec. 29, 1969" is faint on the scan.

## Checks
- Table 5: every row's cents per ton-mile agrees with its cents per hundredweight and miles.
- Tables 7 and 9: the 1946 rate plus the printed increase equals the 1950 rate on every row used.
- Coal: rates divided by miles agree with the printed ton-mile column, except the Carbondale whole-train rate: $2.595 over 360 miles is about 0.721 cents, but the table prints 0.638. The Sunnyside ordinary-rate ton-mile figure is too faint to read in full.

## Skipped
- search.library.wisc.edu (Minerals Yearbook scans): "Browser not allowed". Not opened in the browser, nor through its file server.
- ageconsearch.umn.edu: its terms allow only non-commercial use, and no posting elsewhere without permission. No figure was taken from it; three of its files were looked at with the page finder before the terms were seen.
- nber.org chapter c3197 (freight rates by cargo): a book by a private publisher whose reuse terms were not checked. Not used.
- stacks.cdc.gov coal circular (Bureau of Mines 8614): the browser downloads the file instead of showing it, so the scan could not be read.
- Yearbook of Agriculture 1926: its index lists only index numbers for freight rates, not rates in money.

## Gaps
- Nothing here for 1920 to 1927 or 1951 to 1968, and nothing after 1969.
- No actually-paid rates between named places were found. Few industrial cargoes: coal only.

## After the check
- 84 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
