# Batch 475 - Mexico, 1905, 1937 and 1938

## What was used

- Anuario Estadístico de la República Mexicana 1905, printed pages 149 and 150: passengers, freight and receipts of 61 railways and tramways in 1905.
- Revista de Estadística, 1941, printed pages 441 and 442: 12 cargoes in full carloads on the National Railways of Mexico, 1937 and 1938.

## Choices

- Railway names are kept in Spanish as printed. "Ferrocarril" is put in front where the printed name alone is unclear.
- The freight column is headed "Productos de carga y diversos" (freight and sundry), so it is given in the summary and not entered as freight revenue.
- The tons column and the kilos column are joined as three decimals.
- The 1905 scan is worn. Passenger counts and weights cannot be checked by adding, so any count or weight with an unclear digit was left empty and marked "..." in the quote.
- Periods and commas between digit groups are hard to tell apart in the 1905 table. The quotes use a period for millions and a comma for thousands.
- The table says "el año de 1905" and prints no closing date, so fiscal_year_end is empty.
- For 1937 and 1938 the ton-kilometers were not entered, because there is no column for them.
- Ore is printed in thousands of tonnes and the other cargoes in tonnes. Each keeps its printed unit.

## Checks and mismatches

- Passenger receipts plus freight and sundry receipts were added for every 1905 row used. They equal the printed total except in the rows below.
- Mexicano, Torres á Minas Prietas, Nacozari and Nacional de Tehuantepec: the two parts as read miss the printed total by 200 pesos, 2,000 pesos, 2,000 pesos and 10 centavos. Only the total is entered.
- Interoceánico: the freight and sundry figure looks like 5,164,537.97, but the total needs 3,164,537.97. It is left out.
- Hacienda de Hornos á Viesca: the parts read as 3,105.25 and 10,333.39 but the total as 3,438.64. The row was not used.
- Mérida á Progreso and Mérida á Valladolid: the passenger counts look small beside the passenger receipts. They are kept as printed.
- The two table pages print no grand total.
- The 1937 and 1938 yearly rows are in small italics and were read at high zoom. The pages print no months for those years, so they cannot be added up.
- From 1938 the National Railways figures also include the Tehuantepec and Veracruz to Alvarado lines (footnote on page 442).

## Sites skipped and gaps

- No site refused the browser and no human check came up. The first part of the 1905 yearbook gave a server error when its text was fetched.
- No pay, fares, freight rates or operating costs were found in the pages read.
- Three railways are listed in the 1905 table with no figures: Oriental Mexicano, Marfil á San Gregorio é Irapuato, and Otumba á Calpulalpan. Campeche á Lerma has passenger figures but no total. None is entered.

## After the check
- 85 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
