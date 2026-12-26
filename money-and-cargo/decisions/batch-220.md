# Batch 220: Italy, 1906 to 1914

Read on December 25, 2026. Every cited page was opened in the browser as a page image on archive.org.

## Sources used
- State Railways annual statistics for 1912, part I (item Statistica-dell-esercizio-FS-1912, printed March 1914). It prints 1908 to 1912 side by side.
- The same for 1914 (item Statistica-dell-esercizio-FS-1914, printed May 1916). Used for 1913 and 1914.
- Both are Google scans held openly on archive.org, with no "Original from" library line. The 1914 volume carries a stamp of the national library in Rome.
- Baedeker, Central Italy and Rome, 15th edition, 1909 (item centralitalyrom00karl), introduction pages only.

## Choices
- Years are calendar years. Batches 034 and 135 hold the State Railways by financial year (July to June), so nothing is repeated.
- Accounts use the row for the whole State network with the Messina ferries. The page prints no net result, so net_result is empty.
- For 1910 to 1912 the 1914 volume prints higher receipts and costs because it adds the harbour services of Venice and Genoa (its notes on pp. 316 and 384). The 1912 volume's figures are used and the later ones are given in the summary. The 1913 and 1914 rows include the harbours.
- Tables spread over two facing pages: names and years are quoted from the left page, money from the right page, matched by row letter, row number or row order.
- Wages are averages printed by the table for one employee and are full staff cost (salary, allowances, income tax on allowances, contributions, accident money), not take-home pay. In the all-staff rows for 1908 to 1910 the averages stand in the column headed 1911, in the rows of their own year.
- The staff groups of the two volumes differ (the 1914 volume splits rolling stock from traction), so the names are kept as printed. Branch subtotals, the ferry crew and 1913-14 temporary head-office staff were left out.
- Fuel, sleepers and track renewal are year totals, not unit prices. The rows for coal and briquettes are parts of the fuel total.
- Guide prices: the guide is dated 1909 but the pages do not date the prices, so year is empty. It prints "fr." and "c."; the currency is kept as printed. Prices given only as ranges were left out. No railway is named for the Chiasso to Rome ticket or the luggage charge, so that field is empty.
- _words is set only on the two fare rows, because the page prints "39 fr. 50 c."

## Checks
- Receipts, costs and complementary costs add up to the printed totals for all seven years and for the Sicilian lines.
- Fuel for locomotives and railcars adds up to the printed totals for all seven years.
- Rolling stock renewal for 1911 is printed 13,248,209 in one row and 13,248,909 in another; the second fits the total. It appears only in a quote.
- The ferry crew average for 1912 is printed 2,336.96 in one volume and 2,336.60 in the other, so it was not used.

## Skipped
- Baedeker, Italy from the Alps to Naples (item italyfromalpston00karl): its text search answered with a client error, so the item was not opened.
- trenidicarta.it, ebiblio.istat.it, the 1880 volume and HathiTrust were not opened.

## Gaps
- Nothing for 1906 and 1907 (see leads: 1906 and 1910 volumes). No goods by kind, no freight tariffs, no pay by single job, no passenger numbers.

## After the check
- 84 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
