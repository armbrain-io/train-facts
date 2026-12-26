# Batch 118 - Germany, 1970 to 2019 (West, East and reunified)

- Sources, all read from page images: West German statistical yearbooks 1977, 1981 and 1990 and the East German yearbook 1989 (Mannheim University Library, one PDF per page), the 1995 annual rail statistics (Fachserie 8 Reihe 2, statistischebibliothek.de), Deutsche Bahn's facts and figures booklet 2014, the rail regulator's market reports 2017 and 2019, and printed papers 18/3266, 18/3580 and 19/14950 of the German parliament.
- The page fetcher opened at least one page of every yearbook and each of the other documents. It was not run on every single yearbook page: the title pages and 1990 pages 287-289 were opened in the browser only.
- Money: Deutsche Mark and Pfennig (1970-1995), East German Mark (1970-1988), euros (2005-2018). Nothing was converted. The 1994 BahnCard price in euros is the converted figure of the paper itself and is only named in a summary.
- Freight charges and fares are yearly averages of listed rates. The pages do not say published, paid or average for the kind of rate, so rate_kind is empty. The regulator's income per tonne-kilometre and passenger-kilometre is income divided by traffic; the summaries say so.
- The price tables do not name the railway, so the railroad field says "railways in West Germany without Berlin".
- For a return fare the distance is the length of the route named in the table.
- 1975 is used for freight in the 1977 yearbook because the 1976 column was cut off at the zoom used; those quotes end in "...". The passenger table was read to its last column.
- Bundesbahn rows hold passenger and goods income only; the tables print no total and no costs for the railway, so revenue, cost and result are empty. Route length is the length owned at the end of the year.
- Deutsche Bahn rows: rows for 2005 to 2010 are on the right-hand page of a double page, the row names are on the left-hand page (PDF pages 32 and 34).
- East German pay is for all state-owned transport, not railways alone. Both the job and the summary say so.
- Train driver pay from paper 18/3580 is a range with no year printed, so year is empty and the two ends are two rows.
- The BahnCard 50 price is stated in the members' question, not in the government's answer. The summary says so.
- A scratch wrapper added the money marks DM, Pf, Mark and cent to the build script. The script was not changed and no check was switched off.

- Links to a page inside a longer PDF were mostly opened with an extra ?n=2 before the # to force a reload, or reached from the page beside it with the arrow key; the saved links leave that out. A checker should load each saved link once.

## Totals checked
- West Germany 1979: the ten distance bands of each row used add up to its total within 3 thousand tonnes; the total row is off by 1.
- West Germany 1988 and Germany 1995: the parts of each row used add up to its total within 0.3 thousand tonnes. All 52 kinds of goods in 1988 add up to the printed 299,021.5; the 11 groups in 1995 come to 318,168.6 against 318,168.8 printed.
- East Germany 1980 and 1988: all kinds of goods add up to the printed totals. For 1970 they come to 218,554 against 226,416 printed; note 4 says totals for 1960 to 1975 include goods brought in by ship and not split by kind.
- 1995 income: 8,895 + 7,671 is 1 million below the printed 16,567. Printed figures kept, said in the summary.
- Deutsche Bahn 2014: the lines add up to the printed operating result.
- Regional trains 2012 and 2016: subsidy plus market income gives the printed sum.

## Skipped
- epflicht.ulb.uni-bonn.de (market reports 2015 and 2019): the browser offered a download instead of showing the page, so nothing was read there. The regulator's own site showed the 2019 report.
- 1989 East German yearbook p. 217 (passengers): the page did not finish loading twice. Not used.
- 2017 report p. 25, railways not owned by the federation: the years under that chart were not in view, so no row.
- 1977 yearbook, wheat: the note mark could not be read safely, so no row.
- Papers 8/3649, 13/2130, 13/5369, 14/9053, 16/7678 and 18/3398 hold no fares, rates or pay in money.
- No site refused the page fetcher or the browser, and no bot check was met.

## Gaps
- Little for the 1990s beyond 1994-1995, no fares or freight rates between 1990 and 2011, no West German railway pay, no accounts for the East German railway.

## Independent check
- All 117 records were compared with their source pages again; every number, year, unit and currency matched. No record was removed. All page links into longer PDFs open at the cited page.
- Changes are in batch-118-check.csv: missing footnotes added to summaries, a footnote mark restored in eight year quotes, and four game notes tightened.

## After the check
- 117 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.

## Later: German rail regulator reports
- Rows taken from the Bundesnetzagentur market reports were removed (batches 118 and 259). The reports print no reuse notice and the regulator's website notice (https://www.bundesnetzagentur.de/DE/Service/Impressum/start.html, read 2026-12-26) asks for written consent beyond its open data files. Its press releases were kept. The rows are in the git history if that reading is judged too strict.

## Later: reuse notice of the German statistics office
- 1995 rail statistics (Fachserie 8 Reihe 2) (FS-8-2-J-1995.pdf), page 2, read 2026-12-26: "Alle Rechte vorbehalten. Es ist insbesondere nicht gestattet, ohne ausdrückliche Genehmigung des Statistischen Bundesamtes diese Veröffentlichung oder Teile daraus für gewerbliche Zwecke zu übersetzen, zu vervielfältigen, auf Mikrofilm/-fiche zu verfilmen oder in elektronische Systeme einzuspeichern." Do not use this edition.
- Removed: 8 records and their facts (53 fact rows in all), 1 game note, 1 lead. Now 97 records kept. Lines above that describe these editions are history. `tools/build.py` must not be rerun for this batch from the old data file.
