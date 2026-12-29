# Batch 411 - Suriname 1905 to 1927, Paraguay 1965 to 1972, Ecuador 1965 to 1971 (nothing new for British Guiana)

## Sources used (read on the scanned page in the browser)
- Dutch colonial reports (Koloniaal Verslag) of 1922 and 1928, Suriname part: Leiden University scans on archive.org, marked public domain. The page fetcher earlier got a client error from kitlv-docs.library.leiden.edu for another title, and some of the same reports sit there too. That site was not opened; the archive.org series was used because the brief for this batch names it, as earlier batches did for the Dutch East Indies.
- Country reports of the German Federal Statistical Office on statistischebibliothek.de: Ecuador 1974 and Paraguay 1975. Page 2 of each was read and allows reprinting if the source is named: "Nachdruck - auch auszugsweise - nur mit Quellenangabe gestattet".

## Choices
- Suriname years are the "dienstjaar" (service year) of the table. No year-end date is printed, so fiscal_year_end is empty.
- Suriname accounts for 1905 to 1921 come from the 1922 report and for 1922 to 1927 from the 1928 report. The table runs over two facing pages: passenger and goods income stand on the left page, total and working cost on the right page, which prints no years. Rows were matched by their order and by adding up the parts.
- A small raised 5 after the cents is half a cent, so f 5 356,71 with a raised 5 is entered as 5,356.715. The same mark in cargo counts is a half (2 882 with a raised 5 is 2,882.5 sacks).
- Suriname money is "f (as printed)": the pages do not spell out the money. Paraguayan money is guaraníes: page 2 of the report explains the sign.
- Goods income leaves out gold and sand, which have their own columns. A note says gold was carried before 1909 too but not booked apart.
- Working cost leaves out write-offs. The loss is entered only for 1921 and 1927, where it is printed, and it is after write-offs.
- rate_kind is empty for the Suriname income per ton: the page does not use the word average.
- Cargo: ten goods for 1920 and 1921, eight for 1926 and 1927, plus gold for 1921 and 1927. The lists hold many more goods.
- Paraguay pay: 1968 is average gross earnings, 1965 and 1969 are agreed minimum rates. Bus drivers' pay is in costs.
- The build script does not know the Dutch "f" mark, raised half cents or the Paraguayan money sign; a small wrapper outside the repo added them.

## Totals checked and figures that disagree
- Suriname income parts add up to the printed total in every year from 1905 to 1927, except 1907 (parts are f 10.00 higher) and 1917 (7 cents higher).
- 1907 total: 88 342,36 in the 1922 report, with an extra half cent in the 1928 report (both kept as facts). 1908 length: 112.5 km against 112 km.
- 1921 working cost: f 435,524.70 (text and long table) against f 438,432.26 (detailed table). Both kept as facts. The printed loss of 1921 also rests on an income of f 211,186.22, which leaves out the railway telephone.
- Traffic tables print higher totals, f 214,963.145 for 1921 and f 119,959.505 for 1927, because they add sold materials. Not entered.
- 1921 income per ton-kilometre: the text prints f 0,137, but f 70,659.39 over 343,112.131 ton-kilometres is about f 0.206. Not entered. The 1927 figure of 0.099 fits.
- 1927 passenger income: 48 827,61 in the long table against 48 827,16 in the traffic table. The first one adds up and is used.
- Working cost as a percentage of income: the printed percentages differ a little from the printed sums in 1909 (139,81 against 139.02), 1917 (168,55 against 168.47), 1921 (205,63 against 205.47) and 1923 (189,02 against 189.27).

## Skipped
- kitlv-docs.library.leiden.edu, HathiTrust, cia.gov, World Bank and CEPAL were not opened.
- German country report on Guyana: only the 1993 edition was found, too late for the reuse rule.
- The 1908 colonial report (freight trade by rail and river) prints no railway tariff on the page read. The word search found no railway traffic table in the 1912 and 1916 reports.

## Gaps
- No fares and no freight tariff for any of the four countries. Nothing before 1905, nothing for Suriname after 1927, nothing new for British Guiana.

- The Dutch colonial reports used here are public-domain scans on archive.org, the same collection used in batches 381 and 403. They were not a substitute for a refused page.

## After the check
- 88 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
