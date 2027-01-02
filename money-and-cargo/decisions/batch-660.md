# Batch 660 decisions: the Netherlands 1940-1997, Statistics Netherlands open data

## Source and licence

- One table: Statistics Netherlands (CBS) 37406, "Historie verkeer en vervoer vanaf 1899", read through opendata.cbs.nl on January 2, 2027. The table is stopped and was last changed in 2003.
- Licence: the Dutch government data portal (data.overheid.nl, dataset 3837) lists the table as CC BY 4.0. That page was read by WebFetch only, not in the browser. The table's own description, read in the browser, says "Verveelvoudiging is toegestaan, mits het CBS als bron wordt vermeld." (Copying is allowed if CBS is named as the source.)
- Suggested credit: Source: Statistics Netherlands (CBS), table 37406, CC BY 4.0.

## Choices

- 1946 to 1949 were left out because batch 235 already holds passengers and network length for those years.
- Domestic freight by kind of goods is used for 1983 to 1989. The table prints no values for 1960 to 1982.
- A printed "-" was treated as no figure, although the table's key says it means nil, because whole columns show it for years with known traffic. The printed 0 for solid fuels in 1983 was not recorded.
- The freight total has no unit in the source, so it was not recorded as a row.

## Money left out

- Passenger revenue is labelled million euros, for years when the guilder was in use. From 1963 to 1996, in every year with figures except 1978, the domestic and international parts add up to about 2.2 times the printed total. In 1978 and 1997 they match (1997 within 1 million).
- The source does not explain this. No revenue is recorded. The check removed the 1997 total (1,026) because it jumps from 441 in 1996 while the parts barely move, so it is not on the same basis. The printed figures are quoted in the summaries.
- 1978 and 1979 print the same two parts (314 and 34), so 1978 was not recorded either.

## Totals checked

- Domestic freight by kind against the printed total: 1983, 1984, 1986 and 1988 match. 1985 adds up to 5,527 (printed 5,528), 1987 to 5,177 (printed 5,178), 1989 to 5,031 (printed 5,029).

## Differences from rows already held

- 1940: this table has 95 million passengers and 3,314 km. ACCT-312-031 has 62.3 million and 3,336 km for Netherlands Railways.
- 1981: 9,177 million passenger-kilometers here, 9,230 million in ACCT-081-019.
- Network length differs from batch 235 in 1965, 1972, 1973, 1975 and 1980. Batch 235 may use another counting date; this was not checked.

## Gaps

- Switzerland: no rows. Historical Statistics of Switzerland (hsso.ch) is under a non-commercial, share-alike licence, so its tables were not used. Its home page and one table page were opened by WebFetch to read the licence and contents. The Federal Statistical Office is on admin.ch, which is banned here.
- Belgium: no rows. Statbel was not searched: the reading budget ran out on the Dutch table.
- No fares, pay or operating costs were found in the columns read.

## After the check
- 122 records kept, none removed; the 1997 passenger revenue figure was taken out. `tools/build.py` must not be rerun for this batch from the old data file.
