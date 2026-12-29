# Batch 066 - Romania, Bulgaria, Yugoslavia and Greece, 1860 to 1989

See the CSV files for the records.

## Sources used
- Statistical Yearbook of the German Reich, 1926, 1930, 1937 and 1941, international section (Mannheim University Library's own scans): state railway accounts, 1912 to 1940.
- West German Federal Statistical Office country reports on Greece (1961), Yugoslavia (1962), Bulgaria (1967) and Romania (1971), from the German statistical offices' shared library: traffic, pay, shop prices.
- La Roumanie, an economic and commercial study, 1898 (archive.org, scan of a University of Michigan copy): Romanian net profits.
- Baedeker's Greece, 4th edition, 1909 (archive.org, scan from the University of Toronto): fares, horse hire, a night's bed.

## Money
- Lei, leva, dinars and drachmas are kept as printed. The 1898 book counts Romanian money in francs. Nothing was converted between currencies.
- Greek pay for 1951 is in old drachmas (1 new drachma was 1,000 old ones, says the page). Greek prices from 1955 are in new drachmas.
- Amounts in the accounts are in millions, as printed.

## Choices
- Split financial years stay as printed (1926/27). The end date is given only where a footnote prints it.
- The 1898 book's grain rate ("not yet 4 centimes" per ton and kilometer) was removed in checking: it is an upper limit, not a rate, and is not dated.
- The 1909 fares and prices are not dated by the guide, so year is empty. It names no class beside each fare; its introduction gives the order (1st, 2nd, 3rd) and says 2nd is about 20 per cent cheaper.
- Fares printed as "9 dr. 5" are written 9.05. "_words" is set on the 13 fare rows only, for this reason; every fare was compared with its quote by a small script.
- Only the Athens to Thebes page names its railway (the Larissa Railway). The other fare rows leave railroad empty.
- In the 1941 yearbook the surplus column runs off the scan, so net_result is empty there, except for Romania, where it can be read.
- 1965 and later rows, and the Greek and Yugoslav rows for the 1950s and 1960, hold traffic only: the reports print no railway money.
- Not every year in the tables was taken. Romania 1884-1887, 1889-1891, 1893-1895, 1924, 1927, 1934, 1938, 1967-1969, Bulgaria 1921/22, 1926/27, 1933/34, 1948, 1963, 1964, Greece 1933/34, 1937/38, 1950, 1956-1958 and Yugoslavia 1934, 1938, 1955-1959 are there for anyone who wants them.
- The build ran through a small script outside the repo that adds lei, leva and drachmas to the currency check. The shared tool was not changed.

## Sums
- Income minus cost equals the printed surplus or loss in every row that has all three.
- Romania 1896: 18,233,916 francs over 2,930 km is 6,223 a kilometer; the next page prints 6,438.
- Passenger and freight income do not add up to total income in the yearbooks. Other income is not listed. The gap is large for Romania in 1923 (2,027 of 3,095 million).
- Yugoslavia 1960: standard gauge is 9,152 km in the table and 9,159 km in the text. The table adds up to the printed total; only the total is a row.

## Sites skipped
- nsi.bg (Bulgarian yearbooks 1909 and later), pretraziva.rs (Serbian yearbooks), publikacije.stat.gov.rs (Yugoslav yearbook 1935), restitutio.bcub.ro (books on Romania in 1900): the page fetcher got a client error and does not say why. As in earlier batches they were left alone and not opened in the browser.
- fraser.stlouisfed.org: client error on the PDF of Highways of Commerce (volume 12). Not opened.
- pbc.gda.pl (Romanian statistics 1926): the fetcher opened it, but an earlier batch was refused in the browser, so nothing was used.
- digi.econbiz.de (Economic Jugoslavia and a Romanian handbook): bot check in earlier batches. Left alone.
- search.library.wisc.edu: "Browser not allowed". cia.gov reading room: closed for maintenance. wifo.ac.at: the 1942 report answers 404 in the browser.

## Gaps
- No shipments: no open source with tons by kind of cargo was found, so grain, oil, timber, currants, ore, livestock and plums have no tonnage. No usable freight rate was found.
- No Romanian, Bulgarian or Yugoslav fares, no railway staff pay outside Greece, nothing before 1883 and nothing after 1970.
- No accounts for Serbia before 1914 or for the Greek narrow-gauge companies.

## After the check
- 80 records kept, 1 removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.

## Moved to batch 401 (28 December 2026)
- 2 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.

## Moved to batch 401 (28 December 2026)
- 2 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
