# Batch 664 - Belgium, Portugal and Switzerland, 1970 to 1999, from Eurostat

- Result: 84 records (36 yearly rows of line length, 48 yearly rows of goods-train work). Both data files were opened in the browser on 2 January 2027 and every figure was copied from there.
- Not found: passengers, passenger-kilometers, tonnes of goods, net tonne-kilometers and goods by kind before 2000. The two Eurostat totals tables (rail_pa_total, rail_go_total) came back empty for Belgium up to 1999, and the data tree lists goods by kind from 2008 onwards. Eurostat's "historical data" rail folder holds no such totals either. Those gaps need another source.
- What was used instead: line length (rail_if_line_tr: 1970, 1980, 1990-1999) and gross tonne-kilometers hauled (rail_tf_haulmov: 1979-1999). Gross tonne-kilometers are not net tonne-kilometers and must not be mixed with them.
- Goods-train rows sit in the shipments file with the unit spelled out. Passenger trains, other trains and all trains are extra facts on the same row. Electrified, not electrified, one-track and two-track lengths are extra facts on the length rows.
- "railway network of the country" is our name for a national figure. The files name no company.
- How numbers were read: each figure is listed as "position":value, and the position was worked out from the order and size of the lists. Quotes join the figure and its labels with "...".
- Flags kept: nearly all Swiss length figures, Belgium's electrified length for 1980 and Portugal's electrified length for 1970 and 1980 are marked "value imputed by Eurostat or other receiving agencies". The Swiss total for 1999 is marked "break in time series". Each flag is a fact row and is in the summary.

## Totals added up
- Length: electrified plus not electrified, and one track plus two tracks or more, were added for every year where both are given. Mismatches are listed below and in the summaries.
- Train work: goods, passenger and other trains were added for every year. Mismatches are listed below and in the summaries.
- Belgium 1993, electrified + not electrified: 3,409 against a printed total of 3,410.
- Belgium 1995, one track + two tracks or more: 3,428 against a printed total of 3,368.
- Portugal 1991, one track + two tracks or more: 3,116 against a printed total of 3,117.
- Portugal 1993, electrified + not electrified: 3,063 against a printed total of 3,062.
- Portugal 1994, one track + two tracks or more: 3,069 against a printed total of 3,070.
- Portugal 1995, one track + two tracks or more: 3,064 against a printed total of 3,065.
- Portugal 1999, electrified + not electrified: 2,813 against a printed total of 2,814.
- Switzerland 1992, electrified + not electrified: 4,915 against a printed total of 4,903.
- Switzerland 1992, one track + two tracks or more: 4,915 against a printed total of 4,903.
- Switzerland 1995, one track + two tracks or more: 4,913 against a printed total of 4,917.
- Switzerland 1996, one track + two tracks or more: 4,918 against a printed total of 4,919.
- Switzerland 1998, one track + two tracks or more: 4,835 against a printed total of 4,836.
- Belgium 1992, goods + passenger + other trains: 39,849 against a printed total of 39,848.
- Belgium 1995, goods + passenger + other trains: 36,923 against a printed total of 37,266.
- Belgium 1996, goods + passenger + other trains: 37,205 against a printed total of 37,561.
- Belgium 1999, goods + passenger + other trains: 41,559 against a printed total of 41,569.
- Switzerland 1991, goods + passenger + other trains: 44,253 against a printed total of 44,288.
- Switzerland 1992, goods + passenger + other trains: 43,320 against a printed total of 43,364.
- Switzerland 1993, goods + passenger + other trains: 41,209 against a printed total of 41,266.
- Switzerland 1994, goods + passenger + other trains: 40,405 against a printed total of 40,407.
- Two figures in the length file look like slips and were left out: Belgium 1997, electrified with two tracks or more, 3,201 (more than the whole electrified length of 2,507); Switzerland 1993, electrified with one track, 16,204 (more than the whole network). No corrected figure was put in their place.
- Portugal, other trains: 901 to 1,269 in 1989-1992 against 290 in 1988 and 245 in 1993, with no note in the file. The goods rows for those years carry a warning.

## Gaps
- Portugal 1998: no goods-train figure, so no row (all trains 12,179). Switzerland has goods-train figures for 1990-1996 only.
- Length has no figures for 1971-1979 and 1981-1989.
- Fewer train facts than asked for at the start, because the traffic totals do not exist there. Nothing was added to fill the count.

## Overlap
- Batch 237 has Portugal's state railway company for 1970, 1975 and 1980-1983 from a West German report: 3,563 kilometers of operated line in 1970 against 3,591 here, and 3,588 in 1980 in both. The 1970 figures differ; both are kept. Batches 290 and 375 cover the Belgian and Swiss state railways as companies.

## Reuse terms
- Eurostat's copyright page (https://ec.europa.eu/eurostat/help/copyright-notice) was read through a page-reading tool, which worked from a stored copy of 18 October 2026: reuse for commercial or non-commercial purposes is authorised if the source is acknowledged. Its limit for Switzerland is about foreign trade data by commodity, not rail data.
- Sites refused: none. Sites on the do-not-open list were not opened.

## After the check
- 84 records kept, none removed; goods-train rows now say gross train work, not cargo carried. `tools/build.py` must not be rerun for this batch from the old data file.
