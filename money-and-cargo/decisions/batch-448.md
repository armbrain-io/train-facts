# Batch 448: Middle East and South Asia railway accounts

108 account rows: India 65, Pakistan 43. No row for the other ten countries; the work stopped at the reading budget.

## Sources used and their terms
- data.gov.in, two tables by the statistics ministry. The site prints that published datasets are licensed under the Government Open Data License - India.
- Pakistan Economic Survey, chapter 13 tables (finance.gov.pk), pages 2 and 3 of the file. The site prints only a copyright line; no rule on reuse was found on its home page or in the file as read.

## Choices
- Years are kept as printed (2009-10). No year-end date is filled because none is printed.
- India zones: the site's preview shows 10 of 37 rows, so only nine zones and the broad-gauge total are here. The rows cover broad-gauge lines only. The rest needs a file download and was left.
- India money: the pages print a backtick where the rupee sign would stand, so the currency field says "` (as printed), millions". Read as rupees, the 2000-01 row (goods 230,454 million) matches batch 169 (23,045.4 crore rupees).
- In the all-India preview the heading row is shifted by one column. The order was taken from the page's own list of fields (year, passengers, passenger earnings, tonnes, goods earnings) and checked on the 2000-01 row against batch 169.
- The all-India table was seen for 2000-01 to 2009-10. Years already in batch 169 were not repeated. Tonnes there include goods that paid nothing, so they differ from batch 169.
- Zone tonnes: the nine zones add up to more than the printed broad-gauge total in all six years. A note on a related table in the same catalog says travellers and loads are counted again on each railway they cross.
- Pakistan: for 11 years batch 140 holds passengers and tonnes, and for 1979-80 and 1984-85 batch 096 does. Those 13 rows add total earnings (and line length for the 11) only.
- Batch 274 holds five-year averages for Pakistan. Its 1990-95 average (8,584.177 million) is not the same as the average of this table's five years (8,464.2 million). Both stay.

## Skipped
- indiabudget.gov.in (Economic Survey of India): one table was opened, then the site's policy page was read. It says the contents may not be reproduced without permission of the Ministry of Finance, so nothing from it is used. Earlier batches cite this site; that needs a decision.
- mospi.gov.in: no reuse terms found for the Statistical Abstract; a 2015 disc from the same ministry bars commercial use. Not used.
- rbidocs.rbi.org.in: shows a human check. Left alone.
- Turkey's transport ministry booklet 2003-2020: "cannot be reproduced without permission". Not used.
- pbs.gov.pk, tcdd.gov.tr, indianrailways.gov.in: not opened; earlier batches found them missing or timing out.

- indiabudget.gov.in (Economic Survey): "may not be reproduced ... without due permission". 173 rows of batches 045, 099, 169 and 180 stay, listed in `reuse-terms.csv`; new work does not use the site.

## After the check
- 108 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
