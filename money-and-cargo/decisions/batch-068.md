# Batch 068 - Spain, 1848 to 1935

94 records: 17 rates, 13 fares, 15 wages, 11 costs, 27 accounts, 11 shipments, plus 8 game notes. All figures were read on page images or PDF pages, none from machine text.

## Sources used
- Official railway guide with 1866 on its cover: fares p. 12, 33 and 39, parcels p. 44, international goods tariffs p. 49-51. None of these pages was used by batch 035.
- Reseña geográfica y estadística de España, 1888 (scans on ine.es): table 26 (p. 438-441), table 30 (p. 446), table 34 (p. 450).
- A modern article on the Valencia railways (pay list of 1858, p. 11), which cites a file of the public works ministry.
- A modern article on Valencian farm exports (p. 507, 518-520), hosted by the agriculture ministry.
- "El problema de los ferrocarriles españoles" (library date 1933): pay bills p. 103.

## Choices
- Money: in the 1866 guide, reales de vellón where the page prints "Rvn." and plain reales where it prints only "Rs." or "R. C.", reales in the 1858 pay list, pesetas from 1867 on (table 30 prints pesetas for every year, 1867 included).
- The guide does not date its prices, so year is empty on its fares and rates. Only the cover price of the guide is dated 1866.
- The fresh fruit tariff to Paris prints no money sign; its currency is empty.
- The southern tariff to France gives one price for a whole group of stations. Alicante is used as the starting point and the summary names the group.
- The 1884 company rows are receipts and costs per kilometer worked, not totals. The currency field says so.
- The pay bills of Norte and M. Z. A. are whole-company totals, not pay by job.
- 1858 pay is given by the year; the daily figure is in the summary.
- "_words" is set on five single rows: three goods prices printed with a mark between reales and cents, one price in words, and SHIP-068-006, where the page prints "entre 1930 y 1935".

## Checks and mismatches
- Table 30: receipts less costs give the printed result for all eight years used.
- Table 26: cost divided by receipts gives the printed ratio for every line used. It does not for Sarriá to Barcelona (71.64, printed 71,61), so that line is left out. The hundreds digit of Madrid to Irún receipts is faint; 35 902,08 is the reading that fits the printed ratio of 37,07.
- Table 34: the three taxes add up to the printed totals for the rows used, apart from unclear last digits of the stamp column. For Tarragona a Barcelona y Francia in 1884 they do not, so it is left out.
- Page 33 of the guide heads two columns "1.ª C."; the middle one is not used.
- The pay list is titled Valencia to Játiva but the text and source note say Valencia to Almansa.
- The orange figures for "el trienio 1878-1879" name only two years; the year is kept as printed.
- Table 30 prints train kilometers that jump from 2.7 to 9.4 million between 1880 and 1881, so its per-train-kilometer averages are not used.

## Sites skipped
- ddd.uab.cat (farm ministry gazette, 1883 and 1885): the page fetcher got a client error. Not tried again or elsewhere.
- repositorio.bde.es (wine price study): the browser got "The requested URL was rejected". Not used.
- commons.wikimedia.org: the 1915 railway yearbook file was not found. A copy on another site was not opened.
- docutren.com tables name their source only as "ANES"; not used.
- openknowledge.worldbank.org and HathiTrust were not opened.

## Gaps
- No coal, rail or sleeper prices, no bread price or farm day pay, no ore or grain tonnage. Nothing for 1890-1904 and no pay by job after 1858.

If the checker makes fixes, do not rebuild this batch from the old data file.

## After the check
- 94 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Second recheck (batch 342)
- 83 records now stand. The 11 pay rows for 1858 and the 1850s game note were removed over the reuse terms of museodelferrocarril.org, so there is now no pay by job. See decisions/batch-342.md.
