# Batch 055: Belgium, Switzerland and the Nordic countries

## Choices
- Money is kept as printed: Belgian francs and centimes (1835-1840), Norwegian and Swedish kroner/kronor and øre/öre, Danish kroner, Swiss francs and centimes, Finnish marks (markka). No row falls in the time of the rigsdaler, riksdaler or speciedaler accounts, except that the Norwegian table for 1855 and 1870 was printed in kroner in 1905; the summaries say so.
- Split years are written as the source prints them (1904-05, 1899/1900, 1871/75). The Swiss 1871/75 and 1876/80 rows and the Swedish 1866-70 row are yearly averages.
- Danish private lines: a footnote says the operating years of the East Zealand and Lolland-Falster lines match calendar years, so Lolland-Falster and Maribo-Bandholm are dated 1899. The footnote mark beside Maribo-Bandholm is small; it is read as 3 because it matches the mark on the East Zealand and Lolland-Falster lines that note 3 names, and note 8 is about a different line.
- The Belgian goods table prints francs and centimes in two columns. Prices under one franc are entered in centimes. The page before it is the title page of tariff no. 2, dated by an order of 19 July 1840; it also says that loads under 500 kg paid as 500 kg for the time being.
- That order cut some first category goods by 10 percent from 1 December 1840; the coal and fish summaries say so. Marble and beer are not in its list.
- Belgian fares of 62½ and 12½ centimes keep the printed fraction.
- Swedish rates, fares and pay from the 1914 handbook have no year, because the book says only "at present"; the summaries give the printing date.
- The Swedish 2025 track charges come from the edition of 29 September 2023 of the 2025 network statement. Checked December 2026. Later editions exist and were not compared.
- The Finnish figures come from a later central bank study and are gross output worked out by its author, not printed company accounts.
- Norwegian goods figures for fish, butter, pulp and planks stand on the page facing the railway names. Rows were matched by adding both pages; the sum equals the printed total for every 1902-03 and 1904-05 row used from that page.
- build.py does not know the word øre or the sign SEK, so the batch was built with a small wrapper that adds those two words and leaves the check itself unchanged.

## Total check
- Receipts less costs equals the printed result in every account row with all three figures.
- Danish state receipts, Swiss receipts and Norwegian 1950-51 receipts add up to their printed totals.
- The six Belgian years of receipts and of spending add up to the printed six-year totals (15,193,938.78 and 10,626,477.09 francs), including the two years not used as rows.

## Sites skipped or limited
- belgiantrain.be sends its tariff file as a download, so it could not be read on the page; no figure used.
- otos.stat.fi (Finnish railway statistics) also downloads, and several files did not open; no figure used.
- sses.swiss (Swiss statistical journal) first showed a "please wait while your request is being verified" page. Nothing was pressed; it opened by itself and the 1881 table was read. If that counts as barring automated readers, drop the Swiss rows (FARE and ACCT for Switzerland, and SHIP for 1881).
- ekeving.se is a private site on Swedish railways. It thanks the railway museum and regional archives but does not say where each scan comes from. The checker found no holder mark on the rate book and no sign that it was copied from a site that refused us, so its five rows are kept.
- The archive.org word search for the Swiss book in the leads file failed.

## Gaps
- Iceland: no public railway found or searched in depth; no rows.
- Switzerland has no published fares, freight rates or pay. Finland has receipts only. Belgium has nothing after 1840.
- Pay is only for two Swedish jobs. No everyday prices.
- Nothing between 1913 and 1948, and nothing between 1951 and 2025.

- sses.swiss showed a short "request is being verified" page that cleared by itself with nothing pressed. The site let the browser through, so its rows are kept.

## After the check
- All 100 records kept; the checker changed summaries, quotes and two game notes. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.
