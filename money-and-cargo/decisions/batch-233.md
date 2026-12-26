# Batch 233: Sweden, 1922 to 1983

## Choices
- Money is kept as printed: kr., kronor, millions of kr. or öre. Nothing was converted.
- For 1926 and 1927 the expense total is used as operating cost. It also counts interest, renewals and costs outside railway work. The page prints no net figure, so net_result is empty.
- The tables for 1942 to 1974 print passenger and goods income only, so revenue, operating cost and net result are empty. The table for 1978 to 1983 prints no money at all.
- "Income per journey" is used as an average fare and "income per ton" as an average rate. Both are averages printed by the yearbook, not worked out here.
- The 1922 goods rows for Bergslagernas are fixed surcharges only, not whole rates. The summaries give the percentages that came on top.
- Pay of 1 July 1923 is starting pay before the 36 % cost-of-living supplement. The end of the scale is in the summary. Only the class A and class F places are used. The country, railway and "per year" quotes come from other pages of the same chapter, as in batch 211.
- Shop prices for 1950 and 1952 are the town column. The country column was left out.

## Total check
- 1926 and 1927: all income and expense columns add up to the printed totals. Goods tons and state goods income add up too.
- Average income per ton was checked against income and tons for every year in the tables. Most agree within rounding. They do not for all railways in 1970 (20,48 printed, about 21,45 worked out) and for the state railways in 1972 (23,78 printed, about 24,3 worked out). Neither average is used as a record.
- Average income per journey is 1 to 3 % lower than passenger income divided by journeys in most years up to 1964. The table does not say why. For all railways in 1972 it is higher (10,14 printed, about 9,81 worked out), so that fare was not used.

## Not done
- Nothing after 1983: the 1995 yearbook was not opened. No railway pay after 1923, and no fares by class, were found in the pages read.
- Table 143 of the 1929 yearbook (single lines) was not read.
- PDF pages opened by a direct link, most with a reload mark (?n=...) before the #: 1929 pages 1 and 205; 1953 pages 1, 180 and 214; 1965 page 1; 1975 pages 1, 181 and 220; 1985 pages 1 and 173; staff chapter page 27. Reached by turning pages: 1929 page 204, 1953 page 181, 1965 pages 192 and 194, 1975 page 221, staff chapter page 28, goods chapter page 11. Staff chapter pages 8 to 10 were taken from batch 211 without opening them again.
- build.py does not know "kronor" as a money word, so the batch was built with a small wrapper that adds "kr" and "öre". The checks are unchanged.

## Sites skipped
- None refused or blocked. HathiTrust was not opened.

## After the check
- 98 records kept, none removed. The cover pages of the 1929, 1953 and 1965 yearbooks, cited for the country, were opened and read after the check. `tools/build.py` must not be rerun for this batch from the old data file.
