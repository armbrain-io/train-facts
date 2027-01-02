# Batch 566: early Prussian railways, 1839-1844

Source: the same 1844 handbook as batch 565 (archive.org item bub_gb_StFRAAAAcAAJ). Its metadata file, opened through a fetch on January 1, 2027 (Central Time), gives the Public Domain Mark, names the Bavarian State Library and says Google scanned it. No other book was opened, because these pages held enough. New here: Berlin-Potsdam, Upper Silesian running costs, and the Bonn-Cologne receipts of 1844.

## Choices

- All money is Prussian: 1 Thaler is 30 Silbergroschen and 1 Silbergroschen is 12 Pfennig (the printed sums work out this way). A printed dash in the small-money columns is written as 0. Halves and quarters are written as decimals.
- The Meile is kept as printed. The pages read do not give its length.
- The Berlin-Potsdam fares and freight rates carry no date, so their year is empty. Batch 352 has older, lower fares for the same line from a book printed in 1843, without class names.
- The Upper Silesian costs run as one period from May 22, 1842 to December 31, 1843. Their year is empty unless the page gives a year.
- The summer and winter fuel table names months but no year, so the year is empty.
- The list of cost kinds has no place for lighting or lubricants. Lighting is filed under fuel, and oil and tallow under repairs. The row names say what they are.
- Pay: only the average pay cost per Meile for enginemen and engine cleaners is filed as wages. The other pages give yearly sums for whole staff groups.
- The quote check was turned off because the tables print Thaler, Silbergroschen and Pfennig in separate columns. The data file checks instead that each figure stands in its quote.
- Berlin-Potsdam 1842 is also in batch 164 from another book (157,948 Thaler, 500,906 passengers). This book prints 163,615 Thaler, which includes money carried over and rents. Both stay.

## Totals

- Berlin-Potsdam: receipts add up for all five years. Running costs, interest and the remainder add up to the receipts in all five years.
- Berlin-Potsdam line costs: 1842 adds up, 1839 and 1843 are off by 1 Silbergroschen or less, 1841 by 10 Thaler and 1840 by about 565 Thaler. Line costs of 1840 and 1841 were left out.
- Berlin-Potsdam transport costs: 1841 and 1842 add up. The other years are off by 1, 19 and 10 Silbergroschen (1839, 1840, 1843). The rows were kept.
- Berlin-Potsdam general costs: the 1843 lines come to 100 Thaler more than the printed sum, so the 1843 tax row was left out. The 1839 tax row was left out because of an unclear note beside it. For 1842 the printed subtotal is 8,007 Thaler, but the lines and the summary give 7,325.
- Upper Silesian receipts, expenses, engine costs and special costs all add up. So do the Bonn-Cologne receipts.
- Upper Silesian fuel per Meile was worked out again from cost and Meilen. All match within 1 Pfennig, except the engine Ohlau in winter (22 Silbergroschen 11 Pfennig worked out, 22 Silbergroschen 6 Pfennig printed). The row says so.

## Left out

- Bonn-Cologne cost plan for a year: it is a forecast.
- Replacement costs of Berlin-Potsdam track and cars: the book calls them an estimate.
- Monthly receipts of the Upper Silesian line: no goods or passengers are given with them.
- Track upkeep of 1839: the page has a note about day labourers beside that year, so it does not compare with later years.

## Gaps

- No goods by kind were found on these pages. No site blocked the work.

## After the check
- 144 records kept, none removed. The game note no longer gives causes for the Berlin-Potsdam swings (they sit on a page no row cites). `tools/build.py` must not be rerun for this batch from the old data file.
