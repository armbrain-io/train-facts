# Batch 673 - United States, 1853 to 1891: average freight rates by railroad, and New York to Detroit rates

- Source: Senate Finance Committee report "Wholesale Prices, Wages, and Transportation", part 1, dated March 3, 1893. archive.org item wholesaleprices00finagoog. Its details page names Harvard University, shows no licence limit and no HathiTrust or "Original from" mark; the item record says NOT_IN_COPYRIGHT.
- Average rates: Table 130, printed page 616 (leaf n666). Its note on sources is on page 615 (leaf n665), and the text about it on page 614 (leaf n664).
- Route rates: Table 31, New York to Detroit, all rail, printed pages 490 and 491 (leaves n530 and n531). The left page gives dates and rates, the right page the destination.
- Money: the pages read print cents and do not say paper or gold. Batch 004 holds a lower 1866 figure for the Erie (1.712 cents) than Table 130 prints (2.43). The 2.43 is clearly legible and was added as RATE-673-134; both rows say that they disagree. The batch 004 source turned paper money into gold, and Table 130 does not say which money it uses.
- Year: Table 130 prints single years and does not say calendar or financial. Table 31 prints dates; each row uses one printed date, named in its summary, so it is not a yearly average.
- Table 31 does not say whether the rates are published or actually paid, so rate_kind is empty. It names no railroad, so railroad is empty.
- The table prints both "Pittsburg" and "Rwy."; names are kept as printed.
- Railroad and year pairs already in batches 001, 003, 004, 014 and 138 were avoided, counting "Erie R. R." as the same road as the New York, Lake Erie and Western.
- The tables print no totals, so there was nothing to add up. The averages were not recomputed from Tables 131 to 133.

## Left out

- Blurred figures in Table 130, for example the New York, Lake Erie and Western in 1870, 1872 and 1874, the Fort Wayne line in 1859, 1860, 1864 and 1888 to 1890, and the 5.60 printed for the Chicago, St. Louis and Pittsburg in 1869.
- The New York to Detroit mileage (smudged middle digit), and the tea, sugar and starch columns (blurred).
- Table 129 (ocean steamers) and Table 78 (river boats): outside the dataset's scope.

## Gaps

- No passenger rates or railway pay were added. A search of the machine text for "passenger" gave no table in the freight part. Pay tables are in other volumes and partly used in batch 151.
- No site refused a page.

## After the check
- 134 records (133 kept, 1 added for the Erie 1866 rate that disagrees with batch 004). `tools/build.py` must not be rerun for this batch from the old data file.
