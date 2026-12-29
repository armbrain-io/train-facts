# Batch 003: United States outside Texas, 1850 to 1860

## Choices
- Sources: Michigan Central reports for the years to May 1856 and May 1859, the Pennsylvania Railroad report for 1852, an 1895 Tennessee compilation that reprints 1859 railroad reports, the 1898 USDA rate bulletin, and Bureau of Labor Statistics bulletin 604.
- Michigan Central's station tariff has no date. It is printed in the report for the year to May 31, 1856, so the year is left empty on those rates and fares. Its fare columns print no currency sign; other columns of the same table say Dollars or Cents.
- Average ton-mile rates keep the railroad names the 1898 bulletin uses, even where the company had another name in the 1850s.
- Bulletin 604 gives day rates by state and names no employer, so the railroad is empty. Its engineer, fireman and conductor rows for the 1850s are all Massachusetts. The bulletin says it does not know what work its general laborers did.
- Farm day pay is recorded under costs as an everyday price.
- Pennsylvania Railroad: the General Statement and the wood page print no year. The account year comes from page 43, which prints the same receipts for the year ending December 31, 1852. The wood year comes from page 47, the start of the same division report. The 70 cent coal figure is what the engineer said coal could be delivered for, not a price paid, and has no year.
- Tennessee roads: the introduction dates all the reports to the year ending June 30, 1859. Rates printed with no unit (Nashville & Chattanooga through freight "1.7", Memphis & Charleston "8.84", "4 cents" and "3.8") were left out.
- November 1855 and February 1856 freight money rows have no quantity because the page prints none.

## Total check
- Michigan Central 1856: monthly earnings, wheat and flour money, other freight money, state taxes and the yearly spending line all add to the printed totals. The monthly fuel column adds up if February is read as 58,252.29; that digit is faint on the scan. Only the printed fuel total is used.
- Michigan Central 1859: passenger, freight and other earnings add to the printed total, and match the local and through figures.
- Pennsylvania Railroad 1852: receipts add up. The spending lines as read add to 1,326,801.84, ten cents less than receipts minus net. The spending total is not printed on that page, so operating cost is empty.
- Memphis & Charleston and Nashville & Chattanooga 1859: receipts, spending and net agree.
- The freight-by-commodity tables mix barrels, bushels, feet and head, so their tons totals could not be checked. Some 1856 quantities differ between the 1856 and 1859 reports; no 1856 quantities are used.
- Nashville & Chattanooga prints its length as both 159 and 149.75 miles, so length is empty.
- The page reader reported a second, higher 1856 operating total in the Michigan Central superintendent's text. That page was not opened and the figure is not used.

## Gaps
- No cotton shipments, no Southern wages and no pay for hired enslaved workers.
- No rails, ties, water, tolls or insurance prices; no bread, flour or lodging prices.
- No wages from a railroad's own payroll; none for brakemen, station staff or track workers.
- Shipments come from one railroad, Michigan Central.

## Not reached
- The 1860 census wage tables: the volume's file list names no wages section, and it was not opened.
- New York state railroad reports, Massachusetts returns, and Erie, Illinois Central and New York Central reports of the 1850s: no usable scan turned up in the searches made. Appleton's and Dinsmore's guides were not opened.
- The South Western Railroad of Georgia volume (see leads-003.csv).

`tools/build.py` must not be rerun for this batch from the old data file once the checker has made fixes.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Recheck under the tightened quote rules
- Every cited page was opened again. No printed amount, year or quantity had to change.
- Fares on the Michigan Central table: currency and per_unit are now empty, because the fare columns print neither.
- Michigan Central table rates: rate_kind is now empty, because the page does not say published, paid or average.
- Pennsylvania Railroad wood: kind is now empty, because the page does not say the wood was fuel.
- Animals are counted as "other: number", because the page prints "No."
- The Michigan Central and Tennessee pages never print the country in the pages read, so those country quotes name an American state.

## Moved to batch 401 (28 December 2026)
- 4 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
