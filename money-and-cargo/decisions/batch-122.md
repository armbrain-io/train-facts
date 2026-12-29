# Batch 122 - Mexico, thin decades: 1860s, 1950s and 1960s

## What was used

- Revista de Estadística, January 1960 (national statistics office), printed pages 50, 51, 58 and 59: full-carload freight by product with freight paid, and food prices in the Federal District.
- Estadísticas históricas de México 2009, chapters on transport (tables 13.18 to 13.20), prices (table 17.2) and wages (table 6.3).
- US diplomatic papers: a letter from Mexico City of February 9, 1866 (rent and a servant's pay) and the Mexican decree of November 19, 1867 that replaced road tolls with new taxes.

## Choices

- Money: pages print "pesos", so the currency is "pesos". The 1866 letter and the 1867 decree translation print dollars and cents; the field says "as printed".
- Carload figures are credited to Ferrocarriles Nacionales de México. The footnote adds the Interoceanic, Tehuantepec and Veracruz to Alvarado lines.
- Averages per passenger and per tonne are printed in the tables as average income; they are not fares or tariffs.
- The minimum wage table does not say "per day" in its heading, so the pay period is left empty. The wages are legal minimums for one state, not railway pay. Two-year periods are kept as printed.
- The accounts rows cover all railways together. No total income or operating cost was found for them.
- `tools/build.py` was not changed.

## Checks and mismatches

- Passengers: income divided by passengers gives the printed average in every year used. 1952 (31,047 thousand passengers in one table, 31,846,768 in the other) and 1958 (22,299 thousand, out of line with its neighbors and with the 29.3 million in a World Bank report read only as a summary) were left out.
- Freight: the income column is headed "millones de pesos" but its figures only fit the printed averages if read as thousands of pesos. Freight income is therefore not entered. Income divided by tonnes gives the printed average for 1950 to 1955 and 1968. It does not for 1956 to 1967 and 1969, so those averages are not used. For 1953 to 1955 the two tables print different tonnages; 1955 is used with a warning.
- Carloads: cells that look misprinted were left out: beer 1951 (156,472 thousand pesos), cattle 1953, ore 1951 to 1956, ore 1955 freight and charcoal 1955 freight. The yearly rows are printed without January and February 1958, so the year cannot be added up from the months.
- The company table on page 49 (July to December 1958 and January to June 1959) prints National Railways income of 344 million pesos for one half year and 5,174 million for the next. It was not used.
- Refined salt at 0.07 pesos in 1957 looks like a misprint and was not used.

## Sites and pages skipped

- No site refused the browser or the page fetcher, and no human check came up.
- repositorio.colmex.mx, www.gob.mx and search.library.wisc.edu came up in searches and were not opened, because earlier batches were refused there.
- The guessed address of an older transport chapter on the statistics office site gave an error page.
- Library scans from Nuevo León (three chapters) held no 1860s rates.

## Gaps

- 1860s: no railway fares, freight rates, income or railway wages were found; only taxes, a rent and a servant's pay.
- 1950s and 1960s: no published tariffs, fares by class, railway wages or operating costs.
- The general note to the minimum wage table (PDF page 45) was read by the checker: simple averages of municipal minimums up to 1963, weighted averages of wage zones from 1964. It does not say what period of work the wage pays for.

## Independent check

- All 83 records were compared with their source pages again. No number changed and no record was removed. Summaries, source notes and game notes were corrected; see batch-122-check.csv.
- The printed average freight haul does not fit the printed tonne-kilometers for 1950 and 1952; both summaries now say so.
- No later law changing the 1867 road tax decree was searched for.

## After the check
- 83 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.

## Moved to batch 401 (28 December 2026)
- 7 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
