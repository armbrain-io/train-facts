# Batch 532 decisions: Norway 1884 to 1897 and Switzerland 1884 to 1896

135 records: 18 accounts, 73 shipments, 26 average fare income rows, 12 average freight income rows and 6 costs. All numbers were read on page images on January 1, 2027.

## Source

- Archiv für Eisenbahnwesen, the journal of the Prussian Ministry of Public Works, as open Google scans on archive.org: 1890 (bub_gb_8GIwAAAAYAAJ) and 1898 (bub_gb_Ns7NAAAAMAAJ). The pages used say only "Digitized by Google", with no "Original from" line. Batch 530 records the Public Domain Mark for both; the details pages were not opened again here.
- Articles were found in the journal's own index for 1878 to 1898 (bub_gb_KU8wAAAAYAAJ, images n34, n45 and n46).
- Printed pages used: 1890: 871 to 874 (Norway). 1898: 83 to 89 (Gotthard Railway), 791 and 792 (Norway), 1044, 1048 and 1049 (Switzerland). Pages 869, 870, 790, 1043, 1045 to 1047, 1050 and 1051 were read for warnings and headings.
- Title pages were not opened. "Archiv für Eisenbahnwesen. 1898." is printed at the foot of pages 781 and 1043; the 1890 year comes from batch 530.

## Choices

- Split years are written as printed (1887/88). Money is kroner, øre, francs and centimes as printed.
- Average income per passenger, per passenger-kilometer and per tonne-kilometer is income divided by travel, not a ticket price or tariff. rate_kind is "average" only where the page says "Durchschnittsertrag".
- The Gotthard rows for 1884 to 1894 are per kilometer of line, because the page prints them that way. 1892 was left out: batch 213 already has that year's income.
- Swiss figures cover locomotive railways only (said on page 1044). Yearly income and cost for 1894 to 1896 are already in batch 213 and were not repeated.
- The page names pairs of countries for Gotthard goods but no direction, so the from and to fields are empty.
- The timber and firewood row is the sum of the three rows after it.
- The index page is the country source for the Gotthard Railway: it lists the article under "Schweiz".

## Left out because the print is doubtful

- 1890 volume, page 872: the 1888/89 column is smudged at the page edge. No account row for that year.
- 1898 volume, page 792: freight tonnes and income per kilometer for 1895/96. Page 1048: 1896 tonnes of "goods of all kinds" and average trip.
- 1898 volume, page 87: first-class income per Gotthard passenger in 1896 reads 14.93 or 14.98.
- Percentage shares of Swiss freight by type (page 1048) are in small print and were not zoomed, so they were not used.

## Sums checked

- Norway's freight by type adds up exactly in 1887/88 and 1888/89, and so do passengers and passenger-kilometers by class in all three years. Every printed share fits except other goods in 1888/89 (12.07 printed, 12.04 worked out; noted in the row).
- Ordinary freight of 1887/88 is 1,023,211 tonnes on page 871 and 1,023,212 on page 872. Both are kept.
- Norway 1886/87: income less cost is 1 krone more than the printed surplus. 1896/97: costs work out at 71.2 percent of income, 71.0 is printed.
- Norway 1895/96: the printed shares are slightly off the printed total of 1,568,701 tonnes; the gap is clear only for grain (6.35 printed, 6.30 worked out).
- Norway's passenger and goods income per kilometer of line gives more per passenger-kilometer and tonne-kilometer than the printed averages. The pages do not explain it.
- Gotthard income parts, costs and surplus add up in 1895 and 1896. Income per passenger and average trips fit the class shares. Goods income per tonne-kilometer of 1896 (7.43) fits tonnes times average haul, not the 130,303 thousand tonne-kilometers on page 89, which would give about 7.32.
- Swiss averages per passenger-kilometer and per tonne-kilometer fit income and traffic in all three years.
- Swiss surplus on page 1050 does not equal income less cost in 1895 and 1896. Not used.

## Gaps

- No staff pay and no coal price were found. The Gotthard article gives staff numbers only. Coal appears as freight in Norway.
- Nothing for 1878 to 1883 or after 1897: research stopped at the reading limit. See leads-532.csv.

## Skipped

- No site refused access. One archive.org word search returned no matches.
- After rebuilding with `tools/build.py`, the extra facts must be added again.
- The checker opened the title and details pages: 1890 and 1898, Public Domain Mark.

## After the check
- 135 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
