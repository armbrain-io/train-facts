# Batch 052 - Mexico, 1850 to 1910

- Main sources: the government's "Reseña histórica y estadística de los ferrocarriles de jurisdicción federal" (1895), "Geographical and Statistical Notes on Mexico" (1898), the Mexican Year Book edition with figures to 1910, the US Department of Labor bulletin of January 1902 on labor conditions in Mexico, and "The Railway Revolution in Mexico" (1895). All were read on scans.
- Money: Mexican silver pesos, printed as $. The 1851 tariff counts in pesos and reales, so its amounts stay in reales. The labor bulletin says its wages are in silver or Mexican currency, worth somewhat less than 50 US cents a peso. No US gold or British pound figures are recorded.
- The Mexico City to Veracruz tariffs (freight and fares) and the Tehuantepec fares carry no date. Year is empty; the same book's traffic tables end in 1894.
- The export rates stand under the heading for domestic goods, "De México á Veracruz y viceversa", without places of their own. Those places are used and the summary says so.
- The 1851 and 1854 tariffs name no company. The railroad field describes the section of line. The 1854 tariff runs over onto page 3; its date and distance are cited from page 2.
- Mexican Railway accounts: income other than fares is printed as "productos diversos". It is not entered as freight income. Figures include the Ometusco to Pachuca line, which the book says it could not separate.
- Mexican National passenger income includes mail.
- Mexican International: the page prints two tables, both furnished by the company; the second has higher gross earnings (1890: 1,126,366.41; 1896: 2,900,925.33). The first table is used because it splits freight from passengers.
- Mexican Year Book rows for 1909-10 cover freight traffic only, so total income is empty. The kind of ton is not named.
- The archive lists this Year Book scan as 1908, but its tables run to December 1910.
- Food prices are ranges, as printed, for 4 January 1901. Prices printed with small fractions were left out because the fractions are hard to read.
- tools/build.py was not changed.

## Totals checked

- Mexican Railway: fares plus other receipts equal the printed total in all six years used.
- Mexican Central: freight, passenger and other income equal the printed total in all three years used.
- Mexican National: income parts equal the total, and total less costs equals net, in both years used.
- Mexican International: passenger plus freight equals the total in both years used.
- Mexican Year Book: the seven railways add up to the printed totals for tons and earnings in 1909-10. Tehuantepec traffic adds up in 1907 and 1910.

## Gaps

- No shipments by commodity were found. The shipment rows give direction or border point only. Company reports of the Mexican Central, the Mexican Railway and the Interoceanic are the likely place; none turned up on archive.org in the searches made.
- No fuel, tie, rail or repair costs. No accounts before 1873. National totals for 1873 to 1895 are announced on page 210 of the 1898 book but were not opened (see leads).
- The University of Wisconsin library page showed "Browser not allowed" and was skipped. The Memorias and the Anuario estadístico were not found as scans.
- Mexican Central (1885, 1890) and Mexican National (1889): page 197 of the same book prints other official totals. They are kept as amount_conflicting facts. The Central table there includes the Tula to Pachuca branch.
- "Silver" is printed in the 1902 bulletin and the 1898 book says the railways earned in silver. For the 1854 tariff and the 1895 book, which print only $, it rests on the date.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 1 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
