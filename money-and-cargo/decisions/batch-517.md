# Batch 517 decisions: Ireland, 1860s (Dublin and Drogheda Railway)

132 records: 102 rates and 30 fares, all for one Irish company. No accounts, pay or cost rows. All numbers were read on page images on January 1, 2027.

## Source

- Royal Commission on Railways, Appendices to Evidence, Vol. II, Returns from Railway Companies, printed 1867 (archive.org item B-001-002-977). The pages read say only "Digitized by Google", with no "Original from" line.
- Pages used: title page (n5), index (n7, which lists the company under Ireland) and printed pages 330 to 332 (n346 to n348).

## Choices

- Only the Inquiry 9 table prints a year, so only its 1865 column is dated (23 rows). The other 109 rows come from undated tables in a book printed in 1867; their year is empty and each summary says so.
- In the 1865 column most goods say "As in 1850", so the 1850 figure was taken, following each "Do.". The 1844 and 1850 columns were not entered, being outside the brief.
- rate_kind is "average" for Inquiry 9, whose heading asks for average rates. It is empty elsewhere, because the tables do not say published, paid or average.
- Station distances in the horse table with fractions too small to read safely were left out.

## Left out or in conflict

- The horse table prints two columns headed "2". The second may be meant for 3 horses, but the page does not say so, so that column was left out.
- Malahide is 6 miles from Dublin in the horse table and 9 miles in the fares table. The horse rows leave the distance empty; the fare row keeps the printed 9.
- Average single fares differ inside the same return: 1.565, 1.168 and .753 pence a mile on page 330, against 2, 1.5 and .938 in the 1865 column on page 332. Both are kept.
- Parcels (.2) and mangold wurzel (2) in Inquiry 9 have no printed weight unit and were left out. Dog rates were taken for 6 of the 20 stations.
- The mineral charges on page 329 (n345) are printed sideways in small type and were not used.

## Gaps

- Britain in the 1860s and Ireland in the 1880s and 1890s are not covered by this batch. Research stopped at the reading limit.
- The Bradshaw's Railway Manual scan found (bradshawsrailwa00unkngoog) is the 1905 issue, and the Railway Returns scan (railwayreturnsr00tradgoog) covers 1873, so neither fits these decades.

## After the check
- 132 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
