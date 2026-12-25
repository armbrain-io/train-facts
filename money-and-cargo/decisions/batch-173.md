# Batch 173 - Morocco and Tunisia railways, 1959 to 1975

## Choices
- Morocco: Table 1 of World Bank report 143a-MOR (November 6, 1973) gives passengers and freight for 1959-1969. The rows go in accounts, with no money because the table prints none. The railway's name comes from page 3 of the same report.
- Tunisia: Table 3 of World Bank report 2109. Only the "Actual" columns were used. Batch 144 already holds the main cargoes for 1971 and 1974, so only "Other" was added for those two years.
- Tunisian receipts per traffic unit (1973-1975) mix freight and passengers. They are printed in the text on page A.10; the rows say they are not freight-only rates. Dividing the takings in batch 144 by the traffic units in Table 3 gives 4.71, 5.77 and 6.92, which fits.
- The word "average" is not printed for those receipts, so rate_kind is empty. "_words" is set on these three rows only, because the cargo is described in the report by letters (TKM + PKM).
- Cost per traffic unit is in summaries only, because no cost kind fits it.

## Totals checked (Tunisia, thousands of tons, north-central lines)
- 1968: cargoes add to 2,788, the table prints 2794.
- 1970: cargoes add to 3,090, which fits the grand total 7098; the subtotal is printed as 3030 (read enlarged).
- 1975: cargoes add to 3,039, the table prints 2989.
- 1969: some digits are blurred. The readings fit the subtotals 2521 and 3440, which add to 5,961; the printed grand total looks like 5861 or 5961.
- All other years and both southern groups add up. All ton-km columns used add up.
- Morocco: ton-km divided by tons gives 142 km for 1959 and 147 km for 1962; the table prints 143 and 148.
- 1973: the printed ton-km (502 million to Sfax, 297 million to Gabes) mean about 169 km and 801 km a ton. They add to the subtotal, but the split between ports looks doubtful; the two rows say so.

## Sources skipped
- World Bank report 15988-MOR (Moroccan railway, 1980-1995): the browser got server error 500 on five tries on December 25, 2026, with other pages opened in between. The page fetcher read it, but its answers are summaries and were not used for any number. It stays in the leads.
- The Moroccan highway report gives 1,178 km of track with no year, so it was not used.
- HathiTrust and openknowledge.worldbank.org were not opened.

## Gaps
- Nothing for Morocco after 1969 or Tunisia after 1975. No fares, staff pay, fuel or everyday prices were found in the pages read.

## After the check
- 63 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
