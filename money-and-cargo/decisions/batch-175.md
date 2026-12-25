# Batch 175 decisions: Belgium, 1847 to 1850

All pages were read on December 25, 2026.

## Sources used

- State railway report for 1850 (dekamer.be, K22701075): PDF pages 1, 5, 9 to 24, 29 and 30.
- Report of June 8, 1849 on the Ostend-Dover mail boats (lachambre.be, K22660005): PDF pages 1, 9 to 12 and 20.

## Choices

- Money is written "francs" or "centimes", as in batch 149.
- 3 and 5 look alike in both scans. Figures were checked by adding rows and with the printed differences. The crew list adds up to its printed 20,092 francs. All 1850 receipts add up to 14,843,719.47. Average prices per ton and per passenger were checked by division.
- Read by eye at high zoom by both the researcher and the checker, without a full sum to test it: the coke price of 15.82 francs per 1,000 kilograms. The 0.55 francs per hectoliter beside it is confirmed by 80,000 hectoliters being worth about 44,000 francs.
- "_words" is set only where the page prints francs and centimes with a dash (15-82), prints 99 centimes as "» 99", or prints a coalfield price as a range.
- Mail boat crew pay is in costs as "everyday price": the report calls the crew military staff and presents the boats under the foreign ministry, so they are not railway workers. The list prints no pay period, so per_unit is empty.
- Export coal prices from the four coalfields: the sentence prints no unit, so per_unit is empty. Ranges are kept as printed (4.60 to 4.80).
- Accounts for 1849 leave total receipts empty: they were not on the pages read.

## Conflicts and gaps in the source

- 1850 first-class average is printed as 4.64 francs, but receipts divided by passengers give 4.70: left out.
- Passenger receipts of 1847: 6,806,555.38 for all passengers on page XXVII against 6,849,165.68 for civilians alone on page XV. Told in the account summary.
- Average per road carriage in 1847 (63.19) does not match page XXVII (177,725.90 francs for 2,798 carriages): the average is left out.
- Heavy goods receipts of 1847 end in .39 on page XIX and .45 on page XXVII: that total was not used.
- Left out because a 3 or 5 could not be settled: coal price of 1846 (28.38 or 28.58), lowest tie price of 1850, number of livestock shipments in 1849, tons of heavy goods in 1847, flat parcel fee of 1847.
- Totals column of the Herbesthal money table (into Belgium): the end digits are hard to read, but the parts add up to 585,206.59, which fits the printed grand total.

## Not read

- State railway report for 1892 (lachambre.be, K23260677): it opens in the page fetcher but was not opened in the browser, because the 70-record goal was met. No figures come from it.
- Annexes of the 1850 report (ties, coke by contract, coal tariff, receipts by month and station) and coal annexes N to R of the mail boat report.
- French and English crew pay in the same mail boat table was left out as foreign and not railway.
- No railway staff pay was found on the pages read. No site refused or blocked access.

## Links

- Every cited page was opened by its page number with an added zoom setting and reload mark (?n=2#page=12&zoom=100). The checker loaded the plain #page=N form once for each report (page 9 and page 12); both opened the cited page.

## Independent check

- All 70 records were checked against the scans; changes are in batch-175-check.csv. No record was removed.
- The Herbesthal money table's column totals, seen at normal size, look like 585,206.79 and 908,003.29. The parts add up to 585,206.59 and 908,003.49, and the grand total of 1,493,210.08 fits both pairs. No record uses these totals.

## After the check
- 70 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
