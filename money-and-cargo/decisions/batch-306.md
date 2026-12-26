# Batch 306 - second recheck of batch 014 (American Civil War, Union states, 1861-1865)

## What was compared

- All 99 records of batch 014 were compared again with the page scans they cite. No record was left out and none was removed. No printed amount, quantity or year in the records was wrong.
- No other batch holds the same railroad, year and item. Batches 151, 273 and 304 have nearby rows for other jobs, companies or years.
- The three game notes match the records they list.

## What changed

- 49 records changed: 13 in the record files and the rest only in the supporting quotes. Every change is in batch-306-check.csv and batch-014-check.csv.
- Quotes that were only headings, or named only one of two railroads, now show the class, fuel, tax or names. Years for two Pennsylvania returns now rest on the oath, not on an accident date.
- Two fuel items no longer say "locomotive", because their pages do not.
- Conditions added to summaries: the Delaware, Lackawanna and Western's return is partly estimated; the Pennsylvania's expense total covers the lines it operates; the Philadelphia and Erie warned against comparing it with finished roads; Lehigh Valley coal receipts include a line added in August 1864; Pennsylvania engines also burned more fuel in 1865.

## Totals that do not match

- Lehigh Valley coal for 1863: the lines add up to one ton more than the printed total.
- Amherst line, 1863: miscellaneous expenses add up to 0.02 more than printed.
- Rail letter of February 1864: 11,864 tons at 145 dollars is 1,720,280, not the printed 1,719,250.
- Pennsylvania Railroad 1865: the 40.00 difference was already noted in batch 014.
- All other totals that were added up agree.

## Limits

- `tools/build.py` was not run for batch 014 or 306. The batch 306 record files hold only headers.
- The country quotes in batch 014 are often table headings that do not name the country; they were left as they are.
