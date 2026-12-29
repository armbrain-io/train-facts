# Batch 447 - Canada and New Zealand, 1950 to 2025, official statistics

117 records, all for Canada: 22 rates, 16 fares, 47 accounts, 32 shipments. No New Zealand rows, no wages and no costs.

## Sources and terms

- Statistics Canada, Historical Statistics of Canada, Section T (PDF on www150.statcan.gc.ca): tables T39 to T78, 1946 to 1975. Read on the page images. The tables are typeset, not scanned.
- Statistics Canada, table 23-10-0057-01, release of 2026-04-28: freight tonnes and passengers, 1986 to 2024. Read from the official web table in the browser.
- Both are used under the Statistics Canada Open Licence. The checker read the licence on its own page: it grants a "worldwide, royalty-free, non-exclusive licence to: use, reproduce, publish, freely distribute, or sell the Information" and Value-added Products. It asks for this notice: "Adapted from Statistics Canada, name of product, reference date. This does not constitute an endorsement by Statistics Canada of this product." The main page of the historical statistics prints no copying ban; it says the 1983 edition was jointly produced with the Social Science Federation of Canada, and the licence leaves third-party rights with their owners.
- Stats NZ copyright page, read in the browser: content is under Creative Commons Attribution 4.0 unless marked otherwise. No New Zealand figures were taken, see below.

## Choices

- Freight tons 1950 to 1974 are the printed "Total" of series T50, as in batch 051. It leaves out freight handed over by connecting Canadian railways. Series T39 counts that freight too and is higher.
- Currency is "dollars (as printed)" and "cents (as printed)": the tables print only dollars and cents.
- 1965, 1966 and 1975 were left out where batches 051, 072 and 136 hold the same item.
- 1986, 1992 to 1997, 2005 to 2009 and 2022 to 2024 were left out of the traffic rows because earlier batches hold accounts for those years.
- Average pay was not worked out from the pay totals in series T79 to T82: the book prints no average.
- The 1956 average freight rate was left out: printed 1.489 cents, but freight revenue divided by ton-miles gives 1.408.

## Checks (1950 to 1964 and 1967 to 1974)

- Operating expense parts add up to the printed total in every year, within rounding of the last digit.
- Total earnings are 3.7 to 5.1 million dollars more than rail line plus incidental earnings in 1950 to 1956. The footnote says total earnings include water line revenue.
- Freight loaded in Canada plus freight from United States railways misses the printed total in two years: 361 thousand tons short in 1964 and 681 thousand tons over in 1967. Series T39 agrees with the printed total in 1967. Both summaries give the size.
- The five cargo groups fall short of the total by 160 to 2,284 thousand tons in 1954 to 1969, except 1967. The table does not say why. From 1970 the groups add up to total carload traffic.
- From 1967 the printed average rate per ton-mile is about 1 to 2 percent above freight revenue divided by ton-miles. The book does not explain it; the summaries say so.
- Passenger averages agree with revenue divided by passengers and passenger-miles in every year used.

## Weak points

- The checker opened both title footnotes of table 23-10-0057-01: companies enter and leave the count, and the set of regional and short-haul carriers changes regularly. Every summary from that table now says so.
- The release of 2026-04-28 says one company was added in 2018, "a break in the series". The 2018 to 2021 summaries say so.
- That release prints 330.2 million tonnes for 2019 as total freight volume; the table prints 401,001 thousand tonnes of revenue freight. The 2019 summary says so.
- The table gives no reason for the fall in passengers between 1989 and 1990 or in 2020, so none is stated.

## Skipped

- New Zealand Official Yearbooks 1951-52, 1958, 1962 and 1984 on www3.stats.govt.nz: the browser could not read them (a reading failure, not a refusal). The page fetcher stops before the railway section.
- The CSV download of table T59 to T73: the browser could not read it, so the PDF of the same tables was used.
- Pay by job group 1986 to 2024: already held by batch 379 (the brief named 386, which covers Portugal).
- Money tables for 1976 to 1985 and after were not reached.

## After the check
- 117 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
