# Batch 574: two Virginia railroads in the Civil War, 1861-1862

## Sources

- Richmond and Danville Railroad Company, report for the year ending September 30, 1862 (archive.org: 46831).
- Petersburg Railroad Company, report for the year ending December 31, 1861 (archive.org: annualreporttost1862pete).
- Neither details page shows a licence line, a non-commercial or share-alike term, or any mention of HathiTrust. Every figure was read on the page image.

## Choices

- Money: neither pay list says which dollar notes were used. The currency is given as "$ (as printed)", and the summaries say so. Page 5 of the Petersburg report says Government service was paid in Confederate treasury notes or bonds, and the rate rows say that.
- Country is "United States" to match the rest of the dataset. Both lines ran in Virginia, which was then in the Confederate States.
- Year: the Richmond and Danville business year ends in September, so the ending year is used. The Petersburg pay list has no date of its own, so its year is empty.
- Enslaved people: the Richmond and Danville prints an average yearly cost for 270 slaves. It is stored as the company's cost and not as pay to them. The Petersburg report says only "hands hired for the year", so its rows use those words.
- Pay lists: only some of the station agents, clerks and repeated rates are stored, to stay near the size limit. Names of staff are left out of the quotes ("...").
- Petersburg material prices are stock values in the January 1, 1862 inventories, not proven purchase prices. Where the page prints only a total, the total and quantity are stored and no unit price was worked out.
- The Chattanooga first-class rate prints no weight, so none was added.
- Oil, train, depot and office costs of the Richmond and Danville do not fit the cost kinds and were left out.

## Totals

- Richmond and Danville: the expense lines add up to each printed subtotal. Passengers add up to 226,261 and 103,276. Passenger money adds up to $398,942.81.
- The same report prints working expenses as $341,233.80 (page 211) and $341,233.84 (page 232), and net earnings as $383,196.20 and $383,196.16. Page 211 is used and the account row gives both.
- Receipts per ton per mile were divided out again. The average for all freight, 6.74 cents, is reached only with express and mail money included. Coal works out at 5.99 cents against 5.98 printed. Confederate freight works out at about 5.78 against 5.81 printed. The printed figures are kept.
- Belle Isle freight is left out: its tonnage is smudged and its printed average does not match its money and ton-miles.
- Petersburg: receipts add up to $374,526.01. Inventories D and F add up to their printed totals.

## Sites

- The fetch service was limited for the Seaboard and Roanoke text, so that report was not read and is a lead.

## Gaps

- No cotton bales, South Carolina, Georgia or Baltimore and Ohio figures were reached. They are in the leads where an open scan was found.

## After the check
- 137 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
