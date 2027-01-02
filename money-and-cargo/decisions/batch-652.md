# Batch 652 decisions: Siam, 1905 to about 1914

39 records: 2 State railway results (1908-1909 and 1912/13), 6 railway building costs, 29 everyday prices and licence fees. This is below the 70 asked for: reading stopped at the budget, and no fare, freight rate, cargo tonnage or railway pay was found.

- Sources, both on archive.org: "Bangkok and Siam, directory" (bangkoksiamdirec00unse, Allen County Public Library) and "Siam: a handbook" (siamahandbookpr00grahgoog, New York Public Library copy, marked not in copyright). The item records show no licence limit for the directory and no HathiTrust mark was seen on the pages read.
- The title pages were not found in one try each. The years 1914 and 1913 are from the archive.org records. The directory's finance chapter calls 2456 (1913-14) the current year.
- Money: ticals, "Tcs.", satangs, "stangs", "stgs" and salung are kept as printed on each line. Undated prices have no year.
- Carriage hire and licences are dated 1905, the year the Act came into force. The directory only summarises the Act.
- The 1908-1909 railway figure is "net proceeds", so it is a net result, not revenue.
- Only the actual 2454 (1911-12) column of the building table is used. The 2455 and 2456 columns are budgets.
- Sums checked: 2,422,379 on 62,254,261 is 3.89 per cent, as printed. Railway lengths 823 + 256 + 20 + 19 + 33 + 34 make the printed 1,185 km. The building table prints no total.
- Mismatch: the south-western line's total divided by 151.5 km gives about 53,570 Tcs. a km, but 53,747 is printed. Both are kept.
- The build tool does not know the words tical and salung as money. They were added for this run only, from a small script outside the repo; the shared tool is unchanged.
- Left out: boat licences, foreign parcel post and steamer fares (out of scope), money order commissions, and State revenue for 1892 to 1912, which is not railway money.

Skipped sources:
- "Siam: Nature and Industry" (1930): Wellcome Collection marks it in copyright.
- Far Eastern markets for railway materials (1919): a word search found no page on Siam.
- Guide to Bangkok (1927): its railway fares are already in batch 060; the other fares found by word search are mostly steamer fares.
- Die Landwirtschaft in Siam (1908): word searches for the tical found nothing; pages not opened.
- No openly licensed scan of the Statistical Year Book of the Kingdom of Siam turned up in the searches made.

Gaps: 1893 to 1904, everything after 1914, and all fares, freight rates, cargo and railway pay.

## After the check
- 35 records kept, 4 removed (carriage licence fees, out of scope). Title pages were found: directory 1914, handbook second edition 1913. The directory's 1914 title page prints "[All Rights Reserved.]", the publisher's own old imprint, long out of copyright, so its rows are kept. `tools/build.py` must not be rerun for this batch from the old data file.
