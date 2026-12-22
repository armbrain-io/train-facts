# Batch 054: Russia and the Soviet Union

## Choices
- Money is kept as printed. The 1865-1876 railway tables print only "Rbl." (rubles); the same article writes "Rbl. Met." and "Rbl. Kred." elsewhere, so the tables are not labelled metal or paper here. The 1922 slide prints only "коп.", so the currency is plain "kopecks". The 1922 and pre-1961 rows carry the same kind of warning in their summaries.
- Kopecks are dropped from the account columns and kept in the row quotes. Receipts less expenses equals the printed net result, to the kopeck, in every account row used.
- In the 1878 journal, the quotes keep the commas, dots, gaps and dashes as they show on the scan; the value columns use commas and minus signs.
- Freight rates for 1879-1880 are fractions of a kopeck and are kept as printed (1/12 and so on), so the amount is not a decimal number.
- The 1879-1880 and 1922 rates come from modern lecture slides, a secondary source.
- The checker removed the five 1939 rates (RATE-054-011 to 015) and the 1930s game note: their distances came from a chart axis. The IDs are not reused.
- The 1922 rows leave the railroad field empty because the slide names none.
- The 1906-1910 cargo figures count goods handed in for dispatch. The yearbook warns that goods sent on again are counted again. Livestock is in thousand head, everything else used is in thousand poods.
- The 2024 cargo figures come from a news agency report of the railway company's statement, not from the company's own page.
- Rows used are a selection from the tables, spread by year and cargo.

## Total check
- Grain in 1910: the eight listed grains add to 852,373 thousand poods; the printed grain line is 855,434. In 1906 they add to 695,455 against 697,552. The table says "including", so the list may not be complete.
- The Konstantinovo per-verst figure for 1875 is printed without a minus sign although the year was a loss; that year is not used.

## Gaps
- Nothing before 1865: no page with Tsarskoye Selo or early Nikolai Railway fares or receipts was opened.
- No costs file rows, no pay before 1940, no Soviet or modern fares, no cargo between 1957 and 2024, no modern receipts or pay.

## Sites skipped
- istmat.org sent one "too many requests" answer; opened later at a slower pace.
- fs.moex.com did not connect in the browser; doria.fi, booksite.ru and one ru.wikisource.org page did not open for the page reader.

## Tool change
- Russian money words were added to the currency word list in tools/build.py.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
