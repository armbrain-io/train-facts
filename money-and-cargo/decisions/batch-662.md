# Batch 662: Sweden 1978-1990 and Norway 1975-1983, from the two national statistics offices

Sources and licences (checked 2 January 2027)

- Statistics Norway, historical statistics tables 20.26 and 20.27 (ssb.no). The licence page, https://www.ssb.no/en/diverse/lisens, names Creative Commons Attribution 4.0 (CC BY 4.0). Photos are excluded; none were used.
- Statistics Sweden, Statistical Yearbook 1985 (table 168) and 1992 (tables 165, 166 and 232), page scans at share.scb.se. The terms page, https://www.scb.se/about-website, names Creative Commons Attribution 4.0 (CC BY 4.0), not CC0 as the brief expected. It says special rules may apply to statistics another government agency is responsible for. The railway tables name Statens järnvägar (the state railways) as their source but are printed in Statistics Sweden's own yearbook.
- Both licence pages were read through a fetch tool, not in the browser.
- Trafikanalys: no reuse terms were found in one search, so nothing from it was used. Bane NOR was not searched.

Choices

- Years already in the dataset were left out: Norwegian State Railways accounts 1980-1982 and 1984-1994 and Ofoten ore 1980-1982 and 1984-1994 (batch 387), Swedish State Railways 1978, 1980 and 1983 (batch 233).
- Sweden 1990 traffic was left out. On the scan the year heading and the passenger figure for all railways are damaged and cannot be read. Nothing was filled in.
- The damaged 1990 passenger figure is shown as "..." in the quotes for all Swedish railways.
- Passenger figures up to 1983 include local ferry traffic; those from 1984 do not. Each summary says so. The two runs should not be joined without that warning.
- Ton-km are entered as shipments of "all goods", because the accounts have no column for them.
- Prices are averages for the middle of December. Petrol is leaded 93 octane for 1984 and 1985 and unleaded from 1986, as note 10 says. Heating oil is a consumer price, filed under fuel.
- The price table also points to notes elsewhere in the yearbook (Tabellanmärkningar). They were not read.
- The price table prints ", kr" with no full stop, which the build tool's money check does not know. The tool was run with that one extra mark; the shared tool was not changed.
- The Norwegian tables are headed "Jernbaner" (railways). They include 16 km of private line and name the state railways as source.

Checks

- Goods tons times average haul agree with the printed ton-km for every Swedish year within rounding, except state railways 1989: 18,539 million ton-km over 54 million tons is about 343 km, and the table prints 338.
- Line length: standard plus narrow gauge equals the printed total for every year 1979-1989 except 1982 (11,864 and 502 add up to 12,366; the table prints 12,362).
- Norway 1980-1991 in table 20.27 was compared by eye with a few batch 387 rows. Passengers agree; goods tons differ slightly in places (1980: 31.3 million here, 31,141 thousand there).

Gaps

- No revenue, costs, fares or railway pay were found in the tables read, and no goods by kind for Sweden.
- Nothing after 1990 was added. Research stopped at the reading limit.

## After the check
- 116 records kept, none removed or changed; the checker read the back-of-book notes to the price table and nothing there changes a row. `tools/build.py` must not be rerun for this batch from the old data file.
