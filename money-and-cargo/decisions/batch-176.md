# Batch 176: Argentina around 1969 and around 1890

## Sources used
- World Bank appraisal PTR-62a, Argentine Railways, dated March 3, 1971: Table 9 (each railway, 1969) and Table 6 (whole system, 1965 to 1969). The cover says the report was for use within the Bank. It is also stamped "Public Disclosure Authorized" and the Bank hosts it openly. Batch 155 uses the same report.
- Handbook of the River Plate, sixth edition, printed 1892 (University of Toronto scan on archive.org): line lengths, mule, sea and river prices, everyday prices.

## Choices
- The figures for 1969 count as actual: Table 8 of the report (PDF page 45) marks 1966 to 1969 "Actual figures, FA". Tables 6 and 9 name the railway's own data as their source.
- A ton in this report is 2,205 pounds (page of equivalents, PDF page 2). The year runs January 1 to December 31.
- Batch 155 already has the system's money rows for 1964 to 1969, so system traffic is in shipments. Freight for 1968 is left out because batch 155 has it.
- Staff has no column, so staff by railway is in the account summaries.
- Prices for mules, river boats, ocean steamers and freight with no railway named are in costs as "everyday price", as in batch 155.
- Handbook prices with no date have no year. "$" with no other mark is "$ (as printed)".
- The hour rate for a hack-coach (1.50) has no money word, so it has no row of its own.
- Western of Buenos Ayres, 1890: 756 miles here. The next page says 634 miles after some sections were sold, which is also the figure in batch 155. A line for this (route_length_conflicting) was added to the facts file by hand after the build. Rebuilding would drop it.
- The first date head in Table 6 is typed over and cannot be read for certain; the title says 1964. The checker removed the three records that rested on it (SHIP-176-013, 018, 024). The title of Table 6 has a mark 1/ but the page prints no note for it.

## Totals checked
- Table 9: urban, general and total passengers, freight tons and route length all add up. Two route figures (Roca and San Martin) are typed over and cannot be read digit by digit. The checker removed both.
- Table 9 staff: the four broad-gauge lines add to 86.6 thousand, the page prints 88.6. Mitre's printed 26.1 does not fit its own printed 4.5 employees per route-km; 28.1 would fit both. The printed figure is kept and the summary warns about it.
- Table 6: urban and general passengers add up to the printed totals in every year.

## Not used
- Tariff rises (PDF page 20) are printed as per cent only, so they are not rates. The page fetcher found no rate per ton-km in money.
- Table 8 repeats Table 6 by gauge for 1966 to 1968. For 1969 it prints 449 million urban passengers against 447; the second figure is kept as a conflicting fact on SHIP-176-023. Forecast years were not used.
- Mine expenses for a run of 10 years and smelting expenses that "exceed $5,000 a month" are not single prices.

## Skipped or not reached
- No site refused access and no bot check appeared. Three word searches inside the handbook (wages, per ton, steerage) broke off, so pay in that book was not fully searched.

## Gaps
- No pay by job, no railway fares and no freight rates in money.

## After the check
- 55 records kept, 3 removed. `tools/build.py` must not be rerun for this batch from the old data file.
