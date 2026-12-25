# Batch 150 decisions: Australia and New Zealand before 1900

All pages were read as scans on December 25, 2026, from three papers on the Parliament of Tasmania's own site. The page fetcher opened all three as well.

## Sources used

- 1896 Session II, No. 36: the Tasmanian railways' general manager compares rates in Tasmania with New Zealand, New South Wales and other colonies (rates, season tickets, averages, 1895 cargo, milk price).
- 1894, No. 55: outside expert's report on the Tasmanian railways, with appendices and reply (1893 accounts by line, Sorell Line pay). It reprints the New South Wales return of every railway and tramway rate of pay in April 1893.
- 1889, No. 54: Tasmanian railways report for 1888 (coal by mine, coal rates, Derwent Valley Line, Western Line averages).

## Choices

- Money: the pages print only £, s. and d., so the currency is written "as printed".
- Tables that print shillings and pence in columns (9 4) are entered as 9s 4d. `_words` is set on those rows because the script cannot match the two forms; the batch file checks the digits against the quote instead.
- 1896 rates: the tables have no date. They are dated by the covering letter of July 2, 1896, which speaks of the rates in operation; pages 7 and 8 say the same of the appendix tables and season tickets. rate_kind is empty because the page does not call them published or paid.
- Rates for 200 miles and more in Tasmania were left out: page 9 says the longest haul was 200 miles and that reduced rates were charged at that distance.
- Rows show the general table rate. Page 6 says Tasmania took 10 percent off live stock lots of 10 trucks or more over some distance; the distance is a handwritten correction.
- New South Wales pay: the amount is the rate held by the largest group in each job, and the quote shows the other rates. For every job with more than one rate, the men were added up and match the printed number.
- Accounts by line, 1893: the page calls the split approximate. Receipts and expenses of the ten lines add up to the printed totals, and receipts less expenses match the printed profit or loss for every line used.
- Zeehan Line 1893: miles open reads 28.50 and fits the total, but the printed receipts per mile imply 36 miles, so the length is empty.
- Average goods charge in 1895: page 7 gives 1.83d. a ton-mile and page 4 gives earnings of 1.49d. The report does not explain it; the row says so and keeps 1.49 as amount_conflicting.
- Average grain haul in Tasmania was not used: the figure is unclear on page 5 (30.22 or 39.22).
- The season ticket table also has a Great Western Railway (England) column with a star; it was not used.
- Milk price: for the season just past, so the year is empty.
- Receipts by line for Derwent Valley 1888: goods receipts of the stations were added and match the total.
- Coal by mine 1888 adds up to the printed 35,345 tons.

## Left out

- Appendices IV, V and VII of the 1894 paper (railway accounts for 1888, 1892 and 1893, working costs, and yearly totals from 1855): the pages do not name the colony. See leads.

## Sites skipped

- natlib.govt.nz, abs.gov.au and Trove: not opened, as instructed or because of earlier refusals.
- victorianrailways.net: not opened, because an earlier batch met an automatic wait page there.

## Gaps

- Everyday prices are thin (milk only). No pay by job for New Zealand, Victoria, Queensland, South Australia or Western Australia, and nothing before 1886.

## After the check
- 100 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
