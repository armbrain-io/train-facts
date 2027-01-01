# Batch 539 decisions: Australian state railways, 1895/96 to 1904/05

143 records: 85 shipments, 26 average freight income rows, 19 accounts, 10 average fare income rows and 3 upkeep costs. All numbers were read on page images on January 1, 2027.

## Source

- Archiv für Eisenbahnwesen, the journal of the Prussian Ministry of Public Works, as open Google scans on archive.org: 1898 (bub_gb_Ns7NAAAAMAAJ), 1905 (bub_gb_a9TNAAAAMAAJ) and 1907 (bub_gb_j7vNAAAAMAAJ). The pages used say only "Digitized by Google", with no "Original from" line. Archive.org's record gives the Public Domain Mark for 1905 and 1907 (read in this batch); batch 532 records the same for 1898.
- Title pages were not opened. The volume years are printed at the foot of pages 1347 (1898), 915 (1905) and 969 (1907).
- Each article, "Die Eisenbahnen in Australien", reviews the official reports of the state railways. The 1898 article was found in the journal's own index (bub_gb_KU8wAAAAYAAJ, image n16), the others in the contents pages of the volumes (image n6 of each).
- Printed pages used: 1898: 1345, 1347 to 1350. 1905: 914 to 917. 1907: 956 to 961, 963 to 970.
- Read and not used: 1898: 1346. 1907: 962.

## Choices

- Years are the ending year of the financial year: 1905 means July 1, 1904 to June 30, 1905. Tasmania 1903 is the calendar year, as the page says. The average freight income table for 1896 is headed only "1896".
- No accounts for New South Wales 1896 and 1897 or for Victoria 1905: batches 460 and 047 have them.
- Freight and fare figures are income divided by traffic, not posted prices. rate_kind is "average", as the pages call them averages (Durchschnitt).
- The journal prints "t" or "Tonnen". It does not say whether these are metric or English tons, so the unit is "t (as printed)". Nothing was converted.
- Money is £ and d as printed.
- Ditto marks are kept in the quotes as „. Words in square brackets are added from the line above.
- Horses, cattle, sheep and pigs of New South Wales are printed for one year "against" the year before; both years are used. Calves are left out to keep the batch short.
- On page 1349 the print says "Vollballen" where the later volumes say "Wollballen". Wool bales are not recorded.
- Newcastle coal is a port figure from the same pages, not railway tonnage, so the railway field is empty.
- The quote check was switched off (`_words`) for the livestock and Newcastle rows and for goods rows from the 1898 volume, because they print split years such as 1896/97. Figures were checked by sums where the page allows it.
- The build ran through `wrap539.py`, which adds the £ and d signs to the check and appends 14 extra facts (staff, haulage cost, lines left out, total running costs). The build script was not changed.

## Left out because the print is doubtful

- Queensland 1904/05: timber is printed as 7,879 t, but the kinds then miss the printed total of 1,712,243 by 170,912.
- Queensland 1903/04: track upkeep per mile (98.?9) is smudged.
- South Australia 1904/05: cattle and sheep numbers in the footnote are smudged. Haulage per train-mile (18.61 pence) makes the parts add to 47.09, not the printed 46.87.
- New South Wales 1904/05: income per tonne-mile of livestock and of all goods, and the average haul of grain and hay, are smudged. So is the haul of firewood in 1902/03 and of South Australian goods in 1904/05.
- Tasmania 1903: 2.10 pence per tonne-mile does not fit the printed 69.43 pence a tonne and 34.86 miles, which give about 1.99.

## Sums checked

- Income less cost equals the surplus in all accounts, except Victoria 1904, where the print is £1 higher. Income parts add up to the totals where all parts are printed (Victoria 1904: £1 over).
- New South Wales goods add up to the totals in 1903/04 and 1904/05. In 1895/96, 1896/97, 1901/02 and 1902/03 the four kinds listed add to less than the total.
- Queensland goods of 1903/04 add up to 1,572,226 t.
- Tonne-miles by kind in 1896 and 1902/03 add up to the totals. Hay at 0.04 pence in 1902/03 fits the printed average for all goods.
- Suburban fare income divided by passenger-miles gives the printed pence in all six years.
- Palmerston line: "per tonne" 5.23 and 5.76 pence only fit as per tonne-mile, so per_unit is empty.

## Gaps

- No pay and no coal price paid by a railway is printed on the pages read. Staff are given only as head counts.
- Nothing for 1878 to 1894, 1897/98 to 1900/01 or 1905/06: research stopped at the reading limit. See leads-539.csv.

## Skipped

- No site refused access.
- SHIP-539-007 income left out: its last digit is smudged and no total confirms it.

## After the check
- 143 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
