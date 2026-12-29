# Batch 082 - Korea, Siam, Dutch East Indies and Indonesia, Philippines, 1903 to 1960

## Choices

- Main sources: the Railway Bureau of Chosen report for the 1916 financial year, the Statistical Bulletin of the Philippine Islands 1922, the statistical yearbook of the Netherlands East Indies 1926, the Statistical Pocket Book of Indonesia 1961, and a 2023 article on Thai and Burmese railways in the journal Southeast Asian Studies.
- Where the scans come from: the yearbooks are on SEADELT, a research library of the French CNRS and ENS Lyon. Its pages do not say who scanned them. The Philippine bulletin carries an old library stamp of a Bureau of International Relations at a university, so that scan was made from a library copy by someone unnamed. No Google or HathiTrust mark is on any page used. The Korean report is a private upload to archive.org, with no such mark on the pages opened.
- Financial years in Korea: the table prints single years (1907 to 1916) and only the cover of the 1916 report gives an end date, March 31, 1917. So the printed label is used as the year. Batch 060 used the ending year: its 1914 is the financial year 1913. No row here uses the financial years 1913 or 1914, so nothing is repeated.
- Money: Korea in Japanese yen and rin (a thousandth of a yen; the key is under the first table). Philippines in pesos, printed with the peso sign on the first line of each column. Dutch East Indies in thousands of guilders, printed "1 000 g.". Indonesia in rupiahs. Siam in baht, as the article writes.
- The money check in the shared build tool does not know "rupiah", "baht" or "1 000 g."; they were added in a wrapper outside the repo. The tool itself is unchanged.
- Average earnings per ton-mile and per passenger-mile are averages, not tariffs or ticket prices.
- Dutch East Indies: the classes of passenger income are in the summaries; the table has no total for passengers, so that field is empty.
- Indonesia 1939 to 1960: the table has traffic but no money.
- Siam 1935 tons are the article author's estimate and are marked so.
- Philippines: tons by cargo leave out government goods, so their total (1,088,436 in 1922) is lower than the tons in the railway table (1,166,856).
- Game notes: fields without a supporting row are empty.

## Totals checked

- Korea: tons by cargo for 1907 and 1916, and stores bought for 1907 and 1910, add up to the printed totals. Stores bought in 1916 come out at 4,895,536, 3 yen less than the printed 4,895,539; said in the rows.
- Korea: freight and fare averages were divided out and agree for every year used. The 1909 freight average (23.4) does not agree with the freight money and ton-miles beside it, so it was left out. Workshop pay for 1914, 1915 and 1916 does not agree with wages divided by man-days, so those years were left out.
- Philippines: income parts, tons by cargo and rice by month all add up.
- Dutch East Indies: income parts, and income less costs, add up in every row used. Two years were left out: Java 1925 (the parts and the cost and surplus figures give 63,831, the total is printed 63,731) and Palembang 1924 (the parts give 2,245, the total is printed 2,242).
- Indonesia: the two railways add up to the total in every year used; 1937 freight does not and was left out.
- Siam 1935: the cargoes listed do not add up to the printed grand totals (to Bangkok, 104,302 against 109,760 from the north and 363,680 against 370,154 from the northeast), so the list seems to leave some goods out. The totals are not used.

## Left out

- The article says the railway cut the cost of moving paddy from Bangkok to Khorat "by as much as 7.2 baht per ton". It is not clear whether 7.2 is the cut or the new charge, so there is no row.

## Sites skipped

- kitlv-docs.library.leiden.edu (Indisch Verslag, Leiden): the page fetcher got a client error. Not tried any other way.
- seadelt.net, Statistical Pocketbook of Indonesia 1941: the page fetcher got a client error for this file. Not opened.
- Thai statistics office (nso.go.th): not opened; batch 060 met a bot check there.
- Handbook of Philippine Statistics 1903-1959 on SEADELT: one page was opened and carries a "Digitized by Google" mark, so nothing was used.
- core.ac.uk, World Bank report on Korean coal and cement transport (1983): only the page fetcher looked at it; not used, because it is a copy of a World Bank document.
- pbc.gda.pl, Economisch Weekblad 1939: opened by the page fetcher only; no railway tables in that issue.
- Cambridge Core, railway statistics of Netherlands India 1883 and 1893: behind a paywall.

## Gaps

- French Indochina: no rows; batch 060 has 1929 and 1930. See the leads file.
- Korea after 1917, Siam after 1935, the Philippines after 1922 and Indonesia after 1960: no rows. No records for the 1890s, or for the 1960s after 1960 and the 1970s.
- No published freight tariff or ticket prices by class, apart from one teak charge in Siam.

## Check

- A second reader reopened every cited page. No number changed and no row was removed. Labels, summaries and game notes were tightened; see batch-082-check.csv.

## After the check
- 82 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
- seadelt.net is run by economic historians with French CNRS backing; it does not say where its scans come from. No Google or HathiTrust mark was seen, so its rows are kept.

## Moved to batch 401 (28 December 2026)
- 6 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
