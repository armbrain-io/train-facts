# Batch 246 - Morocco and French West Africa
- Main sources: German government country reports on statistischebibliothek.de (Morocco 1969, Senegal 1969, Togo 1968, Ivory Coast 1973) and two issues of the official gazette of French Guinea (April 1925, February 1926). The gazette scans carry a footer naming Gallica and the Cujas library; they are published on the Guinean government's own gazette site. No HathiTrust mark on any page used.
- Numbers were read on page images only. The page fetcher was used to find pages.
- The February 1926 gazette announces new Conakry-Niger passenger and freight rates but does not print them, so there are no fare or freight rate rows in this batch.
- Duty supplements and daily army allowances of 1926 are extra pay, not salaries. Table 4 does not say what period its sums cover, so per_unit is empty. Its page prints francs only in the table beside it; the currency quote comes from there.
- 1922 Conakry-Niger accounts: the surplus is not printed, so net_result is empty. The decree prints dotted lines where the other railways' accounts stood.
- "_words" is set only on that 1922 row, because the page prints the franc sign between francs and centimes.
- Pay tables for railway loaders and track workers do not name the railway; the railroad field is empty. The 1967 rate for Moroccan track workers is a range (1.30 to 1.40), so it is left out as a row and told only in the summary of the 1966 row.
- Pay for "transport and communications" in Senegal and general minimum pay are not railway pay and sit in costs as everyday prices.
- Rail traffic for Senegal in 1968 covers only some months and was left out. The 1960 route length for Senegal is a 1962 figure and was left out.
- Traffic in tonne-kilometres and passenger-kilometres sits beside batch 085, which has money, passengers and tons for other or overlapping years; those items are different. Abidjan-Niger 1970 has no account row here because batch 085 has one.
- Moroccan prices for 1950 are printed in dirhams (DH) like the later years; kept as printed.
- Railway accident, staff and route tables for Morocco (report pages 85 and 86) were read and not used.
- Sources that did not open: World Bank 900961468773759957 (error 500), World Bank 822421468110686817 (404, then 500 at the /en/ address). Not opened: World Bank 739571468323984087 (its years are already in batch 173) and Gallica.
- Gaps: no fares, no freight rates, nothing for Mali, Dahomey or Guinea after 1926, nothing before 1922.

## After the check
- 97 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
