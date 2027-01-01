# Batch 541 decisions: Russia, 1882 to 1892

148 records: 106 shipments, 20 cost rows, 10 accounts, 6 average fare income rows and 6 average freight income rows. All numbers were read on page images on January 1, 2027.

## Source

- Archiv für Eisenbahnwesen, the journal of the Prussian Ministry of Public Works, as open Google scans on archive.org: 1890 (bub_gb_8GIwAAAAYAAJ) and 1895 (bub_gb_nsrNAAAAMAAJ). The pages used say only "Digitized by Google", with no "Original from" line. Earlier batches record that the title pages and the Public Domain Mark of both volumes were checked; they were not opened again here.
- Printed pages cited: 1890, pages 452, 453, 454 and 456; 1895, pages 87 to 90, 616, 618, 620, 623 and 624.
- Read and not used: 1890, pages 450 and 457; 1895, pages 86, 611, 613, 614, 617, 619, 621 and 622; 1891 (bub_gb_NsnNAAAAMAAJ), page 1033.
- Finding aid: the journal's own index for 1878 to 1898 (bub_gb_KU8wAAAAYAAJ), printed pages 33 and 34.

## Choices

- Russian rows of 1878 to 1895 in all earlier batches were compared first. Batch 471 has 1893 for the whole network, batch 124 the Central Asian Railway. No railway and year repeats.
- Goods by kind: page 88 introduces the table as what was sent ("zum Versand gelangten").
- Fares and freight rates are income divided by traffic, not posted prices. rate_kind is "average" from page 623.
- Fuel rows give the price; spending and quantity are extra facts. Costs by service for 1886 and 1887 are extra facts on the accounts rows. Track upkeep and guarding has its own two rows.
- Money is rubles and kopecks as printed. The income pages do not say whether these are paper or metal rubles.
- Coal burned by the railways by district (page 617) is not cargo carried, so it is a lead, not rows.
- Ditto marks are kept in the quotes as „. "..." marks left-out columns, and also shortened dot leaders.
- The build ran through a copy of the batch 540 wrapper, which adds the ruble and kopeck signs to the check and appends the extra facts. The build script was not changed.

## Two figures for one thing (both kept)

- Passenger and goods income 1883, 1891 and 1892: page 623 is higher than pages 618 and 620.
- Income per passenger and per passenger-verst 1891 and 1892: page 618 and page 623 differ.
- Income per pud 1891: 5.03 on page 620, 5.01 on page 623. The income and amount on page 620 give 5.01.
- All goods 1891 and 1892: 4,332 and 4,485 million pud on page 620, but 1,957 and 1,942 million on page 87. The pages read do not explain the gap.

## Left out because the print is doubtful

- Petroleum and other naphtha products 1889 and 1890; grain by rail to the Azov ports and to the Austrian border 1892; 2nd class passengers 1892.
- Income per pud-verst on page 620 for 1892 does not fit its own income and traffic; the rounded figures of page 623 are used for all three years.

## Sums checked

- The six kinds of grain and flour add up to the printed total in all five years. Rail plus water grain adds up for 1884 to 1888.
- The 12 kinds as a share of all goods (page 86) fit for 1890, 1891 and, within 0.1, 1892. For 1889 they work out 0.2 higher than printed. For 1882 they give about 60 percent against 63.3 printed.
- Income less cost equals the surplus in all accounts except the state railways: 1891 is printed 2 rubles too low and 1892 10 rubles too high. State plus private gives the whole network for 1891 and, within thousands, 1892.
- 1885 goods share of income is printed as 78 percent; the sums give 81.
- Costs by service add up to the running costs of 1886 and 1887 within rounding.
- Fuel: spending divided by quantity fits each price within 1 kopeck. Naphtha 1883 is printed 12 and works out at 13.0; the summary says so.

## Gaps

- Nothing for 1878 to 1881 or 1893 to 1895, no single railways and no Asian lines: research stopped at the reading limit. See leads-541.csv.
- No wage rows: page 454 prints staff numbers and total pay for 1887, not pay per person.

## Skipped

- No site refused access.
- The checker opened both details pages: Public Domain Mark.

## After the check
- 148 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
