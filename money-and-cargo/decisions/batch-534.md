# Batch 534 decisions: Britain and Ireland railway pay, 1886 to 1913

All 115 wage rows were read on page images on January 1, 2027, with closer crops of every table used.

## Sources

- Board of Trade, Report on the work of the Labour Department with Abstract of labour statistics, 1894 (archive.org item reportonworklab00britgoog, printed pages 118 to 123, n328 to n333). The details page shows no licence line and says the book was digitized by Google from Harvard University; the pages say only "Digitized by Google", with no "Original from" line. Its title page was not opened; the 1894 date comes from the details page.
- Board of Trade, Report on Changes in Rates of Wages and Hours of Labour in 1913, Cd. 7635, printed 1914 (archive.org item cu31924000691638; title page n6, railway text n36 and n37, tables n67 and n75). The rights check used the item's metadata record, which has no licence or rights field; the details page itself was not opened.
- Board of Trade, Abstract of labour statistics, table of 1900 to 1909 (archive.org item abstractlabours00tradgoog, n683), used only for conflicting Scottish figures. Its metadata says NOT_IN_COPYRIGHT; the details page and title page were not opened.

## Choices

- The 1907 inquiry (Cd. 6053) was not found as an open scan, so this batch uses other official returns. It has no weekly hours: hours_worked is empty on every row.
- 1891 rows give the band that held the most men, as batch 022 did. Eight jobs already in batch 022 were left out.
- Average earnings for country and year pairs already in batches 022, 026, 098 and 494 were left out.
- 1886 rows are for private or unnamed carriage and wagon works in Birmingham as a group, so railroad is empty.

## Checks

- All three 1891 tables add up, by row and by column, to the printed totals.
- United Kingdom averages were divided out from wages and staff. All fit except 1912: the page prints 27s 4½d, the division gives about 27s 4d. The printed figure is kept and the summary says so.
- England and Wales 1908 is 25s 6¾d on page 38 and 25s 6¼d on page 30. Ireland 1911 is 20s 9½d on page 38 and 20s 9¾d on page 30. Both are kept, with the page 30 figure as amount_conflicting.
- Scotland 1902 to 1905 and 1907 to 1909: the earlier abstract prints different averages and smaller staff counts. Both are kept.
- Scotland 1906 is 23s 4d on page 38 and 23s 3d on page 30, against 23s 4¼d in batch 494. No new row was added.

## Sites skipped

- Google Books search showed a human check. It was left alone.
- archive.org text search failed for two items (an error on its side).

## Gaps

- No weekly hours, no figures by company, and no rates by job after 1891.
- `tools/build.py` alone drops the conflict and note facts; they were added after it ran.
- The checker opened all three details pages: no restrictive licence, HathiTrust or "Original from" mark.

## After the check
- 115 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
