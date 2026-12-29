# Batch 049 - New Zealand, 1863-2018

- Main sources: the New Zealand Official Year-Books of 1893 and 1920 (the statistics office's own online transcription, not scans), and the government freight studies of 2008 and 2019.
- Nothing was found and read for 1921-2005, and nothing after 2017/18. No New Zealand dollar amounts were recorded: the two freight studies give tonnes, not money.
- Years printed as "1892–93" are kept as printed. The railways' financial year ended 31 March.
- The wage and price rows are district averages for 1892, not railway pay. The table's "Engine-drivers" are not stated to be railway men.
- The 1893 Year-book chapter gives the general fare per mile and the West Coast coal tonnage without a year, so those four rows have no year.
- Likely misreads left as they are: "41b. loaf" and "1,181521" (1893 transcription).

## Totals checked
- 1892-93 and the four rows from 1911 to 1920: income lines add up to the printed total.
- 1892-93: two tables in the same book differ by £1 (revenue 1,181,521 and 1,181,522; expenditure 732,141 and 732,142). 1889-90: revenue 1,095,570 and 1,095,569; miles 1,809 and 1,813.
- Freight study table E4: the ten 2006-07 lines add up to 13.61 million tonnes; the printed total is 13.59.

## Sites skipped
- Papers Past (National Library): the 1863 advertisement opened normally, then the site refused the browser with an "Access denied" page. It was left alone from then on, including its other addresses, so no parliamentary railway statements were used.
- library.victoria.ac.nz (Gazette archive) does not allow automated fetching and was not used.
- kiwirail.co.nz returned an error to the page fetcher. It was not tried in the browser.
- The Year-Books of 1935 and 1965 were too large for the browser to read.

## Removed at checking (28 records)
- 23 rates and fares from the 1876 Otago Provincial Gazette and the 1896 New Zealand Gazette: the scans were read on a site that says it takes them from the Victoria University Library archive, which bars automated fetching. A copy is not a way round that, so they were removed.
- 5 rates and fares of 1863 from a newspaper advertisement on Papers Past: the site refused the browser before the check, so they could not be checked.
- Game notes for the 1860s and 1870s went with them.

## Weaker sourcing
- The 1893 and 1920 Year-Book figures were read and checked in the statistics office's online transcription, which has no page scans.
- `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes and the removals.

## Moved to batch 401 (28 December 2026)
- 5 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
