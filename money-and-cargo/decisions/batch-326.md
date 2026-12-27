# Batch 326 - United States railroad pay and bills from state returns, 1861 to 1866

## Sources used

- Returns of the railroad corporations in Massachusetts for 1862 (printed 1863), page scans on archive.org: pay lines the earlier batch 304 left unread on five railroads, plus bills and accounts for eleven railroads. All records are for 1862.

## Choices

- Pay is each company's own average per month. No average was worked out here. Lines left blank or marked None have no row.
- The year 1862 comes from the title page. `fiscal_year_end` is empty: the Connecticut River return prints "Year ending November 29, 1862" (scan n63), but only over its accident list.
- Hampshire and Hampden covers seven months and New Haven and Northampton five. Scan n100 says the first company merged into the second on July 1, 1862. Their bills use "other: seven months" and "other: five months".
- The unit "year" for bills other than fuel rests on the heading "Doings During the Year" on the pay page of the same return.
- Oil, cleaning waste, car repairs, station repairs, fences and salary totals were read but not recorded, to keep the batch near 80 rows. New Haven and Northampton bridges and New London Northern bridges were kept.
- Passenger and freight counts were left out of the accounts: those digits were not checked enlarged.
- Where a return splits passenger or freight income into two printed sums (Cheshire, Taunton Branch) the split fields are empty; no sum was made.
- The return's note "B. & W. R. R." is read as Boston and Worcester Railroad.

## Totals checked

Every bill used was added up with the other lines of its section, and the sections with the total. All agree except:

- New York and Boston, motive power: lines add to $2,028.77, printed $2,028.67.
- Connecticut River, motive power: lines add to $18,957.06, printed $18,957.14.
- Boston and Worcester, miscellaneous: lines add to $368,457.63, printed $368,477.63.
- Taunton Branch, net earnings: printed $22,376.45; income less expenses is $23,376.35. Dividend and surplus add to $23,376.45. The net field is empty.
- New London Northern: the total for motive power and cars is left blank. The line for gravel and other cars prints $15,635.09, which equals locomotives plus passenger cars ($7,439.93 + $8,195.16), so it looks like the section total printed one line too high. The company total agrees when it is read that way.
- Rockport: income less net earnings is $1,860.53, but the printed costs add to $2,605.00. The return does not explain it.
- Rockport: no total of expenses is printed. Its pay lines and road repairs add up to the printed $1,280.

## Skipped

- archives.lib.state.ma.us (Massachusetts returns for 1861, 1864 and 1865): the browser met a "Web Firewall 429" page on the first item. Not tried again and not reached another way.
- New York State Engineer's railroad reports: one web search found no usable archive.org item; reprint-shop copies were not opened.
- HathiTrust, core.ac.uk, fraser.stlouisfed.org, csa-railroads.com and the archive.org search address: not opened, as told.

## Gaps

- No pay for engine drivers, firemen or conductors. Nothing dated 1861 or 1863 to 1866.
- The returns do not say whether money was paper or gold.

## After the check
- 84 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
