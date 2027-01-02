# Batch 661: United States railways, 1960-2001, from the Bureau of Transportation Statistics

63 records: 15 fares, 18 wages, 18 costs (general US pay), 12 accounts. No rates or shipments. This is below the 80-130 asked for: research stopped at the reading limit after two tables.

Sources

- National Transportation Statistics 2000, "Rail Profile" (bts.gov web table).
- National Transportation Statistics 2002, Table 3-21, average wage and salary accruals (bts.gov web table, from the US Bureau of Economic Analysis).
- Both were read in full in the browser on 2 January 2027, with every footnote.
- The Rail Profile names the Association of American Railroads' Railroad Facts as the source for its Class I traffic and passenger figures, and sends the reader to other chapter tables for the unmarked ones. The page prints no "all rights reserved" notice, so the six Class I account rows (1970, 1994-1998) are kept. If that rule is tightened, those six rows are the ones to remove.

Choices

- All money is in the dollars or cents of the year. No constant-dollar column was used.
- Amtrak figures in the column headed 1970 are for 1972, as the table's own note says. They are dated 1972 here.
- Already in the dataset and not repeated: Class I accounts for 1960, 1980 and 1990; Amtrak accounts for 1972 and 1990; Amtrak income per passenger-mile for 1990.
- Average railroad pay here counts full-time equivalent employees of the whole railroad industry. It is a different measure from the Class I pay in batches 012 and 013.
- Average US pay is entered as an everyday price, following the rule for pay that is not railway pay.
- Fuel burned in freight service is given in the Class I summaries. There is no column for it, and no fuel price was found in the tables read.

Checks

- Class I income: passenger, freight and other add up to the printed total for all nine years except 1995 (32,280 against a printed 32,279, marked as revised).
- Freight income divided by ton-miles gives 1.43 cents for 1970 and 2.34 to 2.49 cents for 1994-1998.
- Amtrak 1994: 13.7 cents times the printed 271.1-mile average trip gives about 37.1 dollars, but the table prints an average fare of 38.2. Both are kept and the summaries say so. The other years agree to within 0.2 dollar.
- The table prints 1996 Class I expenses as "26, 331" with a space. It is read as 26,331.

Differences from other batches

- Amtrak 1990 income per passenger-mile: 14.1 cents here, 15.4 cents in batch 013 (FARE-013-002).
- Amtrak 1972: total income 162 and expenses 301 million dollars here; batch 013 has 152.709 and 306.179 million (ACCT-013-002).
- Class I freight income 1980: 26,350 million dollars here, 26,200 in batch 013 (ACCT-013-006).

Gaps

- No tons by commodity, fuel prices or years after 2001. See the leads file.
- No site refused access.

## After the check
- 63 records kept, none removed; 66 wording and quote fixes. `tools/build.py` must not be rerun for this batch from the old data file.
