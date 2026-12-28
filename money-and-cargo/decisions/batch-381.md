# Batch 381 - Indonesia (Dutch East Indies), 1881 to 1963

## Sources used
- Dutch government colonial reports (Koloniaal Verslag) of 1887, 1888, 1890 and 1922, Leiden University scans on archive.org, marked public domain.
- Dutch East Indies government statistical pocket book for 1934, scan on seadelt.net. No Google mark on the pages opened (PDF pages 1, 60, 83 and 85). The site prints no ban on copying.
- All numbers were read on the page pictures.

## Choices
- The page prints f for guilders and cent or cts. for cents. Small raised figures are half cents or meters and are written as ordinary decimals (3 495 315,54⁵ is 3495315.545; 480⁷³⁰ K.M. is 480.730 km).
- Tables for 1885 to 1889 come from the 1890 report. The 1888 figures marked as corrected there are used.
- Losses printed without a minus sign are entered as negative numbers and the summary says so.
- Deli Railway: the eight-month period May to December 1888 is left out, because it would share the year 1888 with the company year ended 30 April 1888.
- Two average coal prices cover several years, so their year is empty.
- The timber and sleeper rates have no rate kind, because the page only says they were allowed by contract.
- 1921: row names are on the left-hand page (n550) and some figures on the right-hand page (n551) of the same table. Quotes join the row name and the figure with "...".
- Years already held for the Bekassi and Tegal lines (batch 215: 1887, 1889) were not repeated.
- 1934 passengers: the book gives only a total with city tramways, so the field is empty and the summary gives it.

## Totals checked
- Receipts less costs give the printed net figure in every accounts row with money.
- 1921: the classes of income add up to the printed total for all rows used.
- The five steam coal lots of 1887 multiply out to f 250 516, the same total the 1890 report prints for 1887.
- Goendih-Soerabaja line, 1921: gross receipts are 6 473 076,65⁵ in one part of the table and 6 782 551,38 in another. The row was left out.
- 1931, 1932 and 1933 passenger income by class does not add up to the total; the book warns that class figures are not always complete. 1933 goods income adds up to 36 295, not 36 469; the book marks that year incomplete.

## Skipped
- kitlv-docs.library.leiden.edu (Indisch Verslag 1939): client error in the page fetcher. Not tried any other way.
- worldbank.org, HathiTrust, Delpher copies: not opened.
- Dutch parliament paper of 1896-97 (repository.overheid.nl): no railway traffic or rates in it.

## Gaps
- No railway pay found. Nothing for 1890 to 1920, for 1922 to 1929 or after 1934 in this batch; the pocket books of the 1950s were located but not read, because the reading budget ran out.
- The reports were read only on the pages cited, not whole.

## Build
- Run through a small wrapper outside the repo that adds f, cent and gld. as money marks and checks every number. Do not rebuild after the check.

## After the check
- 97 records kept, none removed; the year was emptied on two contract rates. seadelt.net shows only a copyright footer and no ban on reuse, so its rows were kept. `tools/build.py` must not be rerun for this batch from the old data file.
