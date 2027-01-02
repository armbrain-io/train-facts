# Batch 569 decisions: Italy, 1879 to 1896

83 records: 32 accounts, 39 shipments (income by kind of goods), 8 costs, 3 average freight income rows and 1 average fare income row. All numbers were read on page images on January 1, 2027.

## Source

- Archiv für Eisenbahnwesen, the journal of the Prussian Ministry of Public Works, as open Google scans on archive.org: 1882 (bub_gb_HMbNAAAAMAAJ), 1884 (bub_gb_jcbNAAAAMAAJ), 1892 (bub_gb_ycnNAAAAMAAJ), 1895 (bub_gb_nsrNAAAAMAAJ), 1897 (bub_gb_08zNAAAAMAAJ) and 1898 (bub_gb_Ns7NAAAAMAAJ).
- The details pages of 1882 and 1884 were read in this batch: Public Domain Mark 1.0, no "Original from" line. Batches 491, 537 and 546 record the same mark for the other four, so those details pages were not opened again.
- The pages with a visible mark say only "Digitized by Google". Title pages were not opened. "Archiv für Eisenbahnwesen. 1884." is printed at the foot of page 137 of that volume.
- Printed pages used: 1882: 40, 41. 1884: 137, 138. 1892: 102, 104, 105, 106, 109, 110, 111. 1895: 404, 405. 1897: 110. 1898: 938, 939, 941, 942.

## Choices

- Batch 530 already covers Italy 1881 to 1897. New here: 1879, 1880 and 1881 for all Italy, the full Adriatic money table for 1889, the 1888 goods income and costs, Sicily 1888/89 and 1889/90, receipts by network for 1892/93 and 1893/94, three company accounts for 1893, and fuel prices.
- Batch 530 has an Adriatic total row for 1888 and 1889 without goods income or costs. The rows here are named "both networks together" and add what was missing. For 1888 only the new figures are given.
- Main network, second network and both together are separate rows, so they must not be added together.
- Income by kind of goods has no quantity, because the tables print none.
- Gross income belongs partly to the state, so income less cost is not the company's profit. The net result is left empty for the Adriatic and Sicilian companies. The Adriatic company's own surplus is in the summary.
- Three rows dated 1893 come from an Italian comparison study and differ from the 1892/93 and 1893/94 receipts because the period is different or not stated.
- Fuel prices and average income from the same study have no year in their tables, so the year is empty and the summary says so.
- Extra facts at the end of batch-569-facts.csv back the side remarks in summaries. Add them again if the batch is rebuilt.

## Left out because the print is doubtful

- 1895 volume, page 405: 1893/94 income of the state lines run by the Venetian company (a digit is smudged).
- 1898 volume, page 942: fuel price of the Adriatic network (27 lire, first decimal smudged).
- 1898 volume, page 941: average income per passenger-kilometer of the Adriatic and Sicilian networks (decimals unclear).
- 1892 volume, page 110: the last column (Sicily 1889/90, both networks) is cut off. Only the total printed again on page 111 is used.

## Sums checked

- 1879 and 1880: income parts add up to the totals, and income less cost equals the net figure, to the hundredth. 1881: parts add up; income less cost is 1 lira below the printed net figure.
- Adriatic 1889: parts add up for each network. 1888: the main network parts add up to 2 lire less than printed. The parts of the second network add up to 301,841 lire more than its printed income, about the 301,839 lire printed for the cut-off stretches, so the 1888 parts seem to include those stretches. The total for both networks adds up exactly with them.
- Sicily: main network 1888/89 is 1 lira above and second network 1 lira below the printed figures on page 110; page 111 prints the sums that fit. 1889/90 adds up.
- Costs by service add up for the Adriatic (1888, 1889), Sicily (both years) and all Italy (1881).
- 1892/93 and 1893/94: lengths and receipts of the networks add up to the printed totals (1893/94 was checked with the smudged figure read as 1,028,000).
- 1893 study: income and cost divided by length give the printed averages.

## Conflicts seen

- 1895/96 receipts: the 1897 volume prints 128,846,947 lire for the Mediterranean, 103,517,224 for the Adriatic, 9,865,468 for Sicily and 12,362,367 for other lines. The 1898 volume, used in batch 530, prints slightly higher figures. Only the Venetian company's row, which batch 530 lacks, was added.

## Gaps

- No pay by job, no goods tonnes by kind and no passengers by class were found on the pages read.
- Nothing for 1878, 1884, 1885 or after 1896. See leads-569.csv.

## Skipped

- No site refused access. Research stopped at the reading limit.

## After the check
- 83 records kept, 1 removed (COST-569-009: the Sicilian fuel price has a smudged digit, 28.70 or 23.70). `tools/build.py` must not be rerun for this batch from the old data file.
