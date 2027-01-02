# Batch 507 decisions: United States freight by commodity, 1921 to 1969

## Sources

- Historical Statistics of the United States, Colonial Times to 1957 (Census Bureau), chapter Q, printed page 431 (series Q 73-86), with the explanatory text on pages 424 and 425. Census.gov scan.
- Statistical Abstract of the United States, 1970, table 866, printed page 557. Census.gov scan, already used in batch 012.
- Every figure was read on the page picture in the browser.

## Choices

- 129 records, all shipments: 108 rows of tons by commodity group for 18 years between 1921 and 1957, and 21 rows of cars loaded for 1960 and 1965 to 1969. No rates, fares, wages, costs or accounts.
- Years were picked to fill gaps. 1932, 1937, 1944, 1947, 1950 and 1954 were left out because earlier batches already hold some of their rows; 1924, 1927, 1928, 1930, 1938 to 1943, 1945, 1952 and 1955 are on the same page and were not taken, to keep the batch to size.
- Yearly totals from page 431 are not rows; they were used only to check the sums.
- From table 866, coal, grain, motor vehicles and chemicals for 1969, and trailers for 1955, 1960, 1965 and 1969, are already in batch 012 and are not repeated. "All other carloads" (3,686) is left out because it names no cargo.
- "Highway trailers on rail cars" is our wording for the column "Cars loaded with highway trailers".
- Tons (to 1957) and cars loaded (from 1960) are different measures and must not be compared.

## Warnings in the source

- Page 424: "No attempt has been made to adjust the figures for the effect of changes in methods of accounting and reporting", so years are "often only approximately comparable".
- Page 424: from 1956 the income needed to count as Class I rose from $1,000,000 to $3,000,000.
- Footnote 1 on page 431: manufactures and miscellaneous "Includes forwarder traffic beginning 1939".
- Footnote 3 (unassigned carload tonnage) covers 1911 to 1916 and 1919 only, none of them used here. The mark is also printed beside 1920, which is not used.

## Totals

- In all 18 years the five carload groups add up exactly to the printed carload total, and that total plus less than carload gives the printed grand total.
- Products of agriculture is printed 111,787 in both 1922 and 1926. Both years add up, so both are kept.
- Table 866: the 1969 groups add up to 28,293 thousand cars against a printed 28,292.

## Skipped and gaps

- No site refused access. No 1960s tons by commodity were found in the pages read.

## After the check
- 129 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
