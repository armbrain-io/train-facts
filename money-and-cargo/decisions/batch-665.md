# Batch 665 - Mexico, all railways, 1966 to 2007, from INEGI

- Result: 111 records (34 yearly account rows, 37 average fares, 29 average freight rates, 11 tonne-kilometer rows). All come from tables 13.18, 13.19 and 13.20 of INEGI, Estadísticas históricas de México 2009 (PDF pages 46, 48 and 50), read in the browser on 2 January 2027.
- Licence: INEGI's terms of free use (https://www.inegi.org.mx/inegi/terminos.html) allow copying, adapting and commercial use with credit to INEGI, telling users of any change to the data, and not suggesting that INEGI endorses the use. The terms were read through a page summary, not in the browser. Credit: "Fuente: INEGI, Estadísticas históricas de México 2009".
- Years already held by batches 053, 122 and 184 were skipped, kind by kind (for example 1967, 1969, 1970, 1978, 1980, 1990, 1995 and 1999 in accounts).
- Money: up to 1979 amounts are in pesos (old pesos). A note to both money tables says that from 1980 figures are in thousands of new pesos, although the column headings still say millions of pesos. We converted nothing. The 1980-1992 rows are marked "new pesos (converted by the source)", because the new peso only began in 1993 and the note says figures from 1980 on are expressed in new pesos.
- Freight income 1966-1979 is headed "millones de pesos", but only thousands of pesos fits the printed average per tonne. It is left out of the account rows and explained in the rate rows.
- Average income per passenger-kilometer and per tonne-kilometer was not recorded: after 1980 the first does not fit new pesos and the second is rounded to almost nothing.
- Tonne-kilometers, passenger-kilometers, average trip and average haul are extra facts on the fare, rate and shipment rows.
- "national total" is our wording; the tables say only "ferrocarriles".

## Checks
These tables have no total rows. Income was divided by passengers and by tonnes, and passenger-kilometers and tonne-kilometers by passengers and tonnes, for every year used. All fit except these, which are flagged in the row summaries:
- 1966 and 1967: freight income per tonne works out at 44.76 in both years; printed 46.84 and 46.63.
- Small gaps, not flagged: 1969 freight income per tonne works out at 47.00 (printed 46.84); 1990 to 1994 average hauls are 1 to 5 km below the printed ones.
- 1968: 87.7 km a passenger; printed 113.50.
- 1980, 1989, 2002: 597.4, 697.7 and 641.6 km a tonne; printed 767.00, 716.00 and 652.00.
- Tonnes differ between tables 13.18 and 13.20: 1966 (42,313,000 and 42,303 thousand), 1973 (51,227,000 and 55,227 thousand), 1979 (68,864,000 and 69,718 thousand). Both are kept.

## Gaps
- Not found in these three tables: freight by product group, operating costs, employees and pay. 2008 to 2010 are not covered. 1965 was not read (it is on earlier pages already used by batch 122).
- No site refused the browser. The employment and wages chapters of the same book (Tema5, Tema6) were not opened.

## After the check
- 111 records kept, none removed; money for 1980-1992 now says new pesos converted by the source. `tools/build.py` must not be rerun for this batch from the old data file.
