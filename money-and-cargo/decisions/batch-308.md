# Batch 308 decisions: New Zealand railway pay, 1914 to 1932

Pages were read on December 26, 2026. The source is the national statistics agency's typed text of the 1933 Year-Book, not a scan.

## Source and terms

- New Zealand Official Year-Book 1933, section "Average rates of wages". The agency's copyright page says its content is under the Creative Commons Attribution 4.0 licence unless otherwise specified. Credit line: this work includes Stats NZ's data which are licensed by Stats NZ for reuse under the Creative Commons Attribution 4.0 International licence.

## Choices

- The figures are the Year-Book's own unweighted averages of rates in the four principal districts, at March 31 of each year. Most are minimum award rates for adults. Two groups are not: the page says railway and farm workers had no awards, so their figures are ruling rates (from the Railways Department and the Labour Department). The summaries say so.
- The table lists engine-drivers, firemen and guards under "Railways" and names no railway, so the railroad field is empty.
- Shillings and pence stand in separate columns (112 4 is entered as 112s 4d). Because of that `_words` is set on every row, and the data file checks instead that each row has twelve figures and takes the pair under the right year.
- The star on the three 1932 railway figures points to a note: a further cut of 10 per cent from April 1, 1932. It is in the summaries.
- Pay in other jobs (trams, coal mines, bakers, farms, ships) is under costs as "everyday price", for 1914, 1928, 1930 and 1932.

## Left out

- Firemen, 1914: the page prints "CO" inside the job name and "0" in the column, a typing slip on the site.
- Miners on day wages: 1931 is printed 100 10 between 106 10 and 95 2, which looks like a slip.
- Rows with run-together fractions, such as tram conductors in 1914.

## Sites skipped

- legislation.govt.nz: its copyright page answered the page fetcher with a client error, so its terms could not be checked. The Government Railways Amendment Act 1912 had already opened in the browser before that. None of its rows were used. Batches 160, 172 and 191 hold rows from this site.
- gazette.howison.co.nz and natlib.govt.nz came up in a search and were not opened, because they were refused before.

## Gaps

- No fares: the 1920 and 1945 Year-Books were searched for "fares" and showed totals, not ticket prices (the 1945 search listed 14 of 16 hits). No pay was found for 1863 to 1913 or 1933 to 1975.
- The 1927 and 1939 Year-Books opened but the browser could not read them.

## After the check
- 49 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
- legislation.govt.nz: New Zealand Acts carry no copyright (section 27 of the Copyright Act 1994, confirmed on the Intellectual Property Office page https://iponz.govt.nz/get-ip/copyright/crown-copyright), so rows from Acts may be used. The 1912 Government Railways Amendment Act pay schedule is still to be taken.
