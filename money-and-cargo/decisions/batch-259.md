# Batch 259: Germany and France, 2000 to 2026

## Choices

- German cargo by kind comes from the 2018 edition of the yearly rail statistics, which covers earlier years too. Its cover allows reuse, also of parts, if the source is named. Years taken: 2000, 2008, 2009 and 2018.
- Cargo groups changed after 2010, so 2018 rows cannot be compared with older rows by name. The table also marks the change from 2017 to 2018 as not meaningful.
- Totals in brackets for 2000 to 2003 are the office's corrected totals. They are used in the accounts rows, and the summaries say so.
- Accounts are by calendar column as printed. The Deutsche Bahn booklet does not state a year-end on the pages read, so that field is empty.
- Deutsche Bahn rows are only for years not in batch 118 (2006, 2007, 2011, 2013, 2015).
- SNCF pay by job: the page says the values were worked out in 2016, while the file name says 2012-2015. The year is set to 2016 and each summary gives both. The spelling "Millieu" is the source's.
- SNCF pay data is under the Open Database License (ODbL), which asks for attribution and for shared databases built from it to keep the same licence.
- SNCF on-board fares: the three already in batch 029 were left out.

## Sources skipped

- German rail statistics for 2000 (first lead): the inside cover says that sharing even parts of it through electronic systems needs prior consent. Only its opening pages were seen and nothing was taken from it. The figures for 2000 come from the 2018 edition.
- No site refused the browser and no human check came up.

## Totals checked

- Cargo 2008: parts 371,300, printed 371,298. 2009: 312,089 against 312,087. 2018: 354,431 against 354,430. The source says rounding causes such gaps.
- Cargo 2000: parts 294,162, printed total 299,100 (309,380 corrected). The office says it could not correct the cargo kinds.
- German income 2000 to 2003: passengers plus freight equal the total each year.
- Passengers 2001 and 2009: long-distance plus regional differ from the total by 1 million.
- Deutsche Bahn 2015: the lines add up to the printed operating result.

## Gaps

- No everyday prices, track charges or shipments between named places. No French accounts or cargo in this batch.
- No freight rates, and no game note for Germany in the 2010s, after the removal described below.

## After research: SNCF pay removed
- The 15 SNCF pay rows (WAGE-259-001 to 015) and the note resting on them were removed before publishing. The data is under the Open Database License, which would put share-alike conditions on this public dataset. Do not add them back. IDs are not reused.

## Independent check
- Every figure left in the batch was compared with the page image of its source. No figure was wrong. One quote was wrong (income from passengers in 1999, 5 048 not 5 068).
- The country quote for Deutsche Bahn rows now comes from printed page 6 of the booklet, which prints passengers "in Deutschland".
- Removed: the 11 rows from the German rail regulator's 2019 market report (RATE-259-001 to 007, FARE-259-012 to 015) and the game note resting on them. The report prints no reuse notice. The regulator's website notice puts only xls, xlsx and csv data under an attribution licence and asks for prior written consent for further use. The same page also names a Creative Commons licence that allows no changed versions. Do not add these rows back without consent. IDs are not reused.
- The 2018 rail statistics print on the cover that copying and sharing, also of parts, is allowed if the source is named.
- The imprint of the Deutsche Bahn booklet (printed page 40) has no reuse terms.

## Later: German rail regulator reports
- Rows taken from the Bundesnetzagentur market reports were removed (batches 118 and 259). The reports print no reuse notice and the regulator's website notice (https://www.bundesnetzagentur.de/DE/Service/Impressum/start.html, read 2026-12-26) asks for written consent beyond its open data files. Its press releases were kept. The rows are in the git history if that reading is judged too strict.

## After the check
- 69 records kept; 26 removed for licence reasons (15 SNCF pay, 11 from the regulator report). `tools/build.py` must not be rerun for this batch from the old data file.
