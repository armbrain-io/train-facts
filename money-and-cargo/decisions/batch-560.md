# Batch 560 decisions: Austria 1890 to 1896

133 records: 100 shipments, 14 average freight income rows, 10 average fare income rows, 7 accounts and 2 pay rows. All numbers were read on page images on January 1, 2027.

## Source

- Archiv für Eisenbahnwesen, the journal of the Prussian Ministry of Public Works, as open Google scans on archive.org: 1892 (bub_gb_ycnNAAAAMAAJ, page 957), 1895 (bub_gb_nsrNAAAAMAAJ, pages 114 to 116), 1897 (bub_gb_08zNAAAAMAAJ, pages 77, 78 and 80) and 1898 (bub_gb_Ns7NAAAAMAAJ, pages 54 to 57, 60 to 65).
- The pages say only "Digitized by Google", with no "Original from" line. Title pages and details pages were not opened in this batch. Batches 537 and 546 record the Public Domain Mark for all four volumes.
- Finding aid: the journal's own index for 1878 to 1898 (bub_gb_KU8wAAAAYAAJ, printed pages 7, 24 and 25).
- Read and not used: 1898, pages 52 and 59; 1892, pages 136, 137, 140 and 955; 1891 (bub_gb_NsnNAAAAMAAJ), page 914; 1888 (bub_gb_WcjNAAAAMAAJ), page 272.

## Choices

- Austria only. Here it means the Austrian half of the monarchy. The index showed yearly reviews of Austria for years the data lacked.
- Money is written "fl. (as printed)" and "kr. (as printed)", because the pages print only short forms, never the words in full. Some lines, including those behind RATE-560-011 to 014, add "ö. W." (1895 volume, page 116; 1897, page 77; 1898, pages 62 and 65).
- State Railways accounts: income, expenses and surplus are for the whole network. Passengers, goods and passenger income leave out local lines run for others. Each row says so.
- State Railways 1891 and 1893: batch 197 has accounts on another basis, so no account row was added. The 1893 report gives income 80,026,377 fl., expenses 54,996,224 fl. and surplus 25,030,153 fl. for the whole network (1895 volume, pages 114 to 116).
- State Railways 1890: expenses only. The page used prints no income in florins.
- The same traffic appears in two sources for 1895: the national statistics (State-run lines, 11 kinds of goods) and the State Railways' own report (4 kinds). Do not add them together. Coal by company is part of each company's goods.
- Average income per person, tonne or kilometer is not a posted price.
- Pay rows are the whole pay bill of all Austrian railways, not one person's pay.

## Sums checked

- State-run plus private goods equal the printed total in every line except coal in 1895: 38,710,105 by addition, 38,730,105 printed. The rows say so.
- The 11 kinds of goods add up to about 3 million tonnes less than the printed totals (1894: 84,575,529 against 87,619,163; 1895: 84,445,007 against 87,518,441). Page 56 calls them "a number of the more important" goods.
- Goods by company add up to the private total in both years (in thousand tonnes).
- State Railways: income less expenses equals the surplus in 1894, 1895 and 1896. The percent shares of coal, timber and grain fit in 1893, 1895 and 1896.
- Average incomes were recomputed from income per km, line length and traffic. All 20 fit to the last digit or nearly so; 1896 per tonne gives 2.586, and 2.588 is printed.
- 1894 income per tonne: page 77 prints 2.674, page 78 prints 2.764. The first fits. Both are kept.
- All Austrian railways: income less cost is 106,981,400 fl. in 1894 and 101,790,476 in 1895, but the printed net yields are 106,829,929 and 101,700,506. Kept as printed, with a note.

## Gaps

- Nothing new for Hungary, Bosnia, Serbia, Bulgaria or Romania. The two Bosnian notes in the index (1888, page 272; 1892, page 136) give line lengths and no income or traffic on the pages read. Research stopped at the reading limit.
- No coal price on the pages read.
- Nothing for 1878 to 1889 or 1897 to 1908. See leads-560.csv.

## Skipped

- No site refused access.

## After the check
- 133 records kept, none removed. ACCT-560-007 now also carries the differing surplus printed on page 64. Some pages print "ö. W." after fl. or kr.; currency fields were left as they were. `tools/build.py` must not be rerun for this batch from the old data file.
