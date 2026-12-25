# Batch 184 - Mexico, 1890 to 1970

## What was used

- Estadísticas históricas de México 2009 (national statistics office): tables 13.18 to 13.20 (track, passengers, freight, average income) and 17.2 (wholesale prices in Mexico City).
- Estadísticas Históricas de México, Tomo I: tables 5.5 (weekly industrial pay) and 5.9 (minimum daily pay in the public sector).
- Geographical and Statistical Notes on Mexico, 1898, printed pages 201, 202 and 204: yearly traffic and receipts of eight railways to 1895.
- Reseña histórica y estadística de los ferrocarriles de jurisdicción federal, 1895, printed pages 89 and 90: Tehuantepec goods tariff.

## Choices

- Money: the 1898 and 1895 books print only "$", so the currency is "$ (as printed)". The statistics office tables print "pesos".
- The yearly tables do not say whether a year is a calendar or a company year, so fiscal_year_end is empty.
- In the 1898 book the kilos column is joined to the tons column as three decimals.
- The Tehuantepec tariff carries no date and the two pages do not list the goods in each class, so year is empty. The amount is the printed total price for the last distance band, which ends at 310 kilometers. The third-class passenger fare (1 and a half cents a kilometer) was left out because it is printed as a fraction.
- Average income per passenger and per tonne is printed in the tables; it is not a fare or tariff.
- Industrial and public sector pay is not railway pay, so it is in costs as "everyday price".
- National totals before 1921 carry the words of the table title (servicios ferroviarios) in the railway name.

## Checks and mismatches

- Passenger receipts plus other receipts equal total receipts in all 26 rows used from the 1898 book. The full passenger and receipt columns of the Southern, Interoceanic, Sonora, Hidalgo, Sinaloa, Mérida and Campeche, and Mérida and Valladolid tables add up to the printed totals. The checker added the Mexican Railway columns too, and they match the printed totals.
- Mexican Southern 1893 and 1894: page 201 differs from the monthly table on page 200 used by batch 104 (for 1894, 438,292.51 against 480,476.53 total receipts), so those years were not added.
- Income divided by passengers, and by tonnes, gives the printed average in every year used.
- Freight income in table 13.20 is headed "millones de pesos", but its figures only fit the printed averages as thousands of pesos. It was not entered.
- 1948 freight is 21,180,932 tonnes in table 13.18 and 21,780.93 thousand in table 13.20: not used. 1953 and 1954 also differ. 1940 freight is marked as an early estimate: not used.
- `tools/build.py` was not changed.

## Sites and pages skipped

- No site refused the browser and no human check came up.
- The page fetcher gave a server error on two archive.org page pictures. It opened the archive.org item pages of both books and the statistics office files.
- Two booklet pages about the Mexican Central (printed pages 9 and 16) held no price or pay figures that could be used.
- Not opened, as told: FRASER, HathiTrust, revistas.unam.mx, revistamexicanadesociologia, cia.gov, core.ac.uk, openknowledge.worldbank.org, ru.dgb.unam.mx.

## Gaps

- No railway pay, operating cost or cargo by product was added.

## Second check

- Every page used was opened again. All amounts, years and units match. No record was removed.
- The book prints the 1894 total receipts of the Mexican Southern as $438,292.51 on page 201 and $480,476.53 on page 200, so the three Mexican Southern rows now carry a warning.
- Table 13.20 shows that income per tonne dipped in 1943 and 1948, and table 13.18 shows less freight in 1908 than in 1905. The game notes were corrected.
- All changes are in batch-184-check.csv.

## After the check
- 81 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
