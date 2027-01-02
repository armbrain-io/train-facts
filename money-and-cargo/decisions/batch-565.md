# Batch 565: early railways on the Continent, about 1840-1844

Source: one book only, the 1844 handbook of the Prussian railways (archive.org item bub_gb_StFRAAAAcAAJ). Its metadata file, opened through a fetch on January 1, 2027 (Central Time), gives the Public Domain Mark and names the Bavarian State Library, scanned by Google. Batches 030 and 452 used other chapters of it. New here: Magdeburg-Leipzig, Upper Silesian, Breslau-Freiburg, Bonn-Cologne, and the joint Rhenish-Belgian tariff.

## Choices

- All money is Prussian: 1 Thaler is 30 Silbergroschen and 1 Silbergroschen is 12 Pfennig (the printed sums work out this way). Amounts are as printed. Halves and quarters are written as decimals.
- The fare and freight tables carry no date, so their year is empty. Accounts, yearly costs and monthly goods are dated by the book.
- The quote check is off for rows where the page prints a fraction or puts Thaler, Silbergroschen and Pfennig in separate columns.
- Trips between Cologne or Aachen and Belgian towns are listed under Germany; the railway name says they are joint with the Belgian railways.
- Magdeburg-Leipzig 1842 is also in batch 164 from another book (531,585 Thaler, 544,621 passengers). This book prints 523,724 Thaler and 544,782 passengers; both stay. It also prints 531,585 Thaler, as the sum of the monthly receipts before money paid back for cartage.
- The book's contents page calls the Breslau-Oppeln line "Oberschlesische Zweigbahn"; that name is kept.

## Totals

- Magdeburg-Leipzig receipts add up for 1841 and 1842. For 1843 the lines come to 20 Pfennig less than the printed total.
- Running costs on the last cost page add up for 1841, 1842 and 1843.
- Upkeep of engines and cars, 1842: the lines add up to about 40,532 Thaler, but the subtotal is printed 132,634. The subtotal was not used.
- Monthly goods add up to the printed totals for 1841, 1842 and 1843. Monthly passengers were added up for 1843 and match.

## Left out

- Smudged or doubtful fractions: Halle to Berlin third class, Magdeburg to Halle ordinary freight, Cologne to Ostend class II, Aachen to Mechelen and Ghent, and light carriages from Magdeburg to Leipzig.
- The horse tariff: its columns 1, 2 and 3 are not explained on the page.
- A price of 11 Silbergroschen per Scheffel on printed page 451: the sentence does not make clear whether it means coal or home-made coke.
- Pay: the pages read give only yearly totals for whole groups of staff, so there are no pay rows.

## Gaps

- Nothing was added for Austria or France, and Belgium appears only in trips to and from Cologne and Aachen. See leads-565.csv.
- No site blocked the work.

## After the check
- 148 records kept, 2 removed (repeats of batch 164 fares). The scan has no printed title page; the 1844 date comes from the archive.org listing. `tools/build.py` must not be rerun for this batch from the old data file.
