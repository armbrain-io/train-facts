# Batch 433: season tickets and commuter passes, 1874-1981

99 records, all fares, from three countries: United States, Britain and Australia. The brief asked for a spread across many countries; that was not reached. See Gaps.

## Sources
- Pennsylvania Railroad booklet on its suburban stations (archive.org, Smithsonian Libraries scan): monthly and school ticket rates in effect May 1, 1874, read on the page images. The monthly rates were compared with the Philadelphia column of the booklet's table of rates between stations.
- Hansard, written answer of August 1, 1966: British monthly season tickets for 1939, 1948, 1951, 1964 and 1966. This is the official typed record online, not a scan.
- Western Australian government gazettes of 1965, 1973 and 1981: railway fare books, read on the scans.

## Choices
- per_unit is "season" on every row. How long the ticket lasts is in the class field and the summary.
- Distance stands only in the distance column; the check took it out of the class field.
- Pounds, shillings and pence are written like £1 7s 3d; the pages print them in columns.
- Britain: the table is headed British Railways, also for 1939; the railroad field is empty for the 1939 rows, since the source names no company for that year. Scottish rates could differ, says a note under the table. The 40-mile row was left out.
- 1965 gazette: the pounds tables were used, since the book starts on October 1, 1965. Every monthly and longer figure used was compared with the dollar table in the same book at £1 = $2 and agrees.
- 1981 gazette: the ticket table prints no starting date, so the year rests on the gazette's date, June 30, 1981.
- The starting date line of the 1973 book (July 1, 1973) was confirmed by the check on the whole cover page.
- Not every row of each table was taken; a few distances per table were picked.

## Looked at, nothing added
- Workmen's fares scale of 1927 (Hansard): already held in batch 023.
- East German weekly workers' ticket and West German monthly and weekly tickets: the values found are already held (batches 032, 118, 221). The other Mannheim yearbook pages tried have no season ticket prices, going by the page reader's summaries.
- Japanese fare laws of 1948, 1949, 1960 and 1969: no pass prices, going by the page reader's summaries. The 1948 law only sets limits.
- US rates bulletin of 1898 (archive.org): the text reader stopped before the passenger tables, so they were not seen.
- Other Hansard answers from 1920 to 1977 gave no usable ticket price.

## Skipped
- gazette.howison.co.nz and natlib.govt.nz (New Zealand season tickets): on the do-not-use list.
- The 1893 Grand Trunk commutation tariff on archive.org is a Canadiana copy, so it was not opened.

## Gaps
- Nothing for Germany, Austria, the Netherlands, Belgium, Scandinavia, India or Japan, nothing before 1874, and nothing between 1874 and 1939. No workmen's fares were added.

## Reuse terms (read December 29, 2026)
- 1874 booklet: the archive.org item record shows no rights or licence field, and the title page (second edition, 1875) and its back carry no copyright notice. Kept as out of copyright by age.
- Hansard: Open Parliament Licence v3.0, which allows commercial use. Credit line: "Contains Parliamentary information licensed under the Open Parliament Licence v3.0."
- Western Australian gazettes: the site says "Copyright in the material displayed on this website is owned by the State of Western Australia" and licenses most material under CC BY 4.0, but lists "Western Australian Government Gazette" as "not available under the CC licence". It prints no copying ban, permission condition, non-commercial or share-alike rule for the gazettes. The 1965 and 1973 issues are more than 50 years old (see batch 359). The 1981 issue is not, so its four rows (FARE-433-096 to 099) have no open licence behind them; they were kept because no ban is printed, as in batch 048.

## After the check
- All 99 records were compared with the cited pages; every amount, station, distance, class and period matches. No record was removed. Changes are in batch-433-check.csv.
- The 1981 passenger fare pages (24 to 29) print no starting date; the cover's July 1, 1981 is for goods rates only.
- `tools/build.py` must not be rerun for this batch from the old data file.

## After the check
- 99 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
