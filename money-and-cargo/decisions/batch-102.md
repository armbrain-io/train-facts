# Batch 102: Italy, 1860 to 1960

- One source was used: the Gazzetta Ufficiale of 17 October 1923, royal decree-law of 24 September 1923, no. 2123, read on the scanned page. It gives 33 goods prices and charges in lire.
- The batch is far below its target of 60 to 80 records, and has no fares, wages, costs, accounts or shipments. See the sources skipped below.
- The year 1923 is the year of the decree. Article 14 leaves the start date of each measure to the state railways, so the first day of use is not known.
- rate_kind is empty: the pages do not use the words published, paid or average.
- The three minimum charges (tariffs 8, 12 and 13) are marked as minimums in the cargo field and the summary.
- The four handling charges come from annex 6 of the tariffs, which covers sea, lake and river stations.
- The decree also raises passenger fares by percentages (200, 210 and 230 per cent). It prints no base fare on that page, so there are no fare rows.
- The goods list in the decree gives class numbers, not prices, so it was not used.
- Checked: the whole decree was read (PDF pages 1 to 8 for the rules, 9 to 12 for the goods list). It sets no percentage increase on these goods prices. A note on page 8 to a different charge mentions "the percentage increase in force", so an increase set by another law may come on top. Its size is not in the decree.
- There are no totals to add up in the tables used.

## Sources skipped
- trenidicarta.it: the page fetcher got a client error for the 1934-35 report. That file had been opened in the browser in the same step, before the error was known; only an empty loading screen was seen and nothing was used. The 1937-38 report opened in both, but the session's permission check then refused further page reads. Reading stopped there. Pages xix to xxii had been seen; no figure from them is used.
- archive.org, government railway statistics for 1880: some pages opened, then the permission check refused others, among them the page with the railway names. Reading stopped and nothing from the volume is used.
- senato.it 346865 and parlamento.it 327295: no refusal, but the files did not load in the browser. The page fetcher's summaries were not used for figures.
- trenidicarta.it 1957-58 report: the site names the University of Michigan Library as owner of the original, so it was not opened. The record pages for 1925-26 and 1928-29 show no file.

## After the check
- 33 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
