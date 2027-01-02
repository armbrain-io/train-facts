# Batch 586 decisions: Germany, goods by kind and railway results, 1892 to 1896

150 records: 103 shipments, 35 costs, 4 accounts, 4 rates, 4 fares. All numbers were read on zoomed page images on January 1, 2027 (CST).

## Source

- Statistisches Jahrbuch für das Deutsche Reich 1897, open Google scan on archive.org (bub_gb_QCgoAAAAYAAJ). Its item data gives Public Domain Mark 1.0 and names no HathiTrust; the pages opened say only "Digitized by Google". Title page opened: Berlin 1897.
- Printed pages cited: 53, 54, 55, 58, 59, 136 and 137 (page image = printed page plus 10).

## Choices

- Picked because the dataset had 1886, 1891 and 1908 for goods by kind for all Germany, and no all-Germany accounts, rates or fares for 1892/93 to 1895/96.
- Goods: every kind in the table for 1895 except "other goods" and bone charcoal; 20 main kinds for 1892. The figures for 1893 and 1894 are in the 1895 summaries.
- The table prints ditto marks for kinds of grain, wood, soda and sugar; quotes keep them. "Steine, gebr." is an abbreviation the page does not explain; the quote keeps it and no meaning was chosen.
- Operating years keep the printed form (1892/93). The table prints "92/93" under "1891/92", so the year quote shows both. Accounts, rates, fares and costs use `_words` for that reason; their figures come from the same strings that the sums below test, or were read on zoomed images.
- The 1897 pages read do not say when the operating year starts, so fiscal_year_end is empty. An earlier yearbook (batch 193) says the lines mix calendar and budget years.
- Passenger income in the accounts includes luggage, so it does not divide exactly into the passenger average, which covers passengers only.
- Prices are wholesale prices from the yearly table. Footnotes 4 to 11 on page 137 were read; footnote 4 (dressed weight) is used.

## Sums checked

- Goods: all 80 kinds (bone charcoal and other goods included) add up exactly to the printed totals in all eight columns. Inside, out, in and through add up to the 1895 figure in every row.
- With livestock turned into weight by the printed factors, the grand totals match within 1 thousand tonnes.
- Accounts: the three kinds of income add up to total income, income less cost equals the surplus, and state plus private lines equals the length, in all four years.

## Gaps

- No passengers by class and no staff pay on the pages read. Research stopped at the reading limit. See leads-586.csv.

## Skipped

- No site refused access. The word search inside the volume returned a server error, so pages were found from the printed contents list.
- The archive.org items whose names begin "per_statistisches-jahrbuch" were not opened; their rights were not checked.

## After the check
- 150 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
