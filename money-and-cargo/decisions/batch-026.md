# Batch 026 - Ireland, north and south, 1900 to today

- 96 records. Sources: House of Commons debate of 23 February 1904 (rates), Board of Trade Railway Returns for 1912 (page images), Abstract of Labour Statistics to 1906 (page images), UK Annual Abstract with 1938 to 1949 figures (page images), a 1993 Irish parliament committee report on Iarnród Éireann, a 2000 letter from Translink to a House of Commons committee, the Iarnród Éireann report for 2025 and its Dublin to Cork fares page (checked 23 December 2026).
- Money: British pounds, shillings and pence to 1912; Irish pounds for 1987 to 1992; British pounds for Northern Ireland; euro from 2024.
- The 1904 rates were read out in debate, so they carry the year of the debate. Rates quoted by the minister and claims made by a member are told apart in each summary. The minister does not date the cuts themselves. Rates to English and Scottish towns include the sea crossing. The transcript has letter l for the figure 1 in places ("l1s."); such amounts were not used as main values, except that the old maize rate is explained in the summary as 11s 6d.
- Railway names in the 1904 rows are kept as printed ("Midland Company", "Great Northern Company", "Great Southern Company").
- Railway wages are the average over seven Irish companies for one December week. 1900, 1902, 1904 and 1905 were left out because the small fractions are hard to read. Farm pay is for 1902 (footnote on page 68 of the book).
- Northern Ireland 1938 to 1949: the source covers the Great Northern Railway (Ireland) on both sides of the border plus the Ulster Transport Authority, not Northern Ireland alone.
- NI Railways split years are filed under the ending year (1992-93 is 1993).
- Iarnród Éireann 1993 figures were not used: the committee page is titled 8 April 1993, so they cannot be a finished year.
- Iarnród Éireann 2025 revenue is "revenue from operations". It leaves out 424.1 million euro of contract income for passenger trains.
- The fares page prints no date. The rows carry 2026 because that is when it was read.

## Totals checked
- 1912: for all eleven larger companies, passenger, goods and other receipts add up to the printed total, receipts less working costs equal the printed net, and passengers by class add up for the companies used (Listowel included). The five light railways also subtract correctly. Goods receipts in the shipment rows add up.
- 1912 cost lines: Donegal, Great Northern and Great Southern and Western all add up exactly to their printed totals (checked again on enlarged scans; an earlier note of a 40 pound gap for the Great Southern and Western was a misreading: 5,357 and 3,358 are the small columns).
- Iarnród Éireann 1987 to 1992: revenue parts and the operating deficit agree with the printed totals.
- Iarnród Éireann freight weight: Table A3.5 gives 3,312 and 3,333 thousand tonnes for 1991 and 1992, Table A3.6 gives 3,333 and 3,329. The weight is left empty for those two years. Petrol and oil for 1990 also differs (42,000 and 45,000 tonnes) and was not used.
- 1912 periods: Cavan and Leitrim is for the year to 31 October 1912. For West Clare the book gives 14 months to 31 December 1912 on page 64 and the year to 31 October 1912 on page 84; the year end is left empty.
- Donegal minerals tonnage corrected to 22,288, which fits the printed total on page 64.

## Sites skipped
- www.oireachtas.ie debates: the page asked for a human check, so it was left alone and nothing from it is used, although page summaries had been looked at earlier to choose pages. The 1993 committee report is on a separate site, archive.oireachtas.ie, which opened normally with no check.
- opac.oireachtas.ie (Statistical Abstracts of Ireland and the 1957 transport inquiry): the library catalogue is offline since at least 27 November 2026. A stored copy came up through the page fetcher; it was not used.
- www.tara.tcd.ie: timed out twice.

## Gaps
- Nothing for the 1920s, 1950s, 1960s and 1970s, and no records for 1913 to 1937. The offline Statistical Abstracts would fill much of this.
- No railway pay by job, no turf or porter freight rates, no beet rates, and no wages after 1906.

## After the check
- All 96 records kept; 45 changed, one tonnage digit corrected. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.

## Later: Irish Rail site
- The six rows taken from irishrail.ie and the Ireland 2020s game note were removed: the site's terms of use forbid republication without written permission. Do not use irishrail.ie again.

## Moved to batch 401 (28 December 2026)
- 4 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
