# Batch 180: India since 2015, passengers and goods by class and cargo

## Sources used
- Government of India Expenditure Profile 2022-2023, 2024-2025 and 2026-2027: traffic statement (railstat6), receipts (statement III, railstat3) and overview (statement I, railstat1).
- Economic Survey 2025-26, table 1.26.

## Choices
- Only the "Achievement" column (traffic) and the "Actuals" column (money) were used. All budget, revised and target columns were left out.
- Each shipment row joins two tables of the same volume: people or tons from the traffic statement, money from the receipts statement. Each fact names its own link.
- Passenger classes are kept as shipment rows ("passengers, AC 3 Tier"), because the accounts file holds one row per railway and year and the fares file holds prices. No average fare was worked out.
- The budget tables do not print the name Indian Railways, so that name is cited from Economic Survey table 1.26, which prints the same totals. The country is cited from statement I of the same volume.
- Money label "Indian rupees (crore)", as in batch 169. Years are financial years, written as the budget tables print them.
- "M E", "EXIM" and "P.O.L" are kept as printed, since these tables do not explain them.
- The two accounts rows give only total income, working cost and net result, which batch 169 lacks for 2020-21 and 2022-23.
- 2023-24 passenger average: 66.4 paise in the 2025-26 survey, 65.86 (provisional) in the 2023-24 survey (FARE-169-010). Both are kept.
- 2023-24 goods average: 170.31 paise printed. The same table's earnings and tonne-kilometers give about 173.

## Left out
- Sleeper Class (Ordinary) 2020-21: the source prints 7.83 million passengers with -14 million passenger-kilometers and -1.54 crore of money.
- Coal for washeries: tiny amounts.
- Foodgrains 2020-21 and 2022-23 and the eight cargoes of 2024-25 that batches 045 and 169 already hold.

## Totals checked
- For all three years, passengers, passenger-kilometers and passenger money by class add up exactly to the printed totals, and so do tons, tonne-kilometers and goods money (with the line for miscellaneous goods revenue).

## Sites skipped
- indianrailways.gov.in: not opened, as told. No site refused a page in this batch.

## Gaps
- 2017-18 earnings by class and cargo, and 2021-22 and 2023-24 by class, are left as leads.
- The 2025-26 survey gives 6905 million passengers for 2023-24, not the provisional 6730 in ACCT-169-012.

## After the check
- 77 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
