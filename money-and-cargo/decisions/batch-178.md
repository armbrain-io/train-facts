# Batch 178 - Canada, Rail in Canada 1990

Read on December 25, 2026. One source used: Statistics Canada, Rail in Canada 1990 (publications.gc.ca), printed pages 65, 66, 110, 122 to 133 and 135 to 143, all read as page images in the browser. PDF page = printed page + 2.

## Choices
- Money is "$ (as printed)", as in batches 154 and 163. The revenue column is headed "$'000", so revenue is written as "610,970 thousand".
- Page 110 says the cargo chapter covers Canadian National and Canadian Pacific only, so the railroad field names those two and not "all railways".
- The route figures (Figure 6.6) are headed "Estimated tonnes"; each summary says so. Only five "selected commodities" are printed for each pair of regions. They are the book's estimates of past traffic, not forecasts.
- The cars column of Figure 6.8 is headed '000,000, which cannot fit the numbers. It stays in the row quotes but is not a field.
- A double dash in the tonnes column is left as an empty quantity (swine, Christmas trees, silk and wool). The symbol list on PDF page 4 explains the mark: "amount too small to be expressed".
- Printed pages 142 and 143 carry the year 1989 in the heading of Figure 6.8, corrected to 1990 by hand on the scan. No revenue rows were taken from those two pages.
- Pay is "compensation" as the book calls it. Class II and III pay rows use the two job groups named in the text on printed page 65. Printed page 63 has a fuller split (four groups, by year and by hour, also for Canadian National, Canadian Pacific and VIA Rail); it is in the leads file.
- Hourly pay by job is entered; yearly pay by job is in the summary. The 1989 figures come from the text of the 1990 book.
- Revenue divided by tonnes was not entered: it would be our own average.

## Sums checked
- The ten leading cargoes add up to 100,361 (1990) and 95,373 (1989), as printed.
- Pay per hour and per year was recomputed from total pay, hours and staff for all eight job groups and agrees within rounding.
- In the Figure 6.6 blocks that were added up, the five cargoes come to between 0 and 4 thousand tonnes less than the printed total, as if fractions were dropped.
- The French text on printed page 65 gives 12,133 craftsmen; the English text and the table give 21,133, and the table adds up with 21,133.
- 1990 tonnes in Figure 6.9 agree with Figure 6.8 for the ten leading cargoes.

## Not reached
- Reading stopped at the target number of records. Express Statistics 1919, 1920 and 1949, the 1980 cargo volume and the other Rail in Canada books (1987 to 1989, 1991 to 1994) were not opened. They are in the leads file.
- No site refused us in this batch.

## Page links
- publications.gc.ca puts an "archived" notice in front of every link. "Continue to publication" opens the PDF at page 1 and drops the page number, so the reader must go to the page number in the link by hand. The number after #page= is the PDF page, which is the printed page plus 2: pay is on 67 and 68, the note on Canadian National and Canadian Pacific on 112, routes on 124 to 135, cargo revenue on 137 to 143, and the 1989 weights on 145.

## Gaps
- Two years only (1989 and 1990). No fares, fuel, tie or company accounts rows.

## After the check
- 80 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
