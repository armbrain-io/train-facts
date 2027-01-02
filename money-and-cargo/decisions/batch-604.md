# Batch 604 decisions: United States grain, cotton, hog and packing-house freight rates 1866 to 1902

Rate records and 4 game notes, all read on the page image on January 2, 2027.

## Source

- Same report as batch 603: Interstate Commerce Commission, Railways in the United States in 1902, Part II, 1903 (archive.org item cu31924092554231; title page and rights line were checked in batch 603).
- Scan pages used: n84 (printed page 79, all-rail grain), n85 (page 80, lake-and-rail wheat), n109 (page 104, Kansas City to Chicago), n139 (page 134, compressed cotton). Pages n10 and n11 (contents) were used only to find them.

## Choices

- The tables print a new line for each change of rate. The rule was the first dated line of each year, so a row is not an average or a typical rate for the year. The summary gives the date. Exceptions, each dated in its summary: 1873, 1890 and 1896 grain, 1897 corn, 1871 hogs, and the lines marked export.
- Lake-and-rail wheat uses the first week of June each year. Five rows also quote the first week of November.
- rate_kind is empty on every row: the tables used do not say published, paid or average, and the text pages before three of the four tables were not read.
- The cotton line running from June 30, 1899, to April 1, 1902, is recorded under 1902.
- Live hogs are per car before 1894 and per 100 pounds after, as printed.
- Fractions are written as decimals in the amount field. The summary and quote keep the printed form.
- No railroad is named in any of these tables, so that field is empty.

## Checks and doubts

- The tables have no totals to add up.
- Left out: all-rail grain 1864 and 1865 (already in batch 014), cotton route and year pairs already in batches 001 and 006, and cotton for 1887, 1890 to 1898.
- Left out as doubtful: grain on April 14, 1873 (the page seems to print 16, far from its neighbours), hogs on April 22 and August 25, 1890 (smudged), other grain on July 1, 1871, wheat by lake and rail in June 1880, and the grain line dated April 14, 1902, which is later than the end date in the table title.

## Gaps

- Lumber and bituminous coal were not reached. No table title seen in the contents names lumber.
- Two archive.org pages were slow to load but did load. No site refused access.

## After the check
- 140 records kept, none removed; 82 summaries trimmed. Three table titles read "Freight Rates Charged"; rate_kind is still left empty because "charged" does not say published, paid after rebates, or average. Scan n84 calls the lake-and-rail figures "quotations of the prevailing rates". `tools/build.py` must not be rerun for this batch from the old data file.
