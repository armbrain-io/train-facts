# Batch 568 decisions: Russia, 1886 to 1895

148 records: 91 shipments, 41 cost rows, 8 accounts, 4 average fare income rows and 4 average freight income rows. All numbers were read on page images on January 1, 2027.

## Source

- Archiv für Eisenbahnwesen, the journal of the Prussian Ministry of Public Works, as open Google scans on archive.org: 1897 (bub_gb_08zNAAAAMAAJ) and 1898 (bub_gb_Ns7NAAAAMAAJ). Both details pages show the Public Domain Mark 1.0 and do not name HathiTrust (1897 was read through the page-fetch tool, 1898 in the browser). The pages say only "Digitized by Google", with no "Original from" line.
- The title pages were not opened. The volume year is printed at the foot of page 1105 (1897) and page 1027 (1898).
- Printed pages cited: 1897, pages 1106, 1109, 1110, 1111; 1898, pages 1006, 1023, 1024, 1026 to 1029, 1032, 1033, 1035, 1036.
- Read and not used: 1897, pages 1099, 1101, 1104, 1105, 1107, 1108; 1898, pages 1001, 1010, 1014, 1018, 1021, 1030, 1031, 1034, 1037.
- Finding aid: the journal's own index for 1878 to 1898, as noted in leads-541.csv.

## Choices

- Russian rows of 1886 to 1895 in all earlier batches were compared first. The whole network of 1886 and 1893 (accounts) and 1886 (fuel prices, track upkeep) are in batches 541 and 471 and are not repeated.
- Fares and freight rates are income divided by traffic, not posted prices.
- Money is rubles and kopecks as printed. The income and fuel pages do not say whether these are paper (credit) or metal rubles; the capital tables on pages 1030 and 1031 do split the two.
- Fuel cost per 1,000 locomotive-versts is a cost of running, not a fuel price. The fuel price rows carry spending and quantity as extra facts.
- Costs by service of the state and private railways are extra facts on the accounts rows. They add up to less than the running costs of the same year.
- Route length is the length at the end of the year (page 1006), for the whole, state and private networks.
- Wheat by railway: the 15 lines with clear digits in 1894. The page says the goods were sent mainly ("vorzugsweise") on the lines it names, so they need not add up to the network total.
- Railway names are translated, with the printed German name in brackets.
- Ditto marks are kept in the quotes as „. "..." marks left-out columns and shortened dot leaders.
- The build ran through a copy of the batch 540 wrapper, which adds the ruble and kopeck signs to the check and appends the extra facts. The build script was not changed.

## Two figures for one thing

- Income per pud-verst 1894: 0.0230 on page 1035, 0.0227 on page 1029. Both are kept. The second fits the income and traffic.
- All goods 1894: 5,421,701 thousand pud (1898 volume, page 1029) and 2,609 million pud (1897 volume, page 1106). Both are kept. Batch 541 found the same kind of gap for 1891 and 1892.
- Passenger income 1895 ends in 218 on page 1027 and 219 on page 1035. The second is used.

## Left out because the print is doubtful

- Wheat 1894 of the South Eastern and Moscow-Nizhny Novgorod railways: one digit is not clear.
- Rye by railway 1894: the column runs into the book's fold.
- Administration costs 1893: state and private add up to 25,351,344 and 25,331,000 is printed.

## Sums checked

- Grain and flour 1893 and 1894 add up to the printed totals. The six figures of 1888 add up to 545.1 and 542.4 is printed; the total, not the sum, fits page 1106. Each of those seven rows says so.
- The 12 named goods and the rest add up to page 1106 in all three years, within rounding.
- Passengers by class and special travelers add up for 1894 and 1895. Workers and settlers add up to the 4th class.
- Income less cost equals the surplus for the whole network and for both parts in 1895. In 1893 and 1894 the printed surplus of the state and private railways is higher than income less cost (18,085 to 77,474 rubles, and 413 for the private railways in 1894). The printed surpluses add up to page 1034. Each row says so.
- State plus private gives the whole network for income, track upkeep, haulage and traffic, within single rubles or thousands.
- Fuel: spending divided by quantity fits each price within 2 kopecks for firewood and 1 for the others. The 1894 spending adds up to the printed 19,325,198 rubles. For 1895 it adds up to about 20,535 thousand, and 20,234,249 is printed.

## Gaps

- Nothing for 1878 to 1885, 1897 to 1899 or 1906 to 1908: research stopped at the reading limit. See leads-568.csv.
- No staff pay: the pages read print none.

## Skipped

- No site refused access.

## After the check
- 148 records kept, none removed. SHIP-568-019 now notes the 541.2 million pud figure from SHIP-541-068. `tools/build.py` must not be rerun for this batch from the old data file.
