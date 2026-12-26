# Batch 002: United States outside Texas, 1830 to 1849

## Choices
- Every amount is written with its cents where the page prints them. The Boston and Worcester table prints whole dollars.
- The travellers' guide prints no date for its fares, so the year is empty on 16 fares. The library dates the book 1846. The Boston to Worcester fare comes from a report dated May 25, 1844 and also has no year.
- Fuel and train-crew wages per mile run come from an engineer's article of the 1840s that used company reports, not from the reports themselves. They are whole-crew costs per mile, not one man's pay. Road names are kept as he prints them ("Georgia Road", "Central Road", "Western Road").
- The 1835 Charleston and Hamburg rates come from a 1908 book that reprints an 1835 almanac. "Per ft." is kept as printed; a line below the table speaks of cubic feet.
- The two Boston and Worcester freight rates were set by referees as one railroad's payment to the other, so rate_kind is empty. The award is signed May 21, 1844, which gives the year.
- Boston and Worcester 1843: the page before the table says it covers "the year ending on the first of December last", and the page with the table is signed May 25, 1844. That fixes the year as the one to December 1, 1843; the year quote is that sentence.
- Brakemen and conductors on the Baltimore and Ohio: the page gives no date for the rates, so the year is empty. The report answers an order of January 1843.
- Clerk and depot agent pay is the rate for the number of men named in who_it_covers; the table lists several rates for each job.
- Year for a May to May or June to May year is the year it ends.
- Second check: rate_kind is now empty on the 1835 Charleston and Hamburg rates too, because the page does not say published.

## Total check
- Raleigh and Gaston 1841-42: the printed cotton total is 749, the same as the flour total. The nine depots add to 5,146 bales. The total is not used; one depot is. All other column totals used add up.
- Baltimore and Ohio 1842, Baltimore and Susquehanna 1841, Boston and Worcester 1843 and Raleigh and Gaston 1842: receipts and expenses add to the printed totals.
- Raleigh and Gaston 1842: net is receipts less payments less $3,441.24 still owed.
- Baltimore and Ohio Washington Branch 1842: page 29 prints $206,548.53 received, page 30 prints $56,174.93 freight and $199,339.27 passengers, which add to $255,514.20. The total is left empty and the conflict is kept as a fact.
- Boston and Worcester tons are 88,324 on the scan; the machine text reads 88,824.

## Gaps
- No daily pay for enginemen, firemen or track laborers; no hours.
- No shippers' tariff by kind of cargo for the 1840s, and no coal rates.
- No everyday prices, rails, ties, water, tolls or insurance.
- 1830s are thin: one account (1838), one tariff (1835), some Baltimore and Ohio pay (1835 to 1839). Nothing before 1835.
- Philadelphia and Reading, South Carolina and Western Railroad have no account rows.

## Not reached
- The Georgia Railroad reports for 1840-1842 on archive.org would not show page images through the image address.
- The American Railroad Journal volumes and the 1840 Tanner guide were only partly searched, by page reader; nothing was taken from them.
- Von Gerstner's reports and the Massachusetts returns were not found on archive.org in the searches made.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.


## Second recheck (batch 288)
- All 98 records were compared again with the page images. 23 were removed (COST-002-001 to 015 and WAGE-002-015 to 022) because e-rara.ch bars automated reading in its robots rules. The lines above about the engineer's article no longer apply.
- FARE-002-001 now has the year 1844 and WAGE-002-013 the year 1843, so the lines above that call them undated no longer apply.
- 75 records remain. Details are in `decisions/batch-288.md` and `batch-288-check.csv`.
