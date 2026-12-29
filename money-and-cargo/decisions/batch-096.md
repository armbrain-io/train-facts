# Batch 096 - the world in the 1980s

## Choices
- Seven countries with few or no 1980s rows: Brazil, Algeria, Uganda, Pakistan, Czechoslovakia, Turkey and India. Three World Bank appraisal reports give rates, accounts, pay and cargo; four West German country reports give traffic, pay and prices.
- Brazil rates: the page says "Tariff" and does not say published, paid or average for rail, so rate_kind is empty. Truck tariffs are in the summaries. Amounts are September 1984 cruzeiros.
- Brazil accounts: the report restates every year in March 1985 cruzeiros. The figures are kept as printed and each summary says so. Only years headed "Actual" are used; 1984 is preliminary and later years are forecasts.
- Brazil cargo: 1983 only. 1984 is a preliminary estimate and later years are projections.
- Algeria rates and the passenger figure are worked-out revenue per traffic unit for 1986, with the 1986 tariff rise counted for a full year. rate_kind is empty.
- Algeria accounts: passenger revenue is the line before the state contribution. Total revenue includes the state operating subsidy. 1980 was left out because ACCT-084-028 already covers it from another source (801.95 million there, 917.0 million here with a 104.6 million subsidy).
- Uganda accounts: 1981 is audited, 1983 draft, 1985 and 1986 provisional. The goods revenue line is blurred on the scan, so freight revenue is empty. The 1987 column is cut off and was not used.
- Uganda pay: the page prints grades, not jobs, and no currency; both limits are stated and currency is empty.
- Pakistan traffic years run July to June. India traffic years end on 31 March of the year shown.
- Czechoslovak pay is for the whole transport branch, not railway staff alone. Farm and trade pay are there for comparison.
- Prices are shop or wholesale prices, not railway contract prices. German-language quotes have English translations.

## Totals checked
- Brazil cargo: 1980, 1983 and 1984 columns add to 70.5, 69.7 and 77.3 as printed. Income statements for 1980, 1982 and 1983 add at every line used.
- Algeria cargo 1985: the first group adds to 10,024 against 10,023 printed; the second group and the grand total agree. Accounts for 1982, 1985 and 1986 add.
- Uganda: 1983, 1985 and 1986 add. 1981 expenses add to 2,958 against 2,959 printed. The 1982 and 1984 columns have small mismatches and were not used. In the pay table each house allowance is half the new salary at the lowest step of its grade, which confirms the digits.

## Left out
- Brazil fuel prices (Table 1.2, page 43 of the file): headed US$ per liter but the figures (52.4 and 36.5) can only be cents, so the source contradicts itself.
- India minimum hourly wages: ranges, and the drivers and conductors are bus staff.
- Brazil 1984 cargo, Turkey January to April 1988 and Pakistan 1985/86 (July to April): part-year or preliminary.

## Sources skipped
- None refused. Three Hansard pages on British fares (1980, 1985 and 1988) were checked with the page fetcher and hold no fares in money.

## Gaps
- Only one passenger revenue row and no ticket prices. No 1980s rows added for Canada, Japan, China, Argentina or most of western Europe. See leads-096.csv.

## After the check
- 86 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 2 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
