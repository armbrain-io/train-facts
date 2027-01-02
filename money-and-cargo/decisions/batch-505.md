# Batch 505 decisions: New Zealand railways, years to March 1950 to 1958

## Source

- New Zealand Official Year-Books 1950, 1951-52, 1953, 1954, 1955, 1956, 1957 and 1958, on the Stats NZ site (CC BY 4.0, already credited in the README). They are typed online editions, not scans.
- Only the "Latest Statistical Information" insert near the front of each book was read. The main railway section further in was not reached in any book.
- The address in the plan spelled the folder "Year-Books" and failed. The working spelling, already used in this dataset, is "Yearbooks".

## How the figures were read

- The text was read with the page fetcher, which returns quotes picked out by a small model, not the raw page. The browser could not read the 1954 and 1955 books, so no figure was seen on the page itself. A check against the displayed page is still worth doing.
- To guard against slips, each railway figure for 1950 to 1957 was compared with at least one other Year-Book that repeats it. The 1958 figures, and the 1957 revenue and expenditure, appear in the 1958 book only and were read twice. Every pay figure used was read twice.
- Dashes and spacing in the quotes are as the fetcher gave them.

## Choices

- 94 records: 9 accounts, 29 shipments, 24 railway wages, 32 everyday prices (pay in non-railway jobs). No fares and no freight rates.
- Accounts use the "Railway operation" lines. Totals that include road motor and other subsidiary services are in the summaries.
- net_result is empty because the table prints none. Route length, passenger revenue and freight revenue are not in the table.
- The table names no railway beyond the word "Railways", so the railroad field says that.
- Amounts keep the printed shillings and pence columns ("192 8" is 192s 8d); the summaries spell them out.
- Pay is headed "prescribed minimum average weekly wage rates". The 1951 heading prints "proscribed"; it is quoted as printed.

## Mismatches

- The cargo lines add up to the printed total in every year except 1954 (9,634 against 9,635) and 1958 (10,333 against 10,332).
- Net ton-miles for the year to March 1953: 1,060 million in the 1953 book, 1,063 in the 1954 and 1955 books. The later figure is used and the summary says so.
- Railway road motor journeys for 1955: 19,956 thousand in the 1955 book, 19,946 in the 1956 and 1957 books. Not recorded.
- For 1951 and 1952 one figure covers coal, lime and manures, and other goods together. For 1951 the online text puts it on the coal line, but the sum shows it is the combined figure.
- Coal miners' pay per shift is 50s 7d for March 1954 and 47s 9d for March 1955. Both were read twice and kept as printed.

## Sites skipped and gaps

- www3.stats.govt.nz, 1960 and 1961 books: the page fetcher reported an error at the site, with no reason given. Not tried again.
- The command line cannot reach the Stats NZ site from this workspace (network setting). No way round was tried.
- Missing: fares, freight rates, fuel costs, separate coal tonnage after 1950, and the year to March 1959.

## Check, January 1, 2027

- All 94 records and the game note were removed. The checker's browser could not read any of the eight cited Year-Books (1950, 1951-52 and 1953 to 1958); the smaller 1945 book on the same site opened normally. This is a reading failure, not a refusal.
- Nothing was found wrong: no figure could be compared with its page. The sections above describe the records as first researched, before removal.
- All 94 rows were removed at the check because no cited Yearbook page could be read directly. The figures are not confirmed; a reader that can open these Yearbooks could redo the batch from the same pages.
