# Batch 508 decisions: United States yearly railway averages, 1899 to 1957

## Sources

- Historical Statistics of the United States, Colonial Times to 1957 (Census Bureau), chapter Q (the chapter letter is Q, not K), census.gov scan: printed page 430 (series Q 44-72), page 431 (Q 73-86), page 434 (Q 106-116), with explanatory text on page 425. Page 424 was read in batch 507 and is cited for the country name.
- Every figure was read on the page picture in the browser.

## Choices

- 126 records: 45 rates, 39 fares, 42 accounts. No wages.
- Years already held for all US railroads were left out. Years held only for the Class I railroads were left out too.
- Accounts use net operating income (series Q 112) as the net result, as batch 009 does. Net income (Q 113) is given in each summary.
- Freight and passenger income in the accounts rows come from pages 431 and 430 and are linked to those pages.
- 1916 is printed twice, for the year to June 30 and the year to December 31. Only the December year is used.
- Years to 1915 end on June 30, later ones on December 31, as the tables print.
- Averages per mile for 1891, 1892 and 1898 are on the pages read and were not taken.
- The accounts for 1890 to 1899 and 1901 to 1903 were read but not taken, to keep the batch to size.

## Warnings in the source

- Page 434: the figures include "intercorporate duplications", and before 1908 switching and terminal companies are included where applicable.
- Pages 430, 431 and 434: 1913 covers Class I and II railroads only.
- Page 424 (quoted in batch 507): years are "often only approximately comparable".

## Checks

- Operating expenses divided by operating revenue match the printed ratio in all 42 accounts rows.
- Freight income divided by ton-miles matches the printed average from 1913 on. 1911 and 1912 differ by up to .002 cents, and earlier years by up to .015 cents. Passenger averages match from 1914 on; 1913 differs by .001, 1911 and 1912 by up to .007, and earlier years by up to .03.
- 1909: the page prints 281,803 million ton-miles, which does not fit the printed income and average (.763 cents). The ton-miles figure is not used as a field; the printed average is kept.

## Skipped and gaps

- The 1908 average per passenger-mile is smudged on page 430 and was left out.
- Page 437 (Q 141-152) prints the number of employees and their total pay but no average pay. An average would be our own sum, so no wages rows were made.
- 1958 to 1969 was not researched: the token limit for the batch was reached. 1882 to 1889 is not in the tables read.
- No site refused access.

## After the check
- 126 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
