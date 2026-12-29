# Batch 112: Egypt and Sudan, thin decades since 1890

## Sources used
- World Bank appraisal of the Egyptian Railways (November 10, 1971): freight by cargo, income per ton-km and passenger-km, staff cost, accounts 1964/65 to 1969/70.
- World Bank completion report, Sudan Third Railway Project (June 30, 1983): traffic 1971-1980, accounts 1973-1978, fuel prices.
- World Bank transport annex on the Sudan, Report AE-27: tons by cargo, average of 1969-1971. The cover carries the old "restricted" notice and a "Public Disclosure Authorized" stamp, so it is treated as published.
- Statistical handbook of Middle Eastern countries (second edition, 1945): Egyptian railway accounts 1930/31 to 1943/44, Cairo prices, industrial wages.
- Travel guidebook on Egypt and the Sudan (1914): fares on lines that batch 059 did not take. Fares are undated, so year is empty.
- British report on the economic situation of Egypt (April 1922): sugar price and cotton tax.

## Choices
- Split financial years are kept as printed (1966/67). The Sudan accounts are for years ended June 30. The Egyptian report prints its fiscal year as July 1 - June 30.
- Average income per ton-km and per passenger-km is entered as "average", not as a published rate or ticket price.
- Several guidebook fares list two or three prices without naming classes. They are kept in one row as printed, with class empty.
- "P. O. L." is kept as printed because the page does not explain it.
- Egyptian staff rows are average cost per employee, not take-home pay.
- The Sudan forecast ("Appraisal") columns and the 1975 estimates were left out. The chrome ore figure is marked as an estimate and was left out.
- Sudan 1980 traffic runs only to March 31 and was left out.
- Wage rows use July 1943; January 1943 is in the summary.
- Ocean freight for cotton and cigarette-making costs in the 1922 report were left out: not railway or everyday prices.

## Totals checked
- Egypt freight by cargo 1966/67: tons, ton-km and income all add up to the printed totals. Each average was checked by division, within 0.02 milliemes.
- Egypt passenger table: columns used add up. Main lines 1969/70 is printed as 2.81 but income divided by passenger-km gives 2.73, so that column was not used for fares.
- Egypt 1964/65 costs add up to 27.2, printed 27.1. Net operating revenue 1965/66 is printed 10.8 where 39.4 less 28.7 is 10.7 (year not used).
- Egypt freight income 1968/69 differs between two tables (14,348 thousand and 14.8 million). That year was not used in accounts.
- Egypt staff cost 1968/69: 18.3 million over 74,573 staff gives 245.4, printed 243.3 (year not used).
- Egyptian State Railways 1939/40: parts add up to 5,464, printed 5,465. 1941/42: parts add up to 9,253, printed 9,743. Both kept as printed and noted.
- Private railways 1938/39: last digit of passengers is not readable, so the year was not used. The other private-railway columns add up.
- Sudan accounts 1973, 1975, 1976, 1978: income and net result add up. Sudan cargo table: all three 1969-1971 direction columns add up.

## Skipped or not useful
- No site refused the browser. One archive.org page timed out once and loaded on the second try. One archive.org search address failed and one metadata fetch was limited; neither was needed.
- Cotton reports on Egypt and the Sudan (archive.org CAT10679198002): the word freight is not found and wages appears once with no figure.
- 1932 Arabic report on work and workers in Egypt: wages for gin workers and farm hands, but its machine text is too poor to trust and the scan was not read. In leads.
- The Annuaire statistique de l'Egypte and Sudan railway annual reports were not found in open full view.

## Gaps
- No railway rate book, and nothing for 1890-1913, for the Sudan between the wars, or for either country after 1980.

## Independent check
- Every source page was reopened and every figure compared; no figure was wrong and no record was removed. Changes are in batch-112-check.csv.
- The Sudan transport annex says its tons are short tons of 2,000 lbs. unless otherwise stated, so the pipeline rail charge (RATE-112-014) is per short ton. Its cargo table is headed metric tons and is unchanged.
- The Cairo - Luxor fares "£ E 2.6, £ E 1.3, 51½ pias." may mean 206, 103 and 51½ piastres; the printed form is kept.
- The Sudan completion report's yearly tons (accounts 1973-1978) include service traffic, as its traffic table shows.

## After the check
- 108 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 6 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
