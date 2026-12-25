# Batch 207: Poland and Hungary, 1920s to 1940s

- Money: Polish groszy in the 1924 goods tariff, Polish złoty in the 1946-1947 shop prices, Hungarian korona in the 1925 pay table (the page prints only "korona").
- 1924 goods tariff: the order sets a tariff class for each cargo (gazette pages 764 and 765), and the price is read from the class column of the distance table (pages 770 to 772). In force from 1 July 1924. Later changes in 1924 were not looked for. Class G has two columns, for a 10,000 kg and a 15,000 kg minimum load; the 15,000 kg column is used. The table prices include a station charge of 15 groszy per 100 kg, or 10 groszy in class G (footnote on page 770). Classes A to F are charged for at least the load the wagon can carry, with a softer rule for timber and coke (second footnote on page 770).
- 1948 yearbook: 1937 figures are for Poland within its prewar borders (general notes, PDF page 5). The same notes say some figures in the book are provisional. The monthly table counts ordinary and fast goods, the cargo table only ordinary goods, so their totals differ slightly. The accounts rows also count railway-service and military loads, so they are larger. The 1945 column covers only October to December and was not used.
- Checks: the twelve months of 1947 add up to the printed 73,379 thousand tons; the parts of each month were added and agree within 2; the ticket types add up to the printed 331,331.2 thousand passengers.
- Shop prices are free-market averages. Bread in 1946 was made from flour of varying grades (footnote a). Prices marked b (another flour grade) were not used.
- Hungarian pay is filed under costs as an everyday price because these are not railway jobs. It is the average of the lowest and highest offers to men at provincial public job offices. These are ordinary job offers, not offers in a pay dispute, and not proof of pay received, so they are kept and labelled as offers.
- One row (salt) uses the "_words" switch because the Polish word has only three letters and the script cannot match it.
- The build script does not know "groszy" as a money word. The files were built by a small wrapper that adds that one word while running; tools/build.py itself was not changed. A rebuild with the plain script would stop on the 21 rate rows until "groszy" is added to its money words.
- Page links: PDF pages 5, 140 and 165 of the yearbook, 2, 3, 9 and 10 of the tariff and 6 and 30 of the review were loaded by their page address (some with an added ?n= to force a reload or a zoom). The checker loaded the exact links for yearbook pages 139 and 141 and tariff page 8, and all three open on the right page.

Skipped
- Small Statistical Yearbook 1939 (delibra.bg.polsl.pl): not retried, to save budget.
- Czech parliament print 5329, part 11: seen only through a page summary, not used.

Gaps: no Czechoslovak rows, no Hungarian railway rows, no fares, no railway pay, no railway money accounts, nothing after 1947.

## After the check
- 84 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
