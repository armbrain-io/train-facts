# Batch 551 decisions: Florida railroads, 1901 and 1902

149 rows: 40 published rates, 29 average fares, 29 repair costs, 19 yearly accounts and 32 shipments. Read on page images on January 1, 2027.

## Source

- Fifth Annual Report of the Railroad Commission of the State of Florida, printed 1902 (archive.org item report05goog). Its details page says NOT_IN_COPYRIGHT, scanner Google, "from the collections of unknown library". No HathiTrust or "Original from" mark was seen.
- Scan number = printed page + 3 up to printed page 97. The tables at the back are on scans 122 (page 111), 125 (page 114), 127 and 128 (Table 10).
- No earlier batch covers this report.

## Choices

- Money and traffic tables cover the 12 months to June 30, 1901. The year is written 1901.
- Rates come from tariff No. 12 for the Suwannee and San Pedro Railroad, dated February 7, 1902 and "Taking Effect at Once" (page 50). Rows use the 10-mile and 60-mile lines.
- That tariff prints no money sign, so the currency is empty and no converted price is given. It names freight classes by number and letter only; the goods in each class were not found in the pages read.
- Average fares are receipts divided by passengers or passenger-miles, as the report prints them. They are not posted fares.
- Maintenance of ways and structures, and of equipment, are filed as repairs.
- Passenger revenue in the accounts is the column "Total Revenue from Passenger Fares Strictly", without mail, express and baggage.
- Total tonnage for the Seaboard Air Line is the Florida figure on page 12 (1,429,607), not the entire-line figure in the table (3,998,081). Both are kept as facts.
- Atlantic, Valdosta and Western tonnage covers April, May and June 1901 only.

## Checks

- In this small print 9 and 0, and 3 and 8, can look alike. Figures were checked by adding rows and columns, and by dividing receipts by passengers.
- Table 8: passengers and fare revenue both add up to the printed totals.
- Table 10: merchandise adds up to 827,703 and total tonnage to 6,908,851, both as printed.
- Table 5: the printed column totals add up to the printed grand total, $6,915,296.32. The single rows do not all agree with the column totals, so doubtful figures were left out.
- Tavares and Gulf: the parts read in Table 5 add up to 90 cents more than its printed total.

## Oddities in the source

- Page 9 prints $1,243,029.68 for equipment, $3,521,028.85 for conducting transportation and $368,422.46 for general expenses. Table 5 reads $1,245,029.68 and $3,551,028.85 for the first two. No row uses these totals.
- Page 12 gives a grand total of 6,887,955 tons; Table 10 prints 6,908,851. No row uses them.
- Page 10 says the Jacksonville and Southwestern lost its tonnage records in a fire, yet Table 10 prints tonnage for it. Its tonnage was left out.

## Left out

- Operating totals: Gainesville and Gulf, and Pensacola Railroad (blurred).
- Ways and structures: Gainesville and Gulf, Pensacola Railroad, Pensacola and Atlantic, Tavares and Gulf, Yellow River.
- Equipment: Atlantic, Valdosta and Western; Georgia Southern and Florida; Live Oak and Gulf; Sanford and St. Petersburg.
- Average fares: Tavares and Gulf (both), and Silver Springs, Ocala and Gulf per passenger.
- Merchandise for the two Pensacola roads: marked (k), and that note was not found in the scan.
- Tariffs for other roads on pages 48, 49 and 51, and class V of tariff No. 12.

## Gaps

- Fold-out tables 4, 9 and 10 were scanned folded, so gross earnings by road and most tonnage by commodity cannot be read.
- Table 7 (freight averages, page 113) is badly smudged and was not used.
- Table 11 counts employees; page 12 describes no wages in it. No passenger fare rule was found in the pages read.
- No page read names the United States, so the country quote is the title page.

## Skipped

- No site refused access. One archive.org lookup was briefly rate-limited and then worked.

- Page 114 prints the Carrabelle road's name with a damaged first letter; the name is cited from page 111.

## Rebuilding

- Built with `tools/build.py`, then a small script added coverage notes and removed conversions for rates with no printed currency. Do not rerun the build alone.

## After the check
- 149 records kept, none removed. The blurred operating expense of ACCT-551-009 was emptied. `tools/build.py` must not be rerun for this batch from the old data file.
