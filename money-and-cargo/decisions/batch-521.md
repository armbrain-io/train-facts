# Batch 521 - India: fares, goods rates, accounts and passengers by class, 1859 to 1866

- Result: 129 rows (28 fares, 38 goods rates, 19 yearly accounts, 44 passenger counts by class) and 2 game notes. Every number was read on the page image.

## Source
- Yearly reports to the Secretary of State on Railways in India, bound together (archive.org item india.history.resource.109260). Scan pages used: n82, n144 to n148, n181, n182, n218 to n220, n234 (title page of the 1865-66 report), n253, n256. Pages n143, n252, n254 and n255 were read for context.
- No Google or HathiTrust marks were seen on the pages opened.

## Choices
- Year means the ending year: the year to 30 June 1859 is 1859.
- Fares and goods rates carry the year 1865-66 because that report calls them "at present in use". The page does not say published or paid, so rate_kind is empty. Fractions of a penny are written as decimals; one third is written 1/3.
- The goods table gives class numbers only. It does not say which goods were in each class.
- The East Indian line was reported in two divisions until 1864, so each has its own rows. Batch 043 has whole-line rows for 1859-60.
- Great Indian Peninsula and Madras accounts for the year to June 1860 were left out because batch 043 has them. Years from 1865 are in batch 458.
- Where a later report corrects an earlier one, the later figure is used and the earlier one is kept as a "conflicting" fact.
- Passengers by class are in the shipments file, with the cargo named "passengers, 1st class" and so on.

## Totals that do not add up (kept as printed, said in the summaries)
- East Indian Bengal Division: receipts in 1859, 1860 and 1861, profit in 1861, expenses in 1864.
- East Indian North-West Provinces Division: expenses in 1863, by £10.
- Great Indian Peninsula: net receipts in 1859, profit in 1861, passengers in 1864 (classes add up to 100,000 less than the total). In 1861 the later report's working cost and upkeep add up to £158,411 against £158,911; the earlier report's upkeep figure of £23,869 fits.
- Madras: expenses in 1861. Its 1860 row is not used.
- Differences of £1 are not listed.
- Passenger receipts for 1859-60: the two East Indian divisions add up to £127,646 here, against £118,647 in batch 043. For the Great Indian Peninsula the 1859-60 report prints £72,647 and the later report £72,747.

## Gaps
- No staff pay, coal or fuel cost, or traffic by named cargo was found on the pages opened. The other pages of the reports were not searched for them.

## Sites
- No site refused the browser.

## After the check
- 129 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
