# Batch 414 - Suriname 1905 to 1923, Ecuador 1917 and 1962 to 1978, Paraguay 1956 to 1978

## Sources used (read on the scanned page in the browser)
- Dutch colonial reports (Koloniaal Verslag) of 1906, 1921 and 1924, Suriname part: Leiden University scans on archive.org, marked public domain. One sentence on the rate rise of December 1, 1920 is cited from the 1922 report, reopened in the check.
- Country reports of the German Federal Statistical Office on statistischebibliothek.de: Ecuador 1965 and 1980, Paraguay 1968 and 1981. Each prints a notice that allows reprinting if the source is named, and nothing more.
- One US diplomatic letter of January 11, 1919 on history.state.gov. Batch 086 already took its coal prices, so only the 1917 deficit is new. The whole letter was read on the page in the check.

## Choices
- Suriname money is "f (as printed)"; the 1905 monthly table also heads its columns "in guldens", so those rows say guilders. A small raised digit after the cents is a further decimal, so 0,40 with a raised 8 is entered as 0.408.
- Suriname fares are average income per passenger, not listed fares. Rates are average income per ton. rate_kind is empty because the pages do not say published, paid or average.
- The railway name for the 1921 and 1924 reports is cited from another page of the same report.
- The yearly 1905 averages (0.375, 0.214 and 2.773) are the mean of the nine monthly averages, not income divided by traffic, so monthly figures were entered instead.
- Cargo of 1922 and 1923: six goods of about forty in the list. Batch 411 holds 1920, 1921, 1926 and 1927.
- The accounts of 1922 and 1923 were already in batch 411 and were not repeated.
- Paraguay 1956 to 1964: the railroad field is empty, because the note naming the state railway stands on the line length and not on the traffic rows.
- Ecuador all railways 1970 is left out: batch 411 holds it as facts.
- Ecuador craft pay of 1962 is in 1950 prices, so the currency says constant 1950 sucres. Pay outside the railway is in costs.
- The build script does not know the Dutch "f" mark, raised digits, or the marks for guaraníes and sucres; a small wrapper outside the repo added them.

## Totals checked and figures that disagree
- 1905 monthly tons and freight income add up to the printed totals (2,053.5 tons and f 5,356.715).
- 1920 monthly tons (9,702) and freight income (f 42,318) add up. Gold income adds up (f 2,706); gold weight as read comes to 230,149.5 grams against a printed 230,152.
- 1920 second-class income for December looks like 10,063, but the row total, the column total and the printed average of f 0.58 need 10,563. Not entered as an amount.
- 1923: the text prints f 0,11 a ton-kilometre, but f 55,305.20 over 302,348.034 ton-kilometres is about f 0.18. Not entered. The four sections add up to the ton-kilometre total.
- 1923 working-cost lines of the track and traction services add up to their printed sums.
- 1923 fuel: the printed quantities at the printed average costs make about f 7,098, but the fuel bill is f 18,687.82. The pages read do not explain it.
- 1905 first month: the printed tons and income give f 3.82 a ton, the table prints f 3.83.
- Early 1906 income adds up to f 21,789.455.
- Ecuador: the goods table headed 1963 has the same grand total (700 million) as the table for 1962.
- Paraguay 1976: 29.0 thousand passengers does not fit 16 million passenger-kilometres on 441 km. Entered as printed with a warning; the print is clear, and the report text (page 9) does not explain the figure.
- Paraguay 1960: traffic is printed although a note says the railway was shut down in 1959 and taken over in 1961.

## Left out
- The weight of gold carried in 1923: its last small digit cannot be read.
- Paraguay track workers in 1976: the last digits are smeared.
- Ecuador state spending on railways in 1954 and 1961: no column fits it.
- kitlv-docs.library.leiden.edu was not opened. No site refused the browser in this batch.

## Gaps
- No printed fare list or freight tariff for any of the three countries: word searches in the 1906 report found none.
- No railway income or cost for Ecuador after 1917 or for Paraguay in these reports' transport pages.

## After the check
- 99 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
