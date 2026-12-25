# Batch 197 - Austria and Austria-Hungary, 1870 to 1913

Read on December 25, 2026.

## Sources used
- Austrian official statistical yearbook, volumes for 1886, 1892, 1894 and 1900 (archive.org sterreichisches02zentgoog, 04, 01, 00). Title pages opened: leaves n6, n8, n8, n6.
- A travel guide to Austria-Hungary printed in 1905 (archive.org austriahungaryi00baedgoog, title page n9). Batch 093 used another edition for Hungary and Romania only.

## Choices
- Accounts are for groups of railways, because the yearbook prints no single companies: joint Austro-Hungarian lines, lines run by the state railways, private lines, and the total. 1899 is left out because batch 062 already has it.
- Money is Gulden for 1881 to 1893 and Kronen for 1900 and for the undated fares in the 1905 guide. The yearbook prints 19,303.986 for 19303986 (comma for millions, dot for thousands).
- Operating cost is the "Betriebs-Ausgaben" column. "Sonstige Ausgaben" (other expenses) are left out. net_result is empty: the yearbook's surplus column counts state guarantee money and interest.
- Route length is the length the yearbook's footnotes give for the lines behind the figures (for example 15,436.347 km in 1885), not the length on Austrian soil in the table (13,317.293 km). It includes stretches in Hungary and leaves out some small lines. The footnotes give it only for 1885, 1891 and 1893, so other years have no length.
- Day pay in 1885 is general day labour at market towns, not railway pay, so it is filed as an everyday price.
- Item and amount quotes join column heading, town and value from one table with "..." between them.
- The guide does not date its fares, so year is empty. It prints three fares without class names, and the class column says so.
- "Ordinary train" is printed only for Gratz-Trieste. For Eger-Vienna and Prague-Vienna the guide prints "fares ...; express ...", so the first set is recorded as "not marked express".
- Prague to Vienna: the first ordinary fare (28 K. 80) is at the cut edge of the scan, so it was left out.

## Checks
- All group rows were added up for 1885, 1891 and 1893: receipts, operating costs, passengers and tonnes match the printed totals. Receipts by source add up to the total in all 12 years.
- The footnote lengths of the groups add up to the footnote totals in 1885 (with 83.886 km of state lines in private operation), 1891 and 1893.
- The 1892 volume prints averages for the state-run lines in 1891 (30.88 km per passenger, 176.91 km per tonne) that do not fit its own totals (about 36.7 and 107.7). No averages were used.

## Not used
- Prices of bread, meat and coal in larger towns (1900 volume, p. 140-141): that table prints no year on its pages.
- The 1901 volume (sterreichisches03zentgoog): leaves n270 and n300 are blank; it was not searched further.

## Sites skipped
- digital.wienbibliothek.at: the 1914 yearbook only started a download in the browser, and the page for the 1886 yearbook answered the fetcher with a browser check. Left there; nothing was pressed or solved.
- dlib.si (1912 pay of Trieste locomotive crews): timed out on the one retry.
- Not opened, as told: forschung.tmw.at, HathiTrust, fraser.stlouisfed.org. The 1868 railway yearbook was not opened (only 1867 costs).

## Gaps
- No single-company accounts, goods by kind, freight rates or railway pay, and nothing for 1870 to 1880 or after 1905.

## After the check
- 71 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
