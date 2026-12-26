# Batch 269: unusual cargo rates

## What was used
- Western Australian Government Gazette No. 87 of September 17, 1965: passenger fares and coaching rates in force from October 1, 1965. Page numbers in the links are scan pages.
- Supplement to the Western Australian Government Gazette of October 31, 1907: rates for passengers, parcels and live stock in force from November 4, 1907. The cover says the rates also applied on the Midland Railway; the rows name only the government railway.
- Neither book was in an earlier batch. All rows are published rates.

## Choices
- The brief was worldwide. Both books found are from Western Australia, so the batch covers one country and two dates. Other places are in the leads file.
- The 1965 book prints each charge in shillings and pence and again in dollars. Dollars applied only from February 14, 1966 (first page), so the rows use shillings and pence.
- Tables print shillings and pence in two columns ("9 0"); the rows write this as "9s 0d". A small wrapper outside the repo lets the build check match the two forms, digit by digit.
- Distance is the upper limit of each step ("not exceeding", "not over", "up to").
- Many goods are priced only as a share of the full parcel rate (ice a quarter, live birds plus 50 per cent, homing pigeons half, cremated ashes double). No amount was worked out from these, so they are not rows.
- 1965 circus trains: the book only points to the goods rate book, so there is no row.
- Milk: 1965 pence and cents do not match exactly at longer distances (7d beside 6 cents). Pence are used as printed.
- 1907 corpse, milk and some gold charges equal those of 1895 in batch 074. They are kept because the year differs.
- 1907 carriages: the least charge of 7s. 6d. is printed after the rate for two vehicles on one truck; the summary says only that the page prints it.
- No totals to add up in these tables.

## Skipped
- gazette.howison.co.nz: skipped, as in earlier batches.
- HathiTrust copies and the sites already refused were not opened.
- Western Australian gazette No. 74 of 1960: server error in the page fetcher, not opened in the browser.
- The 1965 rate book link fails with an error if a query is added to it; the stored links have none and load.

## Gaps
- No rows for bees, silk, pianos, live fish, explosives or pigeons with a printed amount.

## After the check
- 89 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
