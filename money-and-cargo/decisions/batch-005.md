# Batch 005 - United States, 1870-1879, outside Texas

- Paper or gold: none of the pages used says which money it means, and every money summary says so. Until 1879 paper dollars traded below gold, so treat 1870-1878 amounts as unproven either way.
- Fares come from page 301 of Crofutt's New Overland Tourist. The preface is dated April, 1878, but the table is undated, so the year is empty. "One ticket" is recorded as per trip. Many place names there are ditto marks; the row above supplies the name.
- Cheyenne fares, Wyoming pay and Cheyenne prices come from a handbook whose preface is dated July 20, 1877, but which does not date them, so the year is empty. Ranges are recorded at the low end and the summary gives the range. Bacon, coffee, sugar, tea and beans were left out because the page prints no cents sign or word beside them. The corn row relies on the dollar sign at the head of its column.
- The Philadelphia, Wilmington & Baltimore tariff took effect October 25, 1877; the copy was printed in 1880. The mileage table is printed. The book does not call the rates published, paid or average, so rate_kind is empty. The Baltimore to Philadelphia rates are handwritten in the printed form, and the handwriting is undated, so those two rows have no year.
- The Union Pacific rate table prints dollar signs ($2.45 per ton-mile) but the text of the same report gives the all-freight average as 2.17 cents. The numbers are kept, the money unit is empty, and each summary gives both printings.
- Wages come from the 1934 BLS bulletin 604. Averages are recorded; low and high are in the summaries. In year quotes the year heading is joined to the state's line, which can sit a few lines lower.
- Lehigh Valley 1876: page 13 (road receipts) is used, not page 5 (which adds investment interest). The 1873 row includes interest and coal-land income, so do not compare it directly with 1875 and 1876.
- Table quotes join a printed heading or row across columns; spacing dots are dropped.

## Totals checked

- Union Pacific 1873: monthly commercial and government ton-miles both add up. Freight earnings are $5,516,907.68 on page 4 and $5,516,907.58 on page 16; the page 16 rows add to .58. Page 4 is recorded. On page 19 the 1871 coal rows add to 178,817 and the printed total is 178,818 (not recorded).
- Lehigh Valley 1873 list of items charged to expenses adds up. 1875 and 1876 receipts less expenses add up.
- Pennsylvania and New York Canal and Railroad 1873: earnings add up, and both years of the freight table add up in tons and dollars.

## Not found or skipped

- HathiTrust and the Iowa publications site refused the browser. The University of Kansas page did not load. The Nevada copy of Crofutt's 1872 guide did not load in WebFetch.
- Not opened: Windom and Hepburn reports, Poor's Manual, Weeks' census report, and the Massachusetts, Illinois, Wisconsin and Minnesota commissioners' reports.
- Missing: Southern railroads' accounts and cotton, fuel and water costs, unit prices for rails and ties, grain rates to the seaboard, brakemen's pay, dated everyday prices, and shipments with start and end points.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 3 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
