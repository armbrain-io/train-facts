# Batch 603 decisions: United States freight rates 1862 to 1902 from a government tariff review

89 rate records and 5 game notes. Everything was read on the page image on January 2, 2027.

## Source

- Interstate Commerce Commission, Railways in the United States in 1902, Part II, A Forty-Year Review of Changes in Freight Tariffs, 1903 (archive.org item cu31924092554231). The details page shows Cornell University Library as contributor, prints no licence or rights line, and names no other library copy service. It is a United States government publication of 1903.
- No earlier batch uses this item. Batches 001, 003, 004 and 006 use a different 1898 government bulletin on some of the same routes, so route and year pairs already recorded there were left out.
- Scan pages used: n6 (title page), n18 (introduction), n49 (class rates), n90 and n91 (live stock and dressed meats), n92 and n93 (oil and anthracite).

## Choices

- rate_kind is "published" only for lines dated 1894 or later, because page n18 says the 1893 to 1902 figures were compiled from tariffs filed with the Commission. It is empty for earlier lines: page n49 says the class-rate data came from company records, not whether the rate was actually paid.
- The tables print a new line for each change of rate. One dated line per cargo and year is recorded, not a yearly average. The summary gives the date. The line picked is often a low or a high one, so the rows should not be read as typical for the year.
- Lines running to April 1, 1902, are recorded under 1902, except the anthracite line, which starts on April 1, 1901, and is recorded under 1901.
- Railroad is filled only for the anthracite table, which names the Lehigh Valley Railroad.

## Checks and doubts

- The tables have no totals to add up. The crude oil rates per 100 pounds were checked against the printed rates per 315-pound barrel and agree.
- Dressed beef, April 1, 1902: Table XLIX prints 40 cents. Table XLVIII on the page before gives 45 cents as the present rate. The summary says so.
- Left out: the 1869 class rates (first digit of the year missing in the scan) and a March 12 line with no year printed.
- The report says summer competition with lake and canal routes was often given as a reason for low rail rates. The sentence runs onto a page not read, so the seasonal field is empty.

## Not used

- Items cu31924092555303 (Part IV, state regulation) and cu31924092554249 (Part V, taxation) are other parts of the same work and hold no rate tables that were looked at.
- archive.org full-text search for this work failed with a server error, so pages were found from the table of contents.

## After the check
- 89 records kept, none removed; one conflicting figure added as a fact (RATE-603-046). `tools/build.py` must not be rerun for this batch (a fact was added by hand).
