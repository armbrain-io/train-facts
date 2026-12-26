# Batch 251 - South Africa, 1860 to 1880 and 1990 to 2025
- Sources used: Statistics South Africa land transport releases (September 2017, 2018 and 2019), the passenger rail agency's 2025/26 annual report, Transnet's audited 2015 results presentation, a Cape select committee report on railway extension (1869), the Cape Colony handbook of 1875 and a travel book on South Africa of 1878.
- Earlier batches 058, 095, 113, 159, 177, 185 and 199 were listed first. Batch 159 already has the national rail accounts for 2012-2015, 2019 and 2023-2025 and the months of 2012, 2020 and 2025. This batch adds 2016, 2017 and 2018 only. Batch 058 already has the copper railway figures of the 1875 handbook, so they were not repeated.
- National monthly freight: the twelve rail months were added up for tons and income in 2016, 2017 and 2018. All six columns match the printed totals exactly.
- Statistics South Africa revises its figures each year. Each year is taken from the release one year later: 2017 from the 2018 release, not the 2017 one. Example: January 2017 is 18,075 thousand tons in the later release and 18,377 in the earlier one.
- National rail figures are calendar years. Transnet and passenger agency figures are financial years, named by the ending year (2025/26 is 2026). Transnet prints the end date only for 2015, so fiscal_year_end is filled only there.
- Transnet's three cargo lines add up to its rail total in every year except 2014 (210.5 against 210.4 printed). Its revenue line covers ports and pipelines too, so it was left out. mt is kept as printed.
- Passenger agency: only the actual figures are used. Targets are named in the summaries. Regional trips add up to the printed total. The bars mix target and actual, so those rows carry the "_words" switch. The 2024/25 trips are printed only as "77 million".
- The 1869 figures are an engineer's spoken round figures at the prices of his own day. The summaries say so. His figures for a whole future line per mile were left out. He also says the Cape Town and Wellington line's profits for the past year were returned at "upwards of £8,000": a lower limit, so not a record.
- The books of 1875 and 1878 do not date their prices, so the year is left empty.
- Farm and mine pay is filed as an everyday price, not railway pay. Group names used in the old books are given in plain modern words.
- Two amounts printed in words (pence per yard, pence per sleeper) and "Ten shillings a week" carry the "_words" switch.
- Sites skipped: the Gautrain fare poster of June 2016 on the Citizen newspaper site is gone (page not found). A long archive.org search address was refused by the page fetcher as too long and was not tried another way. A 1870s handbook by a London outfitter shows up only on HathiTrust and was not opened.
- Statistics South Africa's December 2010 release was opened but does not split rail from road in the table seen, so it was not used.
- Gaps: no fares, no freight rates, no railway pay by job after 1990, and nothing for the 1990s and 2000s. Natal, the Transvaal and the Orange Free State before 1880 are not covered.

## After the check
- 79 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
