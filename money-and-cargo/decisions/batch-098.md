# Batch 098 - Britain, 1830 to 1990, from unused leads

## Choices
- Seven sources carry the batch: the Annual Abstract of Statistics for 1937 to 1947, The Railways of England (1889), a train drivers' union history (1921) and four Hansard pages (1925, 1962, 1976, 1985). Title pages were opened for the three books.
- Two of these sources were used before (The Railways of England in batch 021, the 1925 Hansard page in batch 023). Only other pages or other rows were taken.
- Pay outside the railways and farm prices are filed under costs as "everyday price", as earlier batches did.
- 1962 Hansard page: the 1914 and 1920 driver rows were not used, because batch 023 already holds drivers for those years from another answer. That answer gives 45s to 50s for July 1914 and 84s to 102s for June 1920; this one gives 40s 6d for July 1914 and 88s to 106s for 31 December 1920.
- 1889 book: undated figures have an empty year. "Last year" and "last summer" are quoted, not turned into 1888.
- Extra costs of fog have no fitting kind in the list, so their kind is "other: fog working".
- Season-ticket fare for April 1976 and the scale on scan page 117 of the union history were not used: the first was a forecast, the second a demand.
- The 1985 wage slips and the 1976 pay figure are claims made in debate, and the summaries say so.
- "_words" is set only on rows with a number printed in words (sixty hours, eightpence, twopence, one pound) or a range with a money sign in between.

## Sums checked
- Abstract table 219: merchandise, minerals and coal were added for every year from 1937 to 1947. All match the printed total except 1938 (265.8 against 265.7 million tons). The book says rounding can cause such small gaps.

## Sites skipped
- None refused the browser. The page fetcher returned a server error, not a refusal, for all three archive.org page images tried, one from each book (union history n198, abstract n200, The Railways of England n355), on 24 December 2026, although it read all three items' information pages and the browser showed every page. A checker may need the browser for the scans.

## Gaps
- Nothing before 1874. No accounts rows. Rates cover the 1880s only.

## Independent check
- All 94 records were reopened at their source and kept; no number changed. Changes to summaries, quotes and game notes are in batch-098-check.csv.
- Table 219 was added up again for 1937 to 1947: only 1938 differs, by 0.1 million tons.
- The page fetcher gave the same server error on one archive.org page image on 24 December 2026, not a refusal; the scans were read in the browser. None carries a Google or HathiTrust mark on the pages read.
- The driver pay conflict with batch 023 is now also in the summary of WAGE-098-005.

## After the check
- 94 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
