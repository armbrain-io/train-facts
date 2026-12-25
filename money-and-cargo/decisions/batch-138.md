# Batch 138 - railroad money in panics and depressions, 1873 to 1933

## Sources
- Baltimore and Ohio Railroad annual report for the year ended September 30, 1877 (archive.org item annualreportofpr1878balt).
- Massachusetts Board of Railroad Commissioners report dated January 1878 (archive.org item annualreportofbo1877mass). The scan has no title page in the images opened; the date comes from the printed page heads, "[Jan. 1878.]", and the contents page was read.
- Interstate Commerce Commission, fourteenth statistics of railways, year ending June 30, 1901 (archive.org item fourteenthannua00commgoog, a Google scan with no "Original from" mark on the pages seen). The title page was not found: images n6 and n8 are blank. The date comes from the table headings.
- Dominion Bureau of Statistics, Statistics of Steam Railways of Canada, 1933 (publications.gc.ca).
- The page fetcher opened the archive.org records. For publications.gc.ca it only saw the site's "archived information" notice. All numbers were read on the scans in the browser.

## Choices
- Money: US cents and dollars as printed. The sources do not say paper or gold.
- Massachusetts years are printed as 1872-3 and kept that way.
- The first Massachusetts table (page 10) does not say "per ton" beside its freight columns, so freight rates were taken from page 11, where it does. Fares come from page 10.
- The page 11 table for goods passed between railroads prints no money unit, so its currency reads "US cents (not named on the table)". The cents quote is from the rate table under it.
- Baltimore and Ohio "Main Stem" rows are named for the company; the summary says Main Stem. Its divisions are separate rows.
- Workers' train fares: the page prints no year, so year is empty.
- Canada: net result for 1933 is net operating revenue. The final loss is in the summary. The 1932 freight average was already in batch 051. French row names on the facing page are translated; row numbers match the English page.
- Pullman shop pay was read but left out: no page opened names the country or shows the title page. It is in the leads.

## Checks
- All nine Baltimore and Ohio divisions add up to the printed 1877 totals, and earnings less expenses matches net for each.
- Massachusetts yearly earnings match the printed yearly decreases.
- Canadian freight and passenger lines add up to their totals, and freight receipts divided by ton-miles give the printed averages.
- The Baltimore and Ohio report prints Trans-Ohio coal as 293,403 tons; the coal total agrees.

## Skipped
- fraser.stlouisfed.org: the page fetcher returned a client error for the Chronicle files of April 27, 1878, January 19, 1895 and the 1880 Financial Review, and for the 1934 Statistical Abstract. The 1880 Financial Review was opened once in the browser before that answer came back and showed only a loading screen. Nothing from these files was used. Typed text of one 1895 issue was looked at to find pages; nothing was taken from it.
- natlib.govt.nz: earlier batches avoid it. One side address (dynamic-rsnz) was fetched once by mistake to see what it held. Nothing was used, and it is not in the leads.
- victorianrailways.net: not opened. It does not say where its scans come from.
- Two Victorian parliament documents of 1932 were fetched and held only indexes.

## Problems and gaps
- publications.gc.ca shows a notice page before each PDF. After "Continue to publication" the file opens at page 1, so the page number in the link must be used by hand.
- Nothing for 1907, and nothing new for Britain, Germany, Argentina or Australia. No crop or coal prices and no receivership accounts.

## After the check
- 101 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
