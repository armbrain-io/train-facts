# Batch 512 decisions: Austria, 1901 to 1907

81 records: 13 accounts, 30 pay rows, 12 repair costs, 11 average freight income rows, 6 average fare income rows and 9 shipments. All numbers were read on page images on January 1, 2027.

## Source

- Archiv für Eisenbahnwesen, the journal of the Prussian Ministry of Public Works, as open Google scans on archive.org: 1905 (bub_gb_a9TNAAAAMAAJ), 1906 (bub_gb_kLrNAAAAMAAJ) and 1908 (bub_gb_3bzNAAAAMAAJ). The pages say only "Digitized by Google", with no "Original from" line.
- Printed pages used: 1905: 217, 224 to 226, 229 (official statistics for 1902) and 238 to 241 (State Railways in 1903). 1906: 153 to 155, 158 (official statistics for 1903) and 166 to 169 (State Railways in 1904). 1908: 951 and 952 (Aussig-Teplitz Railway).
- The year 1905 is printed at the foot of pages in that volume; its title page was not opened. Batch 510 opened the title page of 1906 and batch 473 that of 1908.

## Choices

- Two official sources overlap. The general statistics cover every line run by the State; the yearly report of the State Railways gives traffic for a smaller network (8,350 km on average in 1903). Both are kept under different railway names.
- Money in the general statistics is printed in millions of Kronen with one decimal and kept so. The exact net yield and surplus of 1901 and 1902 are extra facts in Kronen, because one row can hold only one money unit.
- For 1902, the same figures stand in both volumes; the 1905 volume is cited.
- Pay is the total for each group. The pay per head in the summaries is our division.
- Average income per kilometer, passenger or tonne is not a tariff or ticket price. rate_kind is "average" only where the page prints "durchschnittlich".
- State Railways income in the main field is operating receipts. The surplus also counts central management and other items, so income less costs is shown only in the extra facts for 1903 and 1904.

## Conflicts

- State Railways 1903: the 1905 volume prints 32,303,546 t of ordinary freight and 4.04 Heller per tonne-kilometer; the 1906 volume prints 32,203,546 t and 4.14 Heller. The 1906 figures fit the printed income, the yearly increase and the total tonnage, so they are in the fields. The others are extra facts marked conflicting.

## Left out

- Express goods income per tonne-kilometer for 1902 (21,66 or 21,68 Heller): small digits unclear.
- Average purchase price of locomotives and cars (1905, page 223): outside this dataset.
- Aussig-Teplitz 1859 and 1882: outside the decades asked for, and "Kr." is printed only beside 1907. Tonnes moved from rail to ship at Aussig are printed only as upper limits by decade.

## Sums checked

- State plus private equals the total for passengers, goods, baggage, income, costs, surplus, staff and pay in every year.
- The five staff groups add up to the printed totals of people and pay in all three years.
- State Railways transport income adds up for 1902 to 1904. Receipts less expenses equal the surplus for 1903 and 1904. Income divided by traffic gives the printed averages.

## Gaps

- Nothing for the 1870s, 1910s or 1920s. The journal's index for 1878 to 1898 lists no yearly review of Austria before the 1880s on the page opened, and no scan after 1908 was identified. Two pages on the State purchase of the Elisabeth Railway (1881 volume) held no yearly figures.
- No fuel price. No route length for private lines, or for 1903 in the general statistics.
- 81 rows, not 100: research stopped at the reading limit.

## Skipped

- No site refused access. Some archive.org catalog searches failed with an error.

## After the check
- 81 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
