# Batch 435 - Norway 1989 to 1995 and Sweden (figures produced in 2024): railway pay by job

- Result: 77 pay rows and 3 game notes. 74 rows are for the Norwegian State Railways (Norges Statsbaner), 3 for Swedish train drivers.
- Norway: Statistics Norway's book on state employees' pay for October 1989, and its yearly wage statistics for 1992 and 1995. Every number was read on the page image.
- Sweden: Statistics Sweden's salary search page for train drivers.

## Terms
- Statistics Norway: its licence page (www.ssb.no/en/diverse/lisens) puts the website's content under Creative Commons Attribution 4.0. The page does not speak of old scanned books by name; they are hosted on the same site. The pages opened show no ban on reuse. Credit: Statistics Norway.
- Statistics Sweden: its terms page (www.scb.se/om-scb/om-scb.se-och-anvandningsvillkor) puts open data in the statistical database under CC0 and all other material on the site, such as the salary page, under Creative Commons Attribution (CC BY). Credit: Source: Statistics Sweden.

## Choices
- Amount: the average (mean) gross pay for a month of full-time staff, men and women together. It is basic pay plus fixed and variable supplements. Casual overtime is printed beside it and is not in the total; it is in the extras and the summary.
- The 1993 and 1994 rows are basic pay only, for all staff together. They come from a table in the 1995 book and must not be compared with the other totals.
- English job names follow the English printed in the books. Where that is odd or missing, a plain translation is used and the printed English is named.
- The service totals for cleaning, shed, engine, ticket and motor traffic were left out because one job makes up most of each. So was the travel bureau.
- Motor vehicle drivers are kept: they are State Railways staff, but drive on roads.
- Sweden: the page says only that the statistics were "produced in 2024". It does not say which year the pay is for, so the checker emptied the year. The country quote now comes from the salary page itself.
- Train and tram or bus drivers of other jobs on the Swedish page are not railway jobs and were not used.

## Totals checked
- Basic pay and both supplements were added up for every row. Most match exactly or within 1 krone; the 1989 book says roundings cause this.
- Three 1995 rows do not add up, even on a second look at high zoom: skilled track workers (22 short), track foremen (200 short) and shunters (442 short). The printed total is kept and the summary says so.
- 1995: engine drivers and senior ticket collectors show very small variable supplements (78 and 224) against 5,064 and 3,998 in 1992. The pages read do not explain it. The summaries warn that the lower totals are not proof of a pay cut.
- The 1989 book says monthly totals cannot be compared from 1988 to 1989.

## Skipped
- Japan: the pay tables by occupation for other years are spreadsheets only. The page fetcher could not read one and the browser does not show them.
- Sweden 2014 to 2022: the database table was opened, but its data address starts a file download instead of showing the figures. Left as a lead.
- Swedish yearbooks 1993 to 1998, Norway 1980 to 1988, 1990, 1991 and 1994: not opened in the browser; see the leads.
- Denmark, Finland, Austria and the Netherlands: not searched, the reading budget ran out.
- No site refused. No sign-in and no human check was met.

## Independent check
- All 77 rows were compared with the page images or, for Sweden, the page itself. No pay figure or head count was wrong. Changes are in batch-435-check.csv.
- The three 1995 rows that do not add up were read again at high zoom; the digits are as recorded.
- The 1992 and 1995 books define variable supplements in the same words: as a rule one twelfth of the yearly value. No page read says the column changed meaning, so the fall for engine drivers and senior ticket collectors stays unexplained.
- The 1989 book counts variable supplements paid in October and earned in September, so 1989 is on a different basis from 1992 and 1995.

## After the check
- 77 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
