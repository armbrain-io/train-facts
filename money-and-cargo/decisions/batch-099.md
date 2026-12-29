# Batch 099 - India, best unused leads, 1850s to 2022

## Choices

- Main sources: Royal Commission on Labour in India, Evidence, volume VIII part 1, Railways (1930); The Railways of India (1868); Statistical Abstract India 1978; railway statements in the Indian budgets of 2017-18, 2019-20 and 2023-24.
- Where the scans come from: the 1930 volume is a Digital Library of India scan. The 1868 book and the 1978 abstract carry the Central Secretariat Library, Government of India mark or item name. No page used has a Google or HathiTrust mark.
- Title pages opened: 1930 volume (scan page 3) and 1868 book (scan page 2; the left edge is torn, so the first letter of "Railways" is missing). For the 1978 abstract the dated preface was opened (scan page 2); it says the issue relates to 1978.
- The page fetcher was used on the archive.org records and on each budget file. The scanned pages were read in the browser. The single page images were not tried in the fetcher in this batch.
- Money: rupees, annas and pies up to the 1920s (10/8 means 10 rupees 8 annas), rupees in millions for 1955 to 1976, crores (10 million) for the recent budgets. The 1868 book prints British pounds, shillings and pence. Indian comma grouping is kept.
- The 1868 wage table gives no year, only "before" and "after the Railway era". Year is empty. Shillings and pence are printed there as bare columns, so three rows write out "s" and "d" and use the "_words" switch.
- "_words" is also set on two loss rows, where the minus sign is printed another way or the text says "net loss".
- Average cost of staff is cost to the railway, not take-home pay. Railway names are printed as initials in the tables; the full names are quoted from the workshop pay table on scan page 264 of the same volume.
- Pay on the Bengal-Nagpur Railway: the table does not say per month, so per_unit is empty.
- Years such as 1913-14 are kept as printed and the year end is left empty.
- The 1920s state-owned railway accounts: from April 1924 working expenses include full depreciation, and staff cost comes from a different set of reports (printed pages 126 and 127).
- Budget figures use only the "Actuals" or "Achievement" columns. Batch 045 already has 2024-25.

## Sums checked

- South Indian Railway and lowest paid labour: each average was checked by dividing cost by number. Pointsmen 1928-29, drivers 1913-14 and foremen 1920-21 are cut down, not rounded up, in the source.
- State-owned railways: receipts less expenses less interest gives the printed net result for nine of the ten years. 1923-24 does not (6,15,31,000 worked out, 6,47,31,000 printed), so that year was left out.
- Government railways: 1955-56, 1973-74 and 1975-76 add up to within 0.1. 1972-73 does not: the lines give net revenue of 1,646.3 against 1,644.3 printed, and a surplus of 29.2 against 29.9 printed. The row says so. 1974-75 was left out because digits are unclear.
- For 1973-74 two deficits are printed, so the net result is empty and both are in the summary.
- Iron from England: the rows for 1860 to 1867 add up. The 1850s rows are known to be incomplete (note under the table), so none were used.
- Budget: receipts and ordinary working expenses add up for 2015-16 and 2017-18. The 2021-22 cargo lines add up to 1,415.87 million tonnes.

## Sites skipped

- rbidocs.rbi.org.in: the page fetcher got a bot check. Not opened.
- indianrailways.gov.in: the browser timed out. The fetcher could read the file, but its numbers were not used because they could not be seen on the page.
- cag.gov.in: the report forwards to another host; not followed.
- The two archive.org copies of the 1930 evidence have no working text search, so only part of the volume was read.

## Gaps

- No railway pay found for the 1960s to 2010s; factory pay is given as a yardstick for 1961 to 1975.
- No new passenger fares, and no rail freight rates; the two rate rows are sea freight on railway goods.
- Nothing for the 1930s to 1940s or the 1980s to 2000s.

## Independent check

- All 85 records were reopened on their source pages and kept. No printed figure changed; see batch-099-check.csv for the notes added.
- South Indian Railway pay: the table has no money sign. Rupees comes from the table just before it in the same appendix.
- The name Indian Railways is now quoted from the Economic Survey, Statistical Appendix, table 1.26. Its 2021-22 cargo total (1,415.9 million tonnes) matches the budget page, and it says loading on the Konkan Railways Corporation is left out.

## After the check
- 85 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 6 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.

## Moved to batch 401 (28 December 2026)
- 2 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
