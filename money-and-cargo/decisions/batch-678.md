# Batch 678 - Austria, 2013 to 2023: rail passengers, goods by kind, tonne-kilometres, turnover and staff cost

Checked 2 January 2027.

- Licence: not CC BY 4.0. Statistik Austria's imprint (https://www.statistik.at/ueber-uns/aufgaben-und-grundsaetze/rechtsgrundlagen/impressum) lets anyone copy, spread and publish its content for commercial and non-commercial purposes if "STATISTIK AUSTRIA" is named, the content is reproduced correctly, and extracts or changes are marked as edited. These rows are extracts, translated and rearranged. Its open data portal has separate licence terms, which were not opened. The terms were read through a page reader, not on a page image.
- Sources: "Verkehrsstatistik 2018" (PDF pages 39, 40, 49, 75) and "Verkehrsstatistik 2023" (PDF pages 39, 40, 41, 54, 88). All figures were read on the page image.
- Earlier rows: batch 439 holds Eurostat turnover and staff cost for Austria for 2010 and 2023. No earlier batch used statistik.at for railway figures in these years. The build found no repeats.
- All money is in euros of its own year. No schilling figures were found in the pages used.

Totals:
- Goods by kind 2018: tonnes add to 105272 against 105271 printed; tonne-kilometres match. 2023: both columns match. The source warns of rounding differences.
- Freight by company 2018: tonnes match, tonne-kilometres add to 21997 against 21996. 2023: tonnes add to 92442 against 92443, tonne-kilometres match.
- Passengers and passenger-kilometres by company: both years match.
- Freight by direction 2018 adds to 105.3 million tonnes (total 105.271); 2023 adds to 92.5 (total 92.443). Quarters of 2023 add to 92.4.
- Germany 2018: 9.6 received and 7.7 sent make 17.3 against 17.4 printed.
- Train-kilometres were not recorded. The 2018 passenger train-kilometres appear to add to 113201709 against a total read as 113207709; this was not zoomed in to check.

Choices:
- "Inländisches Haupteisenbahnunternehmen" is kept as printed. The tables do not name the company.
- Staff cost per employee (Personalaufwand) sits in wages, marked as cost to the company and not take-home pay. The table does not print "per year", so the unit is per employee.
- Turnover per company is an average for the freight rail class H492. Turnover per worker was left out: 2017 counts full-time equivalents and 2022 counts people.
- The 2023 report says a small part of 2023 freight was estimated because reports were missing; each such row says so.
- The text for the first quarter of 2023 calls 23.5 million tonnes the "durchschnittliche" (average) volume; the four quarters add up to the year's total, so it is kept as that quarter's volume.
- Bars without printed values were not turned into numbers.

Gaps: 1990 to 2012, fares, freight rates, operating costs, and passenger railway turnover. Not used because no open licence was confirmed: the 1999 parliamentary answer with passengers for 1990 to 1997, and the ministry's "Verkehr in Zahlen 2011". No site refused access.

## After the check
- 95 records kept, none removed; 2 summaries reworded. Statistik Austria asks for its name and a note that the content was edited; the README source notice says so. `tools/build.py` must not be rerun for this batch from the old data file.
