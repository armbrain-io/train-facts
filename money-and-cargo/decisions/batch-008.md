# Batch 008 - United States, 1910-1919

- 106 rows were read and 30 dropped to keep the batch at the size asked for: mostly second examples of the same thing. The same tables hold many more rows.
- Three sources, all read from page images: the Statistical Abstract of the United States for 1919, the Railway Earnings Section of the Commercial and Financial Chronicle for September 19, 1914, and a 1915 visitors' booklet for the San Francisco exposition.
- Years follow each table. The abstract mixes years ended June 30 and calendar years; each summary says which.
- Which roads are counted changes: 1910 leaves out switching companies, 1914 to 1916 also leave out roads earning under $100,000 a year, and 1917 counts only roads earning $1,000,000 or more. Do not read small changes between those years as real.
- 1917 shipments are tons counted once, where the trip began. The two pig iron rows (1915, 1916) include tons received from other roads. Do not compare the two sets. The table says a ton "generally" means the short ton, so the unit is `tons`. Anthracite by company is in long tons, soft coal by company in short tons.
- Company accounts are for July 1, 1913 to June 30, 1914. The printed heading gives only "July 1 to June 30" and "1913-14". The net figure is after running costs and taxes and before interest. Miles are those of June 1914. Names are kept as printed, with the fuller name in the summary.
- The 1919 national account covers ten months only. Its fiscal year end is left empty.
- St. Louis to New York rates come from a table of averages, so rate_kind is `average`. The 1918 figures applied from June 25, 1918.
- San Francisco fares are announced round-trip fares. The booklet does not state the class, so class is empty. Hotel prices are "from ... up", stored as the lowest price.
- Coal in ton lots: the table does not name the ton, so the unit is `ton`.

## Totals

- 1917 tons where the trip began: every group and the grand total add up exactly (1,264,015,725).
- 1915 manufactures: the parts add up to 272,486,240, but the page prints 972,486,240, which looks like a misprint. That total is not used.
- Coal by company: the 1910 and 1917 columns add up exactly. My readings of the 1918 and 1919 anthracite columns and the 1918 soft coal column did not, so no figure from them is used. The last soft coal column is headed 1918 a second time under a title that ends in 1919.
- 1916 (calendar), 1917 and 1919 revenue parts add up to their totals. Company nets agree within $2.

## Skipped and missing

- A 1904 exposition guide and post-1930 timetables turned up and were not used: wrong decade.
- Missing: freight rates on coal, livestock, lumber and other goods by route; one-way fares, fares by class and sleeping-car prices; bread; farm day pay; ties, water, repairs and insurance; company passenger and tonnage counts; company accounts for other years; wages after 1917; shipments by commodity for 1918 and 1919; seasonal shipments.

## Second check

- Every source page was reopened and every amount compared with the scan. No amount changed and no row was removed. Changes are in batch-008-check.csv.
- The 1916 national account (table 232) leaves out switching companies only. The $100,000 cut-off applies to the traffic, freight, fare and wage tables, not to that account.
- The 1917 hourly wages count only roads earning over $1,000,000 a year (note 1 on printed page 347).
- The 1918 St. Louis to New York figure is a rate in force from June 25, 1918, in a table titled average rates. It stays `average` because this edition does not call it published.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Third check (tighter quote rules)

- Every cited page was opened again and every amount matched. No row was removed.
- `rate_kind` is now empty for the three revenue-per-ton-mile rows: the page does not call them published, paid or average.
- The 1917 national account counts only roads earning $1,000,000 or more, so it is no longer named "all US railroads". The 1916 one leaves out switching and terminal companies.
- The Burlington, Quincy Omaha and New Haven tables print no $ sign. Their currency rests on the front page, which says cents were dropped and results may vary "a dollar".
