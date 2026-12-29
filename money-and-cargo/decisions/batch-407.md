# Batch 407 - Nicaragua 1883 to 1930, Guatemala 1881, El Salvador 1909-10
- 36 records: 13 rates, 17 fares, 2 pay rows, 3 taxes, 1 company result. No shipments. The target was about 80; the reading budget ran out first.
## Choices
- Nicaragua: government orders printed in the official gazette. No open scan of these gazette pages was found, so the typed text on leybook.com was read. Its question page says the texts come from the National Assembly's legal database, and its home, about and question pages show no ban on reuse. The 1883 pay order is a scan.
- Prices printed as "$ 1-20" are entered as 1.20. Amounts printed in words are entered as numbers with the printed words as the quote.
- The orders print only "$", so the currency is "$ (as printed)". The 1883 order says pesos but not whether per month, so the pay period is empty.
- The 1895 branch tariff prints $ 0.10 for second class both one-way and return. Kept as printed. It does not say which goods are in each of the six freight classes.
- The 1885 tariff was provisional. The August 1886 order refers to a later tariff of September 26, 1885, which was not found.
- The 1916 contract and the 1881 Guatemala concession set legal maximums, so rate_kind is empty. The 1916 line was still only planned; its higher ceilings after 20 years were not entered.
- El Salvador 1909-10: the amount is what was left for distribution after interest and debt payments. The book prints no total receipts, so revenue is empty. The year is entered as printed.
- Orders that only give percentage cuts or rises are in the leads file, not in the records.
## Skipped or not found
- docutren.com (yearly railway results by country): the page fetcher showed one page, but earlier batches could not open the site in the browser and no access terms were found. Not used.
- University of Missouri-St. Louis digital library: sends visitors to a challenge page. Left alone.
- nicaragua.justia.com: its terms page could not be read, so nothing is cited from it.
- Statesman's Year-Book 1890: the word search gave a client error, so the book was left alone. The 1892 search found no match for Corinto. The 1895 and 1921 Nicaragua pages were read: line lengths only.
- Pan American Union bulletins of 1894, 1897, 1899, 1902, 1904 and 1905: word searches for railway found no fares, rates or receipts for these countries.
- US State Department papers on Honduras (1912), Nicaragua (1897, 1928), Guatemala (1887, 1890) and the Dominican Republic (1907): no usable railway prices in the documents looked at.
- "Railways of Central America and the West Indies" (1925) was found only on HathiTrust. Not opened.
- Wisconsin digital collections refused earlier batches. Not opened.
- No rows for Honduras, the Dominican Republic or Costa Rica.

## After the check
- 36 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
