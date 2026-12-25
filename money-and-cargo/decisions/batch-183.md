# Batch 183 - Spain, 1954 to 1963 (railway pay by job, trade pay, railway materials and fuel)

- All rows come from scanned pages of the Spanish statistical yearbooks on ine.es, checked with the page fetcher first and then read on the page image.
- Pay is the net daily pay (remuneración líquida diaria), the legal minimum in the first pay zone. It is not the same measure as the gross hourly pay in batch 153, so the two must not be mixed.
- Railway pay was kept for 1954 and 1957 only. The same tables print 1955 and 1958, but batch 153 already has those jobs and years. For the other trades the same two years were used.
- The 1954 table has a line saying Sundays and holidays are included. The 1957 table does not have that line. The 1954 summaries say so.
- The first pay table (1954 and 1955) is from the 1956 yearbook: the footer of the page image says Anuario 1956.
- Notes (1) and (2) in the pay tables mean a normal day of six and seven hours. Only the coal driller row carries one (2), and its summary says so.
- Railway materials, coal, oil and food are wholesale prices from the 1962 yearbook. The word pesetas is in the heading on the first page of that table, so the currency quote links there.
- Price check: price divided by the printed index should give nearly the same base in each year. It does within 0.2 percent for most rows, within 0.8 percent for fine anthracite, fine bituminous coal, lignite and high-voltage electricity. Screened bituminous coal of 1959 is 2 percent off; the nut and small sizes, not used here, show the same gap that year, and the digits are clear on the page, so the row was kept as printed. No totals are printed.
- Oak sleepers: the unit is printed as "m.", kept as printed. The 1961 price was left out because its last digit is broken.
- Some decimal commas in the price table are worn and look like points. They are written as commas.
- Wagons, cars and trucks in the same price table were left out because vehicle prices are not part of this dataset.
- Lana and Hilos comerciales rows were not used: the 1963 yearbook prints the 1954 figures of those rows the other way round.

## Skipped

- 1963 yearbook, net pay (td=21067) and base hourly pay (td=21069) of 1954 and 1962: both opened. No money is printed on them or on the pages before them (printed pages 283 to 286), so there are no 1962 pay rows. In leads.
- td=21058 and td=21060: the page fetcher got empty pages. Not opened further.
- boe.es and HathiTrust: not opened. No site blocked the reading.

## Gaps

- No retail price table was found in these files, no 1962 or 1963 rows, and only two railway jobs.

## After the check
- 69 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
