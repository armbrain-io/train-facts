# Batch 530 decisions: Italy, 1881 to 1897

134 records: 69 accounts, 43 shipments, 15 costs, 5 average fare income rows and 2 average freight income rows. All numbers were read on page images on January 1, 2027.

## Source

- Archiv für Eisenbahnwesen, the journal of the Prussian Ministry of Public Works, as open Google scans on archive.org: 1885 (bub_gb_drYpAAAAYAAJ), 1887 (bub_gb_78fNAAAAMAAJ), 1889 (bub_gb_actAAAAAYAAJ), 1890 (bub_gb_8GIwAAAAYAAJ), 1892 (bub_gb_ycnNAAAAMAAJ) and 1898 (bub_gb_Ns7NAAAAMAAJ). The pages used say only "Digitized by Google", with no "Original from" line. Archive.org's record gives the Public Domain Mark for all of them (1892 checked in batch 491).
- Articles were found in the journal's own index for 1878 to 1898 (bub_gb_KU8wAAAAYAAJ, images n30 and n31).
- Printed pages used: 1885: 201 to 204. 1887: 852, 853. 1889: 433, 434, 436, 437, 438, 441. 1890: 825, 826, 830, 831. 1892: 98, 102, 103. 1898: 553 to 557, 812, 813.
- Title pages were not opened. Volume years come from archive.org's records and the index; "Archiv für Eisenbahnwesen. 1898." is printed at the foot of page 813.

## Choices

- Railway names are the printed German names with an English translation. Each company's main network, second network and total are separate rows, so they must not be added together.
- Money is lire as printed. Split years are written as the page prints them (1886/87 or 1886/1887).
- Freight income and tonnes are ordinary goods (Frachtgut) only; express goods are in the summaries.
- Average income per passenger-kilometer and tonne-kilometer is not a ticket price or tariff.
- Total staff pay for 1882 and 1883 is in the account summaries, not in wages, because the journal gives no pay by job.
- Extra facts (fields such as "staff pay in the year" or "revenue_conflicting") cite the page behind each side remark in a summary.

## Left out because the print is doubtful

- 1885 volume, page 203: the second column is headed 1884, but the same table on page 202 is headed 1882, and the article is about 1883. Only the 1883 column was used from that page.
- 1889 volume, page 433: baggage income of 1886/87 (788,106 and 897,318 lire) does not fit its own printed 9 percent. Not used.
- 1892 volume, page 98: the last column (both Mediterranean networks, 1889/90) is cut off on the scan.
- 1897 volume, page 1002: half-year receipts only. Not used.

## Sums checked

- Income parts, costs by service, passengers by class, mail items and networks add up to the printed totals, with the exceptions below.
- Sicily main network 1886/87: the parts add to 7,694,831; 7,694,834 is printed and kept.
- Adriatic 1887: the parts exceed the total by the income from "other sources", which a footnote says is not in the totals. In 1886 the parts add up with that income counted in.
- Payments for running costs of the three second networks in 1890 add to 13,566,613; 13,566,612 is printed. Neither total is recorded.
- Mediterranean 1888/89: the 1890 and 1892 volumes print different costs for management and for line upkeep, with the same total. The 1892 figure is used and the other is kept as a conflicting fact.
- Average income per passenger-kilometer in 1883 works out at about 0.048 lire (0.049 printed) and per tonne-kilometer about 0.069 (0.067 printed). Kept as printed, with a note.

## Gaps

- No coal price, no fuel cost and no pay by job were found on the pages read.
- Nothing for 1878 to 1880, 1892 to 1894 or after June 1897. Batches 033, 034, 135, 201, 220 and 284 already hold 1895 and 1901 to 1910.
- Adriatic 1888 has no goods income or costs, and 1889 has only passengers and length: the pages that follow were not opened (see leads-530.csv).

## Skipped

- No site refused access in the browser. The archive.org word search inside the index volume returned an error, and one long archive.org query was refused for its length.
- After rebuilding with `tools/build.py`, the extra facts must be added again.
- Two print mismatches the checker noted: ACCT-530-046 is off by 1 lira, and RATE-530-001 prints 0.022 but works out at about 0.027. Both are kept as printed.

## After the check
- 134 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
