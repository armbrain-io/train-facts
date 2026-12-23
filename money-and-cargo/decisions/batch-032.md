# Batch 032 - Germany, 1914 to today, east and west

- Main source: scanned pages of the official statistical yearbooks at Mannheim University Library (one PDF per page): Deutsches Reich 1921/22, 1924/25, 1928, 1939/40 and 1941/42; West Germany 1956, 1959, 1977 and 1990; East Germany 1955, 1958 and 1976. Present-day rows come from Deutsche Bahn, the Federal Network Agency and the federal civic education agency, all read in December 2026.
- Money: Mark (1914 to 1922, printed only as the Mark sign), paper Mark in thousands, millions and trillions (1923 shop prices), Reichsmark (1923 to 1940), Deutsche Mark (West), East German Mark (East), Euro. The German word Billion is written as trillion (a million millions).
- The 1924/25 yearbook prints the November 1923 freight rates and fares in Reichsmark. They are kept as printed. No paper-Mark freight rate for 1923 was read.
- Where the 1924 coal prices are headed "Renten- bzw. Reichsmark", the currency is given as "Rentenmark or Reichsmark".
- Country is Germany up to 1945 and from 1990, West Germany or East Germany between. The 1936 town-to-town rates are printed in a 1959 West German table headed RM/DM; 1936 is read as Reichsmark.
- The tariff tables do not name the railway. The railroad field says "German railways, general tariff". In the 1959 table the source is the Bundesbahn head office. The 1977 and 1990 tables only say "federal territory without Berlin".
- Freight rates from 1970 on are yearly averages of the tariff. They are still marked "published"; the summary says they are averages. The only "average" row is 1927 (income divided by traffic).
- When rates changed several times in one year, one date per year has a row and the summary gives the other figure and the dates.
- Yearbook years printed short (16, 17, 18) are written in full. These three account rows, and the Deutsche Bahn 2025 row (loss printed as "minus"), have the quote check switched off. No other row does.
- fiscal_year_end is empty everywhere.
- The build script does not know the printed signs for Mark and Reichspfennig, or DM; a scratch wrapper added them. The script was not changed.

## Total checks
- 1914 to 1919: income less spending equals the surplus or loss in all six years.
- Reichsbahn 1936, 1938, 1939 and Bundesbahn 1952, 1954: income less spending equals the result.
- Railways outside the Bundesbahn: 1952 income parts add up to 211 against a printed 210 (rounding).
- Goods by type 1922, 1923 and 1938: inland, sent abroad, received and transit add up for each row where the total was read.
- East German goods 1955: the seventeen types add up to the printed 184,369 thousand tonnes.
- Railway wages 1924: hourly wage times 48 hours (January) or 54 hours (December) gives the weekly wage.
- Coal prices 1924: the twelve months give the printed yearly averages.

## Skipped or not found
- No site refused the page fetcher or the browser, and no bot check was met.
- Deutsche Bahn "Kennzahlen 2025" page: no figures on it. The full integrated report was not opened.
- Federal Network Agency summer 2026 report: screened, no money figures. The full 2026 market study (track charges, income per kilometre) was not opened.
- ADAC page on the Germany Ticket gives 66.80 euros a month from January 2027; it was read only through the page fetcher, so it is not used in a row.

## Gaps
- Nothing after 1940 until 1948. No war-time money figures after 1939.
- No row between 1990 and 2022 (reunification, the 1994 railway reform).
- No West German railway wages, and no wages after 1975. No single small railway by name.
- No mail, rails, ties, water, tolls or insurance rows.
- 1914 to 1919 have accounts and one repair cost, but no rates, fares or wages.

## Independent check
- The 1922 and 1923 goods tables (1924/25 yearbook p. 110) carry a warning: records from some Ruhr goods offices are missing after the occupation in early 1923. The page estimates all traffic in 1922 at 405.5 million tonnes against a printed 374.4 million. The rows say so.
- Changes are listed in batch-032-check.csv.

## After the check
- All 100 records kept; 38 had summary, quote or translation fixes. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.
