# Batch 028 - France, 1870-1913

- Sources, all read from page images on archive.org: Annuaire statistique de la France 1878 (figures for 1875) and 1911 (yearly figures back to 1841, prices for 1910, pay since 1806), and Transports et tarifs, 1898 and 1908 editions.
- Money: French francs and centimes. Nothing was converted. Decimal commas and "0 fr. 55" or "0 36" are written as decimal points (0.55, 0.36); dots between thousands are written as commas. Quotes keep the printed form.
- 1875 company rows cover only each company's old network (ancien réseau). The new network is printed separately and was not used.
- Receipts are after passenger tax. The 1896 table prints no net figure, so it is left empty. The 1906 net is as printed; notes under the table explain small adjustments, so it can differ slightly from receipts less expenses.
- "Slow goods" is petite vitesse. Freight tonnes in the yearly rows leave out vehicles, horses and cattle.
- General tariff rates come from the figures printed on a chart. The 400 km figures and the 6th series at 800 km agree with the rate per kilometre printed along each line. The pages read do not list which goods belong to which series, so the series is given and no goods are named. The chart prints "francs" only; "tonne" comes from the heading of that chapter section.
- Fares and tariff rates that the 1908 book describes as in force have no year (FARE-028-001 to 003 and 007 to 013, RATE-028-009 to 015). The source does not date them; 1908 is only the year on its title page.
- Distances are in kilometres. The build script labels every distance "miles", so the unit was set to "kilometers" in the facts file after the build. Rebuilding would undo this.
- Pay rows are for Paris trades and coal miners, not railway staff. They now stand in the costs file as everyday prices (COST-028-007 to 016).
- The row lines in the pay table are slightly out of step with the years. Only years that line up clearly were used.

## Total checks
- 1875: receipts add up to the printed 634,873,002, and receipts less expenses equal net for all six companies.
- 1906 by network: total receipts, expenses and net add up. Passenger receipts add to 540.8 against 539.8 printed, slow goods to 885.1 against 884 printed.
- Tonnage by cargo: 1885 and 1910 add up to the printed totals. 1896 (104.0 million) and 1906 (144.6 million) match the totals printed in the book.
- For the yearly rows used, receipts less expenses equal net.

## Sources that disagree
- All lines, 1875: receipts 848,133,625 francs in the 1878 yearbook, 863,311 thousand in the 1911 one. Neither is used as a row.
- Average passenger receipt per kilometre, 1906: 3.65 centimes in the book, 3.60 in the 1911 yearbook. Not used as a row.
- Cargo tonnages for 1896 and 1906 differ by 1 thousand tonnes in places through rounding.

## Gaps
- No pay by railway job, no fares between named towns, no rates for named goods or routes, no rails, ties, water, tolls or insurance costs, nothing after 1910 and no seasonal figures.
- Company annual reports, Baedeker guides, Office du travail surveys and gallica.bnf.fr were not opened. No site blocked the work.

## Independent check
- Every cited page was reopened. All amounts, years and route lengths match the scans. The two 1906 total mismatches are in the source as printed. Changes are in batch-028-check.csv.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
- A second check is described in batch-329.md.
