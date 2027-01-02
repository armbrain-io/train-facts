# Batch 274 - Sind, Punjab, East Bengal and Pakistan, 1882 to 2025

## Sources used
- British government report on railways in India for 1882-83, scanned on archive.org (item india.history.resource.109262). Title page: Report to the Secretary of State for India in Council on Railways in India, for the year 1882-83, London 1883 (scan page n148; the scan binds several yearly reports). Used: fares and goods rates on 1 January 1883 (printed pp. 60-61), traffic and money for 1882 (pp. 62-67), cargo for 1882 (pp. 74-76). The document describes itself as covering all Indian railways, so the country is India.
- Pakistan Railways Year Book 2024-2025 (pakrail.gov.pk), printed pp. 124, 152, 154 and 155. The site prints "All Rights Reserved" but no rule against using figures was found on its terms page.
- Pakistan Railways passenger fare table of 20 April 2025 (pakrail.gov.pk), page 1 of 13 for fares and page 13 (instructions) for the money name.

## Choices
- Split years are written as the year book prints them. The five-year averages are the railway's own, not worked out here.
- 1882 passenger money is the coaching total, which includes other coaching traffic. Passenger numbers and tons were checked by adding classes and kinds of traffic.
- The 2025 fare page prints no money name, but the instructions on page 13 give fares in Rs., so the currency is rupees. The distance is a band, 196 to 200 km.
- The 1883 goods rates do not say published, paid or average, so rate_kind is empty. The kind of ton is not stated.
- The expenses page of the year book has no year labels; rows were matched by order with the page before it. The check added the six expense columns across both pages for every row used: each sum gives the printed total (to 0.002 million), so the match holds. The money unit (million) is printed only there. The last two years use commas where a decimal point is meant in some columns.

## Mismatches and figures left out
- 2023-24 earnings: the four columns add to 89,017.907 million, the printed total is 88,792.473 million. The printed total is kept and the gap is in the summary.
- 1965-70 and 2015-20 average charge per passenger-kilometer do not agree with the average revenue and distance beside them, so they were not used. The 1970s and 1980s averages were left out because batch 140 has single years.
- 1882: the Sind, Punjab and Delhi lowest class shows two fares (2.50 and 2.25 pies) with no words to tell them apart, so neither was used. The Indus Valley total tonnage is damaged. Eastern Bengal coal money differs between two tables (Rs 1,03,061 on p. 75, about Rs 1,06,712 on p. 64), so it was not used.

- 1990-95 and 2005-10: passenger earnings divided by passenger-kilometers do not give the printed average charge (about 22.8 against 15.55 paisa, and about 53.4 against 44.51). Figures kept as printed, with the gap in the summaries.
- 2024-25 fuel: the text gives the repairs figure for fuel; the table figure is used.

## Skipped
- digi.econbiz.de (Royal Commission on Labour in India): bot check shown to the page fetcher; not opened.
- pbs.gov.pk yearbook tables: batch 140 found these pages missing in the browser; not used.
- en.banglapedia.org: page says all rights reserved; not used.
- Newspaper fare stories (Dawn, Tribune, bdnews24 and others): not opened, terms not checked.

## Check
- All 93 records compared with the pages; no number changed and no record removed. Changes are in batch-274-check.csv. The site's terms page covers tickets and refunds only and sets no rule on reproduction; the footer says All Rights Reserved.

## Gaps
- No pay by job was found. No Bangladesh, Nepal or Afghanistan rows; earlier batches 070, 140, 142 and 243 cover them. Reading stopped at the usage limit.

## After the check
- 93 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.

- Batch 631 added the 1882 goods tonnage (817,748 tons) to ACCT-274-004 from the Statistical Abstract for British India.
