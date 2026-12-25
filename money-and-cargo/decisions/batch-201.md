# Batch 201: Italy, 1900 to 1905

Read on December 25, 2026. Every cited page was opened in the browser as a page image on archive.org.

## Sources used
- Government railway report for 1905 (item 1905_Relazione_sull_esercizio_delle_strade_ferrate.pdf). It covers private lines only: the Mediterranean, Adriatic and Sicilian networks are left out (title page).
- Government railway statistics for 1902 (item 1902_Relazione_sull_esercizio_delle_strade_ferrate.pdf). It covers every Italian railway, with 1901 beside 1902.
- Both are Google scans held openly on archive.org, with no "Original from" library line. The 1905 title page has a small ownership stamp (crown and monogram, no readable name).

## Choices
- Years are calendar years. No fiscal year end is given.
- The 1905 report never says "Italy" on the pages read, so the country quote is the name "Società Italiana per le Strade Ferrate Secondarie della Sardegna" on p. 373.
- Tables spread over two facing pages: the names and years are quoted from the left page, the money from the right page, matched by row number or row order.
- Wages are averages printed by the tables. For 1900-1905 private lines the figure includes allowances and contributions. In the rows by branch the amount is salary only and the allowances stand in extras.
- "Servizi diversi" (sundry services) pay was left out: in 1905 the split between salaries and allowances jumps in a way the page does not explain.
- Average receipts per passenger, tonne-kilometre and animal are worked out by the tables. rate_kind is empty because the page does not call them averages; the summaries say so.
- Fuel and water in table 23 are year totals. The year quote comes from the half-title of table 25, which says that its 1902 costs are those of table 23. Other batches should not add these fuel totals to table 28: the two tables count fuel differently.
- _words is used only on rows whose loss is printed in the minus column without a sign.
- Ferrovie Nord Milano and Sondrio-Tirano accounts for 1905 are in batch 033; only 1902 is added here.

## Checks
- Receipts less costs were worked out for all rows. Two do not match the page: the Mediterranean network by 50 centesimi, and Monteponi-Porto Vesme by 1,000 lire (printed loss 111,043.46, sum 110,043.46). Both are kept as printed.
- Fuel and water for the three networks add up to the printed totals (32,361,655.05 and 850,192.92).
- Livestock receipts for 1902 are printed as 5,520,975.12 and 5,520,075.12. The second fits the average and the change from 1901, so it is used.
- Printed averages were divided out again and agree.

## Skipped
- The archive.org text search was refused by the page fetcher ("url exceeds the maximum fetchable length"), so pages were found by turning images.
- trenidicarta.it, the 1880 volume and HathiTrust were not opened.

## Gaps
- Nothing for 1906 to 1914, no published fares or tariffs, no goods by kind, no everyday prices, no pay by single job. The 1905 tariff chapter (p. 373) lists changes without prices.

## Independent check (December 25, 2026)
- All 97 records were compared with the page images; none removed. Changes are in batch-201-check.csv.
- The year 1902 for the fuel and water rows stands: the half-title of table 25 (p. 417) is dated 1902 and says its costs are those of table 23.
- Fuel and water in table 23 are now named by their column group (rolling stock and traction), since the heading does not say locomotives only.
- The Sondrio-Tirano summary wrongly carried the note for the three big networks; corrected.
- One more small mismatch: the 1902 allowance average for all staff is printed as 297.18, while total divided by staff gives 297.17. Kept as printed and noted.
- No overlap with other Italy batches (033 has three railways for 1905 accounts only).

## After the check
- 97 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
