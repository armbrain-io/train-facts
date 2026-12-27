# Batch 338 - Africa, 1880 to 1975: railway pay by job

## Sources used (read in the browser)
- UK Parliament written answers: Nyasaland 1946, East Africa 1958, Kenya 1930.
- South African House of Assembly debates on hansards.org.za (typed copies, not scans): 11 March 1914, 20 March 1968, 10 March 1969.

## Choices
- Nyasaland's special grade ("over 80s") is not a row, because it is only a lower limit. The summaries mention it.
- The 1930 answer on the Kavirondo line quotes an undated report, so the year is empty.
- In the 1914 debate the strikers' earnings are for "October" with no year printed, so the year is empty.
- British and Australian rates in the 1914 debate were left out: not Africa. The minister's "average" and "highest" are his own words.
- The 1969 table gives average wages with no time unit, so per_unit is empty. Two rows are printed with a dot (R2.517 and R2.586). They are read as thousands, like the four rows above them.
- That table prints years as "1960-’61"; they are stored as 1960-61, so the script year check was switched off for those six rows and the years were compared by hand.
- East African scales are kept in the printed form: 656 x 28-740 means £656 rising by £28 steps to £740.
- The pound and shilling are recorded as printed, because the pages do not say whose pound it is.

## Mismatches
- 1968, senior driver's assistant: R155 plus R23.85 is R178.85, but the page prints a total of R187.85. The two parts are kept and the summary says so.
- 1958, driver Grade VI: £466 to £529 in steps of £14 does not divide evenly. Kept as printed.

## Looked at and not used
- Sierra Leone annual reports for 1935, 1936 and 1937 (archive.org): the railway pay table of 1933 and 1934 is not in their wages chapters. They hold only town pay and rice prices, so they are in the leads.
- Guinea official journals (ten issues checked with the page finder, partly cut short): no railway basic pay table found; one holds duty supplements that batch 246 already used. One issue of 1914 did not load.
- Eight other UK Parliament answers on African railways: no pay amounts by job.

## Skipped sites
- New Zealand archive side copies and brema.suub.uni-bremen.de: earlier batches met bot checks there, so not opened.
- publikationen.ub.uni-frankfurt.de (a German colonial railways book): an earlier batch was refused there. The page finder did fetch it once in this batch before that note was read. Nothing from it was used.

## Gaps
- Nothing before 1913, nothing from French or Portuguese colonies, no fares and no everyday prices.
- Short of the 80 aimed for: most sources tried held no railway pay by job.

## After the check
- 48 records kept, none removed. hansards.org.za states no licence; speeches in Parliament carry no copyright under South African law, so the rows are kept. `tools/build.py` must not be rerun for this batch from the old data file.
