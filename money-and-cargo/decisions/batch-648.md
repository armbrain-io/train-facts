# Batch 648: Soviet railway traffic by cargo and year, 1965-1989

Traffic figures only. No freight rates, fares, pay, costs or money accounts were found in the pages read, so those files are empty. The years 1918-1964 are not covered by this batch.

## Sources used
- "Soviet Economy in the 1980's: Problems and Prospects, Part 1", papers submitted to the Joint Economic Committee, US Congress, US Government Printing Office, 1983 (archive.org item sovieteconomyin101unit). Scan images read: title page (n2), transmittal letters (n4) and printed pages 219-222 (n236 to n239) and 224-226 (n241 to n243).
- Licence: the details page shows no licence line and does not name HathiTrust; the item record gives NOT_IN_COPYRIGHT.
- "USA/USSR: Facts and Figures", US Bureau of the Census with the USSR State Committee on Statistics, 1991 (census.gov PDF), pages 7-1 to 7-4 (PDF pages 85 to 88). The book notes that some private-source data in it is copyrighted; the USSR tables used here show no such mark. The title and date come from the PDF text, not from a scan of the title page.

## Choices
- Table 2 gives ton-kilometers, tons originated and average haul for nine cargo groups. Every ton-kilometer figure is a row. Tons are a row only where no earlier batch had that cargo and year; the other tons and all average hauls are in the summaries.
- The Table 1 years 1982-84 are interpolated estimates and 1985 is a target, so they were left out. The 1981 figure is kept because the source note calls it a result.
- Accounts rows here hold traffic, not money. Census freight tonnages for 1987 and 1988 (4,067 and 4,116 million) differ from batch 069 (4047.2 and 4103.0 million tonnes). Both are kept.
- The census book prints the same ton-kilometer figures as billions in Table 7.1 and as millions in Table 7.2. The billions are used, and the committee volume prints billions for 1970, 1975 and 1980 too.
- Rail passenger traffic in the committee volume is headed long-distance: 265.4 billion for 1970 and 332.1 for 1980. The census book prints 273.5 and 342.2 for all public transport activity. Only the first series is in the rows.

## Totals checked
- Table 2: the nine groups add up to the printed total in every column of tons and ton-kilometers. Ton-kilometers divided by tons agree with every printed average haul within 2 km.
- Table 1: six common-carrier subtotals (1965, 1967, 1969, 1970, 1978, 1981) differ by 0.1 from the sum of their parts. All other lines add up.
- Table 6: every line adds up to its total.

## Sites skipped
- jec.senate.gov returned an error to the fetch tool for two documents, so it was not opened in the browser.
- archive.org item comparisonsofuni0000unit is marked access-restricted and was not opened.
- nber.org and cia.gov results were not opened.

## After the check
- 86 records kept, none removed; summaries now say rail only. `tools/build.py` must not be rerun for this batch from the old data file.
