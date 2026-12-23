# Batch 074 - Unusual cargo worldwide, 1830 to 2026

- Four sources were used: the Western Australian rate book of 1 August 1895, the Great Southern Railways standard charges of 1 July 1930 (Ireland), a US government report on nuclear cask charges (June 1986) and the Statistical Yearbook of Russia for 1913.
- 1895 money: the book prints pounds, shillings and pence and does not name the currency further. Amounts in the summary columns are written as "2s 6d" while the tables print "2 6" under "s. d."; those rows (camels, sheep, buggy, explosives, bicycles and carts, gold and coin) use the script's "_words" switch, so their quotes need a hand check.
- Camels: the book says camels pay the horse rate in small wagons and double in bogie wagons. The rows give the full small truck horse rate from the next page.
- Minimum charges are entered only where the book prints them as a charge, and the cargo name says "minimum charge".
- Milk 1895: the fractions are small on the scan. The printed least charges (6d, 9d, 1s, 1s 3d) are 12 gallons at 1/2d, 3/4d, 1d and 1 1/4d, which confirms them. Fresh meat: 10 hundredweight at 7d is the printed 5s 10d.
- Rates that fall with distance: the row gives the first step and the summary gives the next.
- Ireland: the page does not print the name of the country. The site is the official Irish Statute Book. The country quote is the page title.
- Nuclear casks: the report uses real reactor towns as starting points but made-up end points. It says the charges come from a 1982 railroad tariff source and gives no date for the charges themselves, so year is empty. No railroad is named. "Main Yankee" and "Ranier" are the report's spellings. The guard's $250 a day is the report's assumption.
- Russia: birds are printed twice, by weight and by number of wagons with 1 to 4 tiers. The heading of the tables does not name the empire; the source is the government yearbook of Russia, as in batches 054 and 061.

## Totals

- Russia, coal, peat and dung group for 1910: the five printed parts add to 1,121,399 thousand poods, 114 less than the printed total of 1,121,513. For 1906 the parts add to 997,359 against 997,440 printed. The group name also covers dung fuel, which has no line of its own.
- Russia, dairy, meat and fruit groups: the listed parts are only some of the group ("including"), so they do not add to the total.
- The rate books have no totals.

## Sites skipped

- library.victoria.ac.nz and gazette.howison.co.nz came up in searches and were not opened (refused or a republisher in earlier batches).
- slbrartest.natlib.govt.nz and dynamic-rsnz.natlib.govt.nz: test or side copies of a New Zealand archive, not opened.
- archive.org text search inside a book: the page finder could not read the site's rules, so it was not used.
- The page finder got an error on the print address of the Irish 1930 schedule after reading the same schedule at its normal address; the browser was sent to the print address by the site itself.

## Gaps

- Not found with a price: bees, pigeons, circus trains, guano, ivory, silk, relics, aircraft parts, snow and mail. Newspapers went free on the Western Australian railways in 1895 (rate book page 69), so there is no rate row.

## Check

- Ireland (RATE-074-042 to 051) was not checked again. The site refused the page fetcher at the print address, at the normal address without "print" and at a cited picture, so it was not opened in the browser. Country, railway, year, rate kind and most cargo facts rest only on the print address.
- All other rows were read again on the scans. See batch-074-check.csv.

## After the check
- RATE-074-042 to 051 (Ireland 1930) and the Ireland game note were removed: the source could not be reopened by the checker, and an unchecked row is not kept. 71 records remain.
- `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
