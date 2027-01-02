# Batch 686 - Finland rail totals 1975-2025 (Denmark not reached)

## Source used
- Statistics Finland, StatFin table 12md "Historical overview, 1862-2025", Railway statistics. Checked 2027-01-02. Licence: the terms-of-use page (https://stat.fi/en/about-us/get-to-know-statistics-finland/legislation/terms-of-use) names CC BY 4.0, source to be named. The check read that page on screen and confirmed it.

## Choices
- The table has 1975, 1980, 1985 and every year from 1990. Years in between are not in it.
- 2005 and 2024 are left out because batch 439 already has them; its figures agree with this table.
- One accounts row (journeys, freight tonnes, line length) and one shipments row (tonne-km) per year. Passenger-km are in the accounts summary.
- Length of line is in kilometres: the unit is in the table's About table > Unit panel, not in the column heading. The documentation page (https://stat.fi/en/documentation/documentation-of-statistics/rtie) says the data cover the entire Finnish railway system and that length of line leaves out sidings. The railroad field names the statistics, not a company.
- The table's footnotes mark no breaks in series. The documentation page says definitions have changed over the years, without saying which. The 5 November 2026 correction was to quarterly table 12ra, not this one (read through a fetched summary).
- The table gives no breakdown, so there are no parts to add up. Tonne-km were divided by tonnes only as a typing check.
- Game notes are medium confidence: the table shows rises and falls but no causes.

## Sites skipped
- api.statbank.dk, www.statbank.dk and the yearbook files on www.dst.dk: on 2027-01-02 the fetcher could not read their robots rules, so nothing was fetched and the browser was not tried. One or more may work another day.
- Statistics Denmark's licence, from its API help page (stored copy): "This corresponds to the licence named Creative Commons, CC 4.0 BY."

## Gaps
- Denmark 1980s and 1990s: still no rows. No revenue, costs, fares, pay or goods by kind for either country: research stopped at the token limit. See leads-686.csv.
- 74 rows, under the 80 to 130 asked for; not padded.

## After the check
- 74 records kept, none removed; unit and coverage added to summaries. `tools/build.py` must not be rerun for this batch from the old data file.
