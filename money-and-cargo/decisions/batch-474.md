# Batch 474 - Mexico, 1882 to 1940

## What was used

- Geographical and Statistical Notes on Mexico, 1898, printed pages 203, 205, 206 and 207: yearly passengers, freight and receipts of 13 small railways.
- Reseña histórica y estadística de los ferrocarriles de jurisdicción federal, 1895, printed pages 99 to 104: fares, goods tariff and yearly results of the Mexican National Railway, and the special tariff of the belt railway in Mexico City.
- Anuario estadístico 1941, pages 746 and 747: maize loaded and unloaded by station in 1939 and 1940.

## Choices

- Both 1890s books print only "$", so the currency is "$ (as printed)".
- Receipts other than passenger receipts are headed "other" or "miscellaneous", so they are named in the summary and not entered as freight revenue.
- The tables do not say whether a year is a calendar or a company year, so fiscal_year_end is empty.
- The kilos column is joined to the tons column as three decimals.
- The 1895 tariffs carry no date, so year is empty. The amount is the printed total price at the end of the distance band. Third-class fare (one and a half cents a kilometer) was left out because it is printed as a fraction.
- Ordinary express is listed below the full-car classes, under the same heading of price per ton.
- The name on printed page 104 (yearly results) is not repeated there; it comes from page 99, where the section on this railway opens.
- Station figures cover four railways together and full carloads only. The 1941 figures were already in batch 104.

## Checks and mismatches

- For all 13 small railways every year on the page was added across and down. Passenger plus other receipts equal total receipts, and the columns equal the printed totals, with one exception.
- The exception is Mérida and Progreso in 1892: the page prints a total of 120,132.20, but the parts add to 120,122.20, and the printed column total fits the smaller figure. That year was not used.
- The Mexican National rows used add across.
- Price steps add up to the printed totals in the classes used.
- Station figures add up to the printed state totals for Michoacán, Veracruz, Colima, Chiapas, Guerrero and Sinaloa. Coahuila runs on to the next page, so its stations were not added up.
- The national maize total for 1939 is 477,098 tonnes loaded and 477,070 unloaded, as printed. Only the loaded figure is entered.
- The belt railway tariff prints distances up to 16 kilometers, but page 101 of the same book gives the line as 5.100 kilometers. Both are stated in the summaries.

## Sites skipped and gaps

- No site refused the browser and no human check came up. The word search inside the 1895 book gave a server error.
- No railway pay or operating cost was found in the pages read, and nothing between 1896 and 1938 was added.

## After the check
- 104 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
