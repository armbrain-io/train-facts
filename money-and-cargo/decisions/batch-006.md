# Batch 006 - United States, 1880-1889, outside Texas

- Sources read as scans: BLS bulletin 604 (pay by state), the Commercial and Financial Chronicle of April 13 and June 15, 1889 (Norfolk & Western, Shenandoah Valley, Rock Island), the 1898 USDA rate bulletin (1880s rows only; batch 001 took the 1890s), and The Pacific Tourist, 1881 edition.
- Pay is an average by state for all employers reporting; no railroad is named. Average recorded, low and high in the summary. Rows with footnotes not on the page read, or with sex not reported, were left out. Farm laborers are included for comparison.
- Table quotes join the printed year heading, state and row across columns; spacing dots are dropped.
- Rock Island "1888-9" is recorded as 1889, because its year ended March 31, 1889. The figures cover lines east of the Missouri only. The report says neither which ton is meant.
- Rock Island commodity rates come from the Chronicle's reading of the freight schedule for December 1, 1888. Only corn has a printed route; the other four have none recorded. Fractions printed as 13½ and 27½ are recorded as 13.5 and 27.5.
- Clearfield coal rates change from net to gross tons after 1886 (footnote), so the unit differs by year.
- Pacific Tourist prices are undated, so the year is empty. Ranges are recorded at the low end with the range in the summary. Excess baggage is filed under fares.

## Totals checked

- Norfolk & Western 1881-1888: gross less expenses equals net in all eight years. Freight, passenger and other earnings add to the total for 1885-1888.
- Mineral tonnage adds up for 1882, 1885 and 1888 (reading manganese 1888 as 563, which is blurred and not recorded).
- Passengers: local plus through equals the total in 1881-1886 and 1888. For 1887 the parts as read give 558,948 against a printed 558,951; one digit is blurred. The total is recorded.
- Maintenance of equipment 1885 and 1888 has a blurred digit in each; 138,838 and 297,198 were settled by the column total. The 1885 general expense figure was also blurred, so that year's check is partial.
- The Norfolk & Western passenger rate includes mail and express, and the ton-mile rate includes miscellaneous earnings (checked for 1885 and 1888). The 1887 freight tonnage was left empty because the scan is unclear.

## Not found or skipped

- WebFetch failed on two Chronicle PDFs (January 28 and May 26, 1888) and on the Pacific Tourist PDF; the last opened in the browser.
- The Iowa commissioners' reports were located but not opened (an earlier batch found the site refuses the browser). HathiTrust was not tried for the same reason.
- Not opened: ICC first annual statistics, Aldrich report, Weeks' report, Massachusetts and Kansas commissioners, and the Santa Fe, Northern Pacific, Burlington and Louisville & Nashville reports.
- Missing: fuel, water, rail and tie prices; bread and other food prices; dated everyday prices; fares between named towns; conductors', trackmen's and station pay; cotton, tobacco and ore tonnage; seasonal figures and shocks; start and end points for shipments.

`tools/build.py` must not be rerun for this batch once it has been checked.

## Second check

- Every source page was reopened. No amount, year or name needed correcting and no record was removed; the changes are in batch-006-check.csv.
- Equipment upkeep: 138,838 (1885) and 297,198 (1888) are the only readings that fit the printed totals 1,649,291 and 3,001,927.
- 1887 passengers: the through figure can be read 23,354, which with 535,597 gives the printed 558,951. There is then no gap of 3.
- 1887 freight tons were left empty, but the company table shows 1,829,516 local plus 379,172 through, which equals its total of 2,208,688. It could be added.
- Rock Island coal: the article's text prints 1,117,774 and the table appears to print 1,111,774. The grand total includes unlisted items, so it cannot settle it.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Third check (current rules)

- Every source page was reopened and every amount, year and name matched. No record was removed.
- Country quotes now name the United States. Quotes for job, railroad, kind and hotel item now show the value.
- rate_kind was emptied for the Rock Island freight schedule and the Norfolk & Western ton-mile rates, because the pages do not say published, paid or average.
- Rock Island coal: the table's 1,111,774 is legible and conflicts with the text's 1,117,774. Both are kept as facts.
- Norfolk & Western 1887 freight tonnage was added (2,208,688, equal to local plus through). Its 1888 length of 594 miles is the year-end figure; the average operated was 542.
- Mineral tonnage for 1888 adds to the printed 1,960,415 when "other minerals" is read as 38,892.
- The Pacific Tourist's title page is dated 1881 but the book also carries an 1879 copyright, so its undated prices may be older.
- Game notes now list only the rows that support them.

## Moved to batch 401 (28 December 2026)
- 5 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
