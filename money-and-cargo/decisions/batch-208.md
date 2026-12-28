# Batch 208: Portugal, 1856 to 1935

## Used
- Gazeta dos Caminhos de Ferro (cp.pt, site of the national railway): tariff sheets bound with issues 21 and 22 of 1889, and the receipts tables of issues 432 (December 1905) and 648 (December 1914).
- Boletim da C.P. (cp.pt): no. 4 of 1929 (first years of the line, 1856 to 1859, and goods tons of 1928) and no. 67 of January 1935 (food-store price list).

## Choices
- The receipts tables run from 1 January to a printed day, not a full year. Each summary gives the day, and fiscal_year_end is empty.
- The first working year ran from 1 November 1856 to 31 October 1857 and is filed under its ending year, 1857.
- The 1850s figures come from a history article of 1929, not from papers of the time. Each summary says so. The passenger count of the second year (423.786) is not used, because the article does not give the dates of that year.
- The 1858 goods price has two parts (100 réis per 100 kg, 20 réis per 20 km). The article does not say how they combine, so they are two rows and rate_kind is empty.
- Empty containers: the price column names no money. The sheet's own minimum charge is in réis, and that quote is cited.
- Goods tons of 1928: the magazine writes the year only for the old network. The summaries say so for the other two.
- Season tickets and store prices keep the printed "$" as the currency.
- 1935 store prices: rows with two prices, or printed "variável", are left out.

## Checks
- Fish tariff: every price in réis is 180 times the price in pesetas beside it.
- 1905 table: the printed difference equals the two totals on every line used. For the Companhia Real old network, the total to 25 November plus the last week does not give the printed 1905 total (2.000.000 réis apart); the difference column agrees with the printed total. Companhia Nacional 1904: the last two printed lines are 600 réis apart; the difference column agrees with the printed total.
- 1914 table: the Companhia Caminhos de ferro Portuguezes general network total for 1913 is 50.000$00 off the printed difference, so 1913 is left out. Companhia Nacional is one centavo off. Porto á Povoa e Famalicão (totals do not fit the difference) and Guimarães (the printed sign is wrong) are left out, and their lengths look swapped.

## Skipped
- ine.pt, statistical yearbook of 1969: the page opened this time, but the PDF links only download a file and do not open in the browser, and the scan has no text layer. Not used.
- Boletim da C.P. no. 435 (1965): the "Taxas" section is an exam question with no prices. No. 490 (1970), 473 (1968), 330 (1956), 250 (1950), 12 (1930) and 5 (1929) were only searched through page summaries; no pay table was found.
- HathiTrust was not opened.

## Gaps
- No railway pay for Portugal was found, and nothing after 1935 was added.
- Page links: PDF pages 2 and 6 of Boletim no. 4, page 2 of Boletim no. 67, page 17 of Gazeta no. 22 and pages 17 and 18 of Gazeta no. 21 were reached by turning pages from a loaded link in the same file. The other links were loaded directly. The checker later loaded all six exact links and each opened the right page.

## After the check
- 91 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.

## Reuse terms (28 December 2026)
- The Portuguese railway company's site (cp.pt) bans reproducing or storing its contents without written permission. The 91 rows citing it were removed, with the game notes that rested on them. They remain in the repository's history (commit b446d6e) if permission is obtained. Do not use the site.
