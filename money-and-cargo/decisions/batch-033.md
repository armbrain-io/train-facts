# Batch 033 - Italy, 1839-1905

- 75 records: 12 rates, 17 fares, 5 wages, 5 costs, 13 accounts, 23 shipments. Three game-notes rows (1860s, 1890s, 1900s).
- Sources, all read from page images on archive.org: Strade Ferrate Meridionali reports to the meetings of 1866 (on 1865) and 1868 (on 1867); the Strade Ferrate Livornesi report on 1862-63; the Strade Ferrate Romane report on 1869; the government's Relazione statistica for 1895 and 1905; a travellers' guide to the Turin-Genoa line with the imprint 'Torino, 1853'.
- Money: everything is in lire. Where the source prints "it. L." or is a national statistic, the field says Italian lire; elsewhere it says lire. No Austrian lire, florins or Neapolitan ducats were found in the pages read. The Meridionali report (p. 34) puts the effect of forced paper money at 9 percent on average in 1867.
- Most amounts are printed with "L.", which the build script does not accept as a money word. Instead of changing the script, the currency field cites a page of the same book where the word "lire" is written out.
- Adriatic line 1867: the average-rate column says only "prezzo medio a chilometro" and names no weight. The unit is kept as printed; the size suggests lire per tonne per kilometre.
- Naples-Eboli-Castellammare fares: no unit is printed, so per_unit is empty. The cut "at the beginning of the current year" is not dated, so year is empty.
- Fares in the Livorno company's comparison table and in the Turin-Genoa guide carry no date, so year is empty.
- The Livorno page also has a table of slow goods prices by class (0.16 down to 0.07). It shows no money or unit, so it was not used.
- Tyrrhenian line tables have no year on them. The 1865 date comes from the report's text, whose operating cost (1,179,318.18) is the same as the table's total.
- In the Tyrrhenian goods table the dot is a thousands mark (0. 172 means 172): the same total appears as 366,053 quintals in the receipts table.
- 1895 wages are averages for each branch of service, salaries only. They are not pay by job. 1865 and 1895 costs are year totals, not unit prices.
- The three big networks carry a (*) in the 1895 table. Page 304 explains it: see the notice on p. 301, which is summarised in the rows.
- The 1905 half-title page says table 14, while the table itself and the book's contents page say table 23. Same title, so its year (1905) is used.

## Total checks
- Match: Adriatic goods 1867 (2,855,266 quintals), Tyrrhenian goods 1865 (366,053), Tyrrhenian passenger receipts and rolling stock costs, 1895 fuel cost of the three networks. Receipts less costs equal the printed result in every account that prints one.
- Romane 1869: the list of main traffics adds up to 536,728 tonnes against 587,697 tonnes of slow goods. The report calls it the largest traffics only.
- Meridionali 1867: the receipts by service on p. 25, as read, add up to 8,701,541.44, 500 lire more than the total. The passenger line's own difference points to 5,551,020.85 where the scan prints 5,551,520.85. The split is not used.
- Meridionali report: third class on the Naples line is 0,033 after the 1867 cut on p. 32, but 0,055 on p. 33. The p. 32 figure is used, both are in the facts file and the clash is in the row.
- Romane 1869: slow goods of 587,697 tonnes less 501,479 in 1868 is 86,218, but the page prints an increase of 84,118.
- 1895 central administration: 7,090,316.89 lire over 2,875.37 staff is about 2,465.88, but the table prints 2,465.71. The printed figure is kept.

## Gaps
- Nothing for 1839-1852, the 1870s or the 1880s, and no dated row before 1860. The Naples pages opened in an 1845 book on Italian railways held no usable money figures.
- No freight, passenger or wage detail for 1905; no pay by job; no unit price for coal, rails or ties; no water, tolls, taxes, insurance or everyday prices.
- No shipment with start and end stations or by season.
- Papal, Lombard-Venetian and Sicilian lines are thin.

## Sites
- ebiblio.istat.it (Annuario statistico italiano) refused the browser with a 403 error. It was left alone and no figure comes from it.
- The 1884 parliamentary inquiry, Baedeker and Treves guides were not searched for, to save budget.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
