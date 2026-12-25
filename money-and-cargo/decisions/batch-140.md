# Batch 140 - Pakistan and Bangladesh railways since 1947

See the CSV files for the records. Sources were opened on 2026-12-25.

## Sources used
- World Bank performance report no. 10015 on Pakistan's Tenth and Eleventh Railway Projects, 1991 (documents1.worldbank.org), tables 2 to 5, printed pp. 18-21.
- Pakistan Statistical Year Book 2022 (pbs.gov.pk), printed pp. 441 and 443-446. Batch 070 used pp. 445-446 for other years; those years are not repeated.
- Auditor General of Pakistan, forensic audit of Pakistan Railways 2010-11 to 2019-20 (agp.gov.pk), printed p. 26.
- Prothom Alo English, 9 December 2025, on new Bangladesh Railway fares.

## Choices
- Only the "Actual" columns of the World Bank's table 3 were used. Its rows for 1991 to 1997 are projections and were left out. Its columns in 1989 prices were left out too.
- World Bank fiscal years are printed as single years. The report's front page says the borrower's fiscal year is July 1 to June 30. fiscal_year_end is empty because no date is printed per year.
- World Bank rates and fares are revenue divided by traffic, so rate_kind is empty. The passenger heading says "Revenue per Pass."; the money and passenger-kilometer columns, and the note under the table, show that it is per passenger-kilometer.
- World Bank traffic (table 2) is headed Number (million) and Total Tons (mil.). Tables 2 and 4 differ a little on passenger-kilometers for 1978, 1979 and 1981; only table 4 figures are in the summaries. For 1981 table 4 prints 16.9 billion passenger-kilometers, which does not give its own 6.7 paisa average; the 16.39 billion in table 2 does. No 1981 fare row was made. For 1983 table 5 prints 26.7 paisa, but its own revenue, traffic and 1989-price columns point to about 26.4, so no 1983 rate row was made.
- The yearbook heads its passenger table "(Number in thousands & Pass/km. in million)" and its freight table "Tonnes carried (Thousands)".
- 1980 and 1985 accounts were left out because batch 096 already has those years. Deficits are printed in parentheses and stored with a minus sign.
- The yearbook's cargo table (20.13) prints no unit, which is why batch 070 left it. Its totals equal the "Tonnes carried (Thousands)" totals of table 20.12 in every year but 2017-18 (8,655 against 8,355), so the unit is recorded as "thousand tonnes (inferred)" and 2017-18 was not used. 2010-11 to 2012-13 were not used because the numbers do not line up with the row names.
- All other yearbook columns used were added up and match. Each average rate was checked by division.
- The auditor's average pay prints no period. It equals the yearbook's total cost of employees divided by their number for 2010-11, so it may cover more than basic pay. per_unit is empty.
- The two sources differ on 2019-20 revenue: Rs 47.59 billion (audit) and 59,338,329 thousand rupees (yearbook, already in batch 070). No row was made from the audit figure.
- Bangladesh fares are the new ones announced for 20 December 2025. The page does not say one way or return, so per_unit is empty. The 346 km and 381 km for Dhaka-Chattogram are charging distances, so distance is empty.

## Sites skipped
- pbs.gov.pk/sites/default/files yearbook tables for 2007, 2012 and 2014: page not found in the browser. The page fetcher still shows an old stored copy of one; it was not used.
- Bangladesh Railway Information Book: not found by search.
- The World Bank site gave one server error (500), then opened normally on a second try.

## Gaps
- Nothing before 1970, nothing from 1990 to 2010, no Bangladesh freight rates, pay or accounts, no pay by job, no coal, diesel or sleeper unit prices.

## After the check
- Every cited page was reopened and every number compared. 83 records kept, none removed. Changes are in batch-140-check.csv.
- Net income (table 3) comes from the World Bank's own appraisal and completion reports, not from the railway yearbooks; the source type now says so.
- `tools/build.py` must not be rerun for this batch from the old data file.

## After the check
- 83 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
