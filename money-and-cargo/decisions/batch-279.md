# Batch 279 - Iran, Iraq, the Hejaz and Transjordan, 1900 to 1980

See the CSV files for the records.

## Sources used
- World Bank report on Iraq, 1949: yearly income and spending of the Iraqi State Railways. Only 1941/42 to 1947/48 are taken: batch 090 already has the years before, and the page marks 1948/49 and 1949/50 as budget estimates.
- Baedeker's Palestine and Syria, fifth edition, 1912: Hejaz Railway fares, Tigris boats and rafts, guides and carriages.
- West German Federal Statistical Office reports on Jordan, 1967 and 1973: rail traffic, shop prices and hourly pay. They allow reprinting if the source is named.
- UK Parliament debates, 1921, 1925 and 1926: Iraq railway surpluses. The 1921 pay claim was removed in the check: the minister did not confirm it. This is a typed official record.
- The economic position of Persia, 1926: cost of moving sugar from Batum. The title page says 1926.

## Choices
- Damascus to Deraa, second class: the second digit is broken on the scan (it looks like 25), so the fare is left out.
- The Hejaz fare sentence names first and second class once, at the first pair of fares; the later pairs follow the same order. Some words at the left edge are lost in the page fold.
- The Baghdad to Basra steamer fare runs over a page break (2l. on page 433, 10s. on page 434). It is quoted as one sentence and the row links page 433. In the check it moved to the costs file (COST-279-034), as did the undated carriage rate for sugar (COST-279-035).
- Boats, rafts and carriages have no railway name. The steamer, the rafts and the carriage are all everyday prices.
- Guide prices carry no date, so year is empty.
- Iraq 1924/25 is an estimate in the 1925 answer and is left out.
- World Bank rows: operating cost is ordinary spending only. The printed balance also takes off capital works, so it is in the summary and not in net_result.
- Jordan 1970 passengers and cross-border goods are already in batch 065 as a year row; here the 1970 goods appear only as shipment rows, because this report names the line section.
- Pay of drivers and labourers in Amman is not railway pay, so it is an everyday price. The 1964 figures are averages and 1965 and 1966 are highest wages; building labourers are highest wages in all three years.
- Eggs are left out: the table prices them by the kilogram at 15 fils, which looks like a slip for one egg.

## Sums
- Iraq: income minus total spending equals the printed balance in every year used.
- Jordan 1965: the 1967 report gives 172 thousand tonnes; the 1973 report gives 85.2 and 114.4 thousand by section (199.6 together). Both are kept.

## Sites skipped
- Already refused and not opened: Qatar Digital Library (it holds the Iraqi State Railways reports and the Persian railway files), HathiTrust, the CIA reading room.
- World Bank pages answered with a server error when a query was added to the address; the plain address works.
- Two Turkish articles on dergipark.org.tr were checked through a page summary: no money tables.

## Gaps
- No Iraq Railways ticket fares, no Trans-Iranian fares or freight rates and no railway pay by job were found on open sites. No Iran rows were found beyond the 1926 book.

## Check
- The World Bank report's cover says it was restricted to use within the Bank; the Bank has since stamped it Public Disclosure Authorized and published it. Only 1948/49 and 1949/50 are marked as budget estimates.
- Changes are listed in batch-279-check.csv.

## After the check
- 67 records kept, 1 removed. `tools/build.py` must not be rerun for this batch from the old data file.
