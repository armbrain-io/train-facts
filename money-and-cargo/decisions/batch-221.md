# Batch 221 - East Germany, 1949 to 1989

- Sources: scanned pages of the East German statistical yearbooks for 1955 (printed 1956), 1976 and 1989 at Mannheim University Library, one PDF per page. Every number was read on the page image and every cited page link was loaded on its own.
- Money: East German Mark. The 1976 yearbook prints only "Mark" and uses it for every year back to 1950. Nothing was converted.
- Railway name: the 1989 yearbook says only "Eisenbahn", so those rows are called "East German railway (Eisenbahn)", as in batch 118. The 1955 yearbook and the 1976 pay table name the Reichsbahn. Both are the same railway.
- Accounts rows hold traffic only. No page read prints railway income or costs.
- Passengers leave out the Berlin S-Bahn (footnote 1 in the 1989 book, table title in the 1955 book). The S-Bahn has its own two rows. Its row name says Reichsbahn because the table title says these are the Reichsbahn's services.
- Passengers by fare group are kept as shipments ("million passengers"), since the fares file needs a price. Commuters are all trips by season-ticket holders (footnote 3), and the reduced-price group has no season tickets (footnote 4).
- Goods by kind leave out goods received across the border. Footnotes for 1950 (ores with metals, building materials with cement, grain with flour, potatoes with vegetables) are in the summaries.
- Goods from the 1955 yearbook stand on a two-page spread. The left page holds the year and railway, the right page repeats the row number. The unit heading "1 000 Tonnen" is split by the fold: "1 000" on the left page, "Tonnen" on the right. The unit fact cites the right page and the unit_multiplier fact cites the left.
- Pay for 1975 was not used here: the year carries a small triangle mark whose meaning was not found.

## Totals checked
- Passenger groups add up to the total, or miss it by 1 million (1980, 1988). Passenger-kilometres miss by 1 in 1982 and 1983.
- Goods sent plus received miss the total by 1 thousand tonnes in 1975 and 1984. All other years agree.
- Goods by kind: 1980, 1987 and 1988 agree, 1985 misses by 1. For 1960 and 1970 the kinds do not reach the total; footnote 4 says totals for 1960 to 1975 include goods brought in by ship and not split by kind.
- 1955 yearbook, goods by kind: 1950, 1952, 1954 and 1955 add up. In 1953 the kinds as read come to 163,886 against 163,866 read as the total, so no 1953 row by kind was used.
- Building materials 1950 looks like 15,084 in the small print of the 1955 yearbook, but only 13,084, the figure in the 1989 yearbook, fits the total. 13,084 is used.
- Goods sent in 1950 are 120,017 thousand tonnes in one table and 118,767 in the table by kind. The 1955 table by kind covers standard gauge only.

## Sites
- The Mannheim server timed out for a few minutes (connection timeout, not a refusal) and then worked again. Page 217 of the 1989 yearbook, which had failed for batch 118, loaded.
- No site refused, and no site was skipped for a block. HathiTrust and the statistical library were not opened.

## Gaps
- No freight rates found, no railway income or costs, no pay by single job, no fares after 1975, nothing for 1949, and nothing by season.
- The yearbooks for 1956, 1960, 1970, 1975, 1978 and 1985 were not opened.

## After the check
- 100 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
