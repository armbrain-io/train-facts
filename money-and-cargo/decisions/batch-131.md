# Batch 131: the First World War, 1914 to 1918 (Norway, Canada, Britain, France, United States)

## Sources used
- Statistical yearbook of France, volume for 1916 to 1918 (archive.org scan of a 1968 reprint): printed pages 104* to 106*, prices 1914 to 1918 and their notes.
- Railway Statistics of the Dominion of Canada, year ended June 30, 1918 (publications.gc.ca): printed pages vi to xxxviii. The site first shows an "archived" notice with a "Continue to publication" button; the PDF pages were read after pressing it. A direct page link lands on that notice.
- Prices and Wages in the United Kingdom, 1914-1920, published 1921 (archive.org, University of Toronto scan): printed pages 63, 149, 163 to 167.
- Report of the Director General of Railroads, September 3, 1918 (archive.org, Smithsonian scan): printed pages 14, 15, 29, 30.
- Statistical yearbook of Norway 1919 (ssb.no): printed pages 72 to 75 (railways) and 124 to 125 (shop prices).

## Choices
- Split years carry the ending year: Norway 1917/18 is 1918. The row and summary show the split year.
- Norway prints a loss with a division-like sign (÷), which means minus. Those rows carry a minus. "_words" is set on the Norwegian accounts because of that sign and because earlier years are printed as 1914/15.
- Money is written as printed: "$ (as printed)" for Canada, "kr. (as printed)" and "øre (as printed)" for Norway, "cents (as printed)" for the United States.
- British war bonus rows are additions to pay, not full wages; each date is its own job name. "_words" is set on the dock and mine rows, whose shillings and pence stand in two columns.
- Dock and mine pay is in costs as an everyday price.
- Canadian receipts per passenger and per ton are used because the page prints a dollar sign. Receipts per mile are left out: that table prints no unit.
- Canadian pay by job (page xxxvi) prints only totals and head counts; averages would have to be computed, so it is not used.
- French prices for rail coal stop in 1913 in this table, and so do French railway results.

## Checks
- Canada: the commodity columns for 1915 and 1917 plus the undistributed tons add up to the printed totals. For 1918 the rows add to 500 tons more than the total; the miscellaneous row prints 3,952,872 and the summary table 3,952,372. That row is not used.
- Canada: fuel per ton was checked against total cost and tons. Average revenue per ton for 1918 is 1.789 on page xxiii and looks like 1.780 on page xix; 1.789 agrees with revenue divided by tons and is used.
- Canada 1917 bituminous coal reads 21,782,444 here, and the column adds up with it. Row SHIP-051-004 has 21,782,484 from the 1918 yearbook. The yearbook page was reopened and does print 21,782,484 (it also prints coke as 1,641,448 where the report has 1,641,488, so both add up). Both figures are kept in SHIP-051-004.
- Canada taxes: page xxxviii prints $4,011,088.38, the income account on page xvi $4,711,262.84. Both are in the summary.
- Norway: income and expenses of all 18 state lines and 11 private lines add up to the printed totals, and income minus expenses equals the printed result on every line.

## Skipped
- dspace.gipe.ac.in (Indian railway reports 1916-17 to 1918-19): bot-block page in the page fetcher. Not opened in the browser.
- archive.org Japan Year Book 1919-1920: the pages say "Digitized by Google / Original from University of Wisconsin". Two pages were seen, nothing was taken.
- ausstats.abs.gov.au (Australian yearbooks): the site is closed until 4 January 2027 by its own notice.
- digi.bib.uni-mannheim.de (German yearbooks 1919 and 1921): the browser timed out twice. The page fetcher reads them, but its answers are not used for figures.
- paperspast and other natlib.govt.nz hosts, istmat.org, trenidicarta.it, dam-api.bfs.admin.ch: not opened, following earlier batches.

## Gaps
- Nothing on Russia, Austria-Hungary, Italy, India, Japan or Germany could be added here.

## After the check
- 94 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
