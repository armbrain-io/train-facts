# Batch 064 - Poland, Czechoslovakia and Hungary, 1919 to 1989

See the CSV files for the records. Two rich sources give most rows: the Polish yearbooks and the Czechoslovak railway budget reports.

## Sources used
- Mały Rocznik Statystyczny 1933 (p. 49 and 97) and 1965 (p. 137, 138, 143, 196), read on the scans on the Polish statistical office's own library site, statlibr.stat.gov.pl.
- Railway budget reports printed for the Czechoslovak parliament (prints 4930 part 17 and 5329 part 10), on the Czech parliament's own site, psp.cz. This is typed text, not a scan. The site's machine text has some slips, so sums were checked.
- Hungarian timber price decree 63.200/1942, reprinted in a supplement of the forestry journal Erdészeti Lapok (p. 18), on the national library's site.

## Choices
- Money: Czechoslovak koruna (Kč), Polish złoty of the time printed (the 1929-1932 złoty and the 1953-1964 złoty are not the same money), Hungarian pengő. Nothing was converted.
- Tariff rises in Czechoslovakia (1919, 1920) are percent rises, not prices. Their currency is empty.
- Railway names stay as each page prints them: "P. K. P." in 1933 and "Polskie Koleje Państwowe" in 1965 are the same railway.
- The Polish account rows hold traffic only; the pages used have no money accounts. They cover standard-gauge lines. The 1932 cargo rows are ordinary commercial loads. Railway, army and express loads are separate in the source.
- Czechoslovak account rows for 1919-1925 are transport income, not all income. 1925 is January to July and provisional.
- The 1932 cargo year is proved by the sums: all seven columns of the cargo rows add to the printed subtotals, and those to the 1932 total.
- Hungarian ties: "Tölgy" is oak and "Bükk" is beech. The year comes from the decree number. The date it took effect was not read. The 2.20-2.30 m size and the mine ties were left out.
- Left out: the claimed 1924 rate cut of "115%" (cannot be right beside the tax cut from 30 to 15 percent), 1912 fuel prices, lubricant prices (no fitting kind).
- The budget report's yearly expense figures leave out sums booked to other chapters (its footnotes say so), so no operating cost or result is given for the state railways.

## Sums that do not match
- Czechoslovak transport income 1921: parts add to 3,805,596,750; printed 3,805,656,750. 1924: parts add to 3,889,921,710; printed 3,889,921,210. Printed totals kept.
- Polish freight 1931: parts add to 63,922; printed 63,902 (checked at high zoom). Printed total kept.
- 48 local lines 1924: the two expense groups add to 142,026,185.27; printed 142,026,190 (rounded). The total loss with interest is misprinted on the site ("23,93.860") and was not used.

## Sites skipped
- eli.gov.pl, api.sejm.gov.pl (Polish law gazette) and delibra.bg.polsl.pl: the browser got a connection timeout, twice on eli.gov.pl and delibra. The page fetcher could read them, but its answers are summaries, so no number was taken. They are in the leads.
- real-j.mtak.hu: the page fetcher got a client error. Not opened in the browser.
- 1956.archivum.org (Hungarian railway figures for 1955): opened, but the page says the figures were made for internal, confidential use. Not used.
- ksh.hu long transport series: index numbers for all transport, no railway column.

## Gaps
- No real freight rate or passenger fare in money. Nothing on the Polish mark or Hungarian korona and pengő hyperinflation.
- Hungary has only tie prices. Czechoslovakia stops at 1925. Nothing after 1964.

## Tool note
- tools/build.py does not know the money marks "zł", "Kč" and "P" (pengő), so the batch was built with a private copy that adds "zł", "kč" and "p-ben" to its list. Nothing else was changed.

## After the check
- All 87 records kept; 39 had quote and source-type fixes. The lines with the 1919-20 percent rises and the two 1925 footnotes were confirmed with the page reader only. `tools/build.py` must not be rerun for this batch from the old data file.
