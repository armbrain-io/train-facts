# Batch 097 - United States, 1840 to 2000, from unused leads

## Choices
- Seven sources carry the batch: a travel guide with winter 1848 pages, a 1930 labor bulletin on Pennsylvania Railroad pay, a 1921 bulletin on shop prices, the federal railway abstract for 1939, a 1964 Kansas State University report on grain rates, and scanned fare pages of the Santa Fe (1959), Union Pacific (1962) and Penn Central (1971).
- 1848 guide: only pages headed "Winter arrangement, 1848" are dated 1848. The Boston to Portland page prints no year, so its three rows have an empty year.
- 1848 southern fares name a mail line, not a railroad, so railroad is empty.
- Pennsylvania Railroad pay: average monthly earnings, not wage rates. The pay rolls behind them change: three divisions for 1900, four divisions for 1905 to 1920 and the whole system from 1921. Each row says which. The 1927 column covers nine months only and was not used.
- 1939 accounts: net result is "Net income (after fixed and contingent charges)". Revenue per ton-mile is in the rates file with rate_kind empty, because the page does not call it an average.
- Grain rates: the 1931 columns were not used. The 1935 column is headed "Prescribed". For 1963 the rate in force is the amount; the truck rate and the proposed rail rate are in the summary. Halves are printed as fractions, so those rows carry "_words".
- Table 6 years are crop years beginning in July.
- Kansas City wheat shipments: the table prints no unit, so unit is empty.
- 1962 seat charges: two lists print no date; the year comes from the host site's index of the timetable.
- The country for the Kansas tables is cited to the grain report's footnote naming "United States, Interstate Commerce Commission"; for the 1939 abstract it is cited to the abstract's own page naming the Commission and the U. S. Government Printing Office.
- The 1939 abstract calls itself preliminary; its summaries say so.

## Totals checked
- 1939, Northwestern region: miles, three income columns, total income, three cost columns and total cost add exactly to the printed region totals.
- 1939, Central Western region: all money columns add exactly. Miles add to 56,577 against 56,368 printed; the gap of 209 is a third of the 627 miles of a leased railroad that reported for eight months only.
- 1939 income per ton-mile was recomputed for every road read (31). All agree to the last digit except Great Northern (printed figure read as .00,918, computed .00919); that figure was not used.
- 1939 passengers and net income add exactly to the printed totals of both regions. Tons add to 184,500,959 against 184,500,180 printed (Northwestern) and 176,653,613 against 176,649,017 (Central Western); footnote 9 on page 19 says the printed tonnage totals come from a separate publication, Freight Commodity Statistics.
- Machinists' monthly pay in the table matches the text on the page before it.
- Rail share of Kansas City wheat recomputes within half a point in all eight years.

## Sources skipped
- ageconsearch.umn.edu (fruit and vegetable carloads, 1924 to 1926): the page reader opens it, but the browser shows a blank page, so no figure could be read from the scan.
- stacks.cdc.gov (coal freight rates around 1970): the browser only offers a download.
- gao.gov report of 1999: rates are adjusted for inflation, against the money rules.
- nmb.gov report of 1991: the part read by the page reader gives no pay by job.
- The ICC report for 1901 and other archive.org items ending in "goog" were not opened, because they are Google scans.
- The 1877 Delaware freight tariff was already used by batch 094.

## Gaps
- No rows for the 1850s to 1890s or the 1980s and 1990s.
- No distances for the 1959 to 1971 fares; the pages print none.

## After the check
- 101 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
