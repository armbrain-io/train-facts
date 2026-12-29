# Batch 417 - Tunisia, Malaysia and South Vietnam, 1960 to 1976

See the CSV files for the records. No freight rates, passenger fares, railway money accounts or rail shipments by cargo were found in the pages read. Those files hold headings only, and the accounts file holds traffic without money.

## Sources used
- West German Federal Statistical Office country reports: Tunisia 1977, Malaysia 1973 (issued March 1974), South Vietnam 1972. Printed page 2 of each allows reprinting if the source is named. All were printed before 1984.

## Choices
- Railway pay: loaders and track workers in Tunisia (October 1971 to 1975) and Saigon (October 1965 to 1970). The tables do not name the railway, so the railroad field is empty. The Malaysia pay page opened has no railway job.
- Pay outside the railways is in costs as everyday price.
- Tunisia 1974 pay is a wage rate worked out from monthly rates; the other years are earnings. The 1971 figures leave out the cost-of-living allowance.
- Tunisia 1972 to 1975 traffic: batch 144 already has money, passengers and tons for the state railway SNCFT. These rows add passenger-kilometers, tonne-kilometers and route length, under "all railways in the country" because the length also counts a second company.
- Tunisia 1965 traffic (479 million passenger-km, 1 237 million net tonne-km, 1 541 km) is not a record: batch 084 has the SNCFT row for that year.
- Tunisia 1976 traffic covers January to October only.
- West Malaysia 1969 bread and rice prices were left out: batch 088 has them.
- South Vietnam: average pay by branch in Saigon was left out because the table does not print the pay period.
- Saigon rice is printed in the 1965 column with a note that it is for 1966, so the year is 1966.

## Checks and doubts
- South Vietnam prints 2 613 thousand passengers for both 1960 and 1970. The 1960 count is kept only as a doubtful fact and the 1970 row says so.
- The stored links were loaded one by one in the browser.

## Gaps
- Only the traffic, price and pay pages were read, not the whole reports. Unread pages are in leads-417.csv.

## After the check
- 96 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
