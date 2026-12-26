# Batch 271 decisions: Britain and Northern Ireland, 1920 to 2026, railway pay and fares

## Choices
- Pay table of 1966 (engine drivers and porters, 1948 to 1965): one row per job and year. Where pay changed twice in a year the later rate is the row and the earlier one is in the summary. The 1948 porter row uses the January line (91s 6d, unchanged in February).
- The 1950 line was not used because batch 024 already has both jobs for 1950 (same figures).
- Amounts are kept as printed in shillings and pence (124s 0d); the table prints them in two columns, so a small wrapper (w271.py, outside the repo) reads the two columns together.
- Hours worked are filled only for 1960 (44) and 1962 to 1965 (42), the years the note about hours clearly covers. The cut to 40 hours came on February 28, 1966.
- Conflict kept in the summary of WAGE-271-010: this table gives drivers 234s to 260s from January 1960 with no change until April 1962. The 1962 answer used in WAGE-024-003 prints 220s to 260s for the end of 1961.
- Doncaster to London fares: only the "Cash" columns were used. The "1994 prices" columns are adjusted for inflation and were left out.
- The off-peak table does not say which month its fares belong to; only the ordinary fares are stated to be for January.
- The 1984 off-peak line was not used: it prints three fares starting under the 17-day column, which was withdrawn in May 1983, so the figures look one column out of place.
- Dublin to Lisburn 2026: seven fares were recorded, then removed by the checker. The Irish Rail website's terms of use prohibit reproducing or republishing its content without prior written authorisation. The lead to that page was removed too.
- No railway is named in the three Hansard answers beside the figures, so that field is empty.

## Sums checked
- Every rise in the 1966 table was added to the rate before it. All agree with the next rate, for the low and high driver rate and for porters.

## Sites skipped
- www.london.gov.uk (Mayor's answers on Tube pay): the page fetcher got a client error. Not opened any other way.
- www.orr.gov.uk (rail employment cost reports): refused in batch 077, not tried.
- www.scotrail.co.uk executive pay page: only pay of directors; not used.
- tfw.wales pay answers are Word files the page fetcher could not read; left as leads.

## Looked at through the page fetcher, no usable figures
- Hansard: April 28, 1952; November 7, 1947; February 3, 1955; April 23, 1951; June 29, 1987 (index only); January 21, 1993 (index numbers); July 2, 1982; November 28, 1974. The long debates were read only in part.
- Northern Ireland Assembly answers of December 14, 2001 and February 29, 2008 (the second only in part).

## Gaps
- No pay for 1920 to 1947 and none after 1965. No fares in Northern Ireland and none after 1994. No first class fare before 1975.
- Pay covers two jobs only.

## After the check
- 81 records kept, 7 removed. `tools/build.py` must not be rerun for this batch from the old data file.
