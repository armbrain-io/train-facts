# Batch 418 - Thailand, 1956 to 1968

## What was used
- German Federal Statistical Office, short country report Thailand 1967 (published May 1967): rail traffic 1956 and 1965 (page 13), pay (pages 16 and 17).
- German Federal Statistical Office, full country report Thailand 1967 (published June 1967, 98 PDF pages): rail income, costs, traffic and tons by cargo for 1960, 1962, 1963 and 1964 (page 82), wholesale prices 1959 to 1965 (page 87), text on transport (page 46). The PDF page is the printed page plus one.
- German Federal Statistical Office, short country report Thailand 1970 (published May 1970): rail traffic 1965 and 1966 (page 18), Bangkok shop prices and pay (page 22).
- All three print: "Nachdruck - auch auszugsweise - nur mit Quellenangabe gestattet" (reprint, also in part, only with source credit). None asks for a voucher copy.

## Choices
- The railway is called "State railways (Thailand)", as in batch 397. The short 1967 report says its line length covers the state railway only, and the full report prints the same lengths for 1962 to 1964.
- 1961 is missing from the rail table because it was a short budget year of 9 months. The other years are written as printed. No start or end date is given on that page, so fiscal_year_end is empty.
- For 1956, 1965 and 1966 the passenger and goods fields hold passenger-kilometers and tonne-kilometers, with the unit written out, because no counts or tons are printed.
- The line length in the 1956 column (3 494 km) is marked by a footnote as 1959, so it is not in the 1956 row.
- No surplus is recorded: the report does not print one.
- Building materials is the sum of cement and bricks, so it is recorded only for 1964, where the parts are not printed.
- The slashed B printed for baht is typed as the baht sign in quotes.
- Shop prices and town pay are in costs as everyday prices.
- 1967 and 1968 rail traffic (page 18 of the 1970 report) was not added: batch 123 already has a row for each of those years.

## Checks
- Cement plus bricks equals building materials in 1960, 1962 and 1963.
- The cargo lines printed add up to 2 543.5 (1960), 2 930.7 (1962), 2 952.9 (1963) and 3 000.9 (1964) thousand t, below the printed totals of 3 684.3, 4 230.9, 4 106.6 and 4 216.2. The table says "darunter" (of which), so this is no mismatch.
- Passenger and goods income together are below total income in all four years. The rest is not broken down.
- The build script was run through a small wrapper that knows the baht sign and checks German names against their English versions. tools/build.py was not changed. Extra facts (staff, distance totals, conflicts, price month) are added by that wrapper, so rerunning tools/build.py alone would drop them.

## Conflicts kept
- 1964: the table prints 43 804.8 thousand passengers, 4 216.2 thousand t and 1 411.4 million tonne-km. The text on page 46 says 43.4 million, 4.3 million t and 1.5 billion.
- 1965: 2 628 million passenger-km and 1 872 million tariff tonne-km in the 1967 report, 2 940 and 1 560 (net tonne-km) in the 1970 report.
- 1960 goods traffic is 1 146.9 million tonne-km in the full 1967 report and 1 152 million net tonne-km in the 1970 report. The row uses the first.
- Pay in the judicial service in 1960 is 1 841.31 baht in one report and 4 269 in the other. Not used.

## Skipped
- The country reports of 1969, 1973, 1975 and 1976 were not opened: the reading budget was used up. They are in the leads file.
- nso.go.th and worldbank.org: not opened, as asked.
- Wholesale prices for rubber and cassava, and most shop prices and trades, were left out to avoid padding.

## Gaps
- No freight rates, passenger fares or railway pay were found on the pages read. Nothing for 1955, 1957 to 1959 or 1961 on the railway side, and no rail money for 1965 and 1966.

## Process note
- On two early steps, two browser calls were sent together instead of one at a time. No site refused or showed a check.

## Independent check
- Every cited page was reopened and every record compared. No record and no figure changed; wording, quote and translation fixes are in batch-418-check.csv.

## After the check
- 81 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
