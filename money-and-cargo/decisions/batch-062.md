# Batch 062 - Austria-Hungary, 1837 to 1918 (extra batch)

87 records after checking: 22 rates, 23 fares, 0 wages, 11 costs, 23 accounts, 8 shipments, plus 3 game notes. All figures were read from page images on archive.org (scans marked "Digitized by Google" or catalogued as such), none from machine text.

## Sources used
- Railway yearbook of the monarchy for 1868 (archive.org item bub_gb_qG7XAAAAMAAJ): one page of 1867 results per company, plus the 1867 account of the Böhmische Westbahn (p. 171).
- Statistical book of 1863 on Austrian railways 1858-1862 (bub_gb_M7pVAAAAcAAJ), p. 35, 50, 61 and the key to its columns.
- Österreichisches statistisches Handbuch, 19th year, 1901 (sterreichisches00zentgoog), p. 273-274: results of 1899 by group of railways.

## Choices
- Money: Gulden and Kreuzer up to 1867, Kronen in 1899. The 1863 book says its 1858 amounts were converted to österreichische Währung (Austrian currency). Neither 1860s table prints that name beside its figures, so the currency column says only Gulden or Kreuzer.
- Centner, Zentner and Meile are kept as printed and not converted.
- Rates and fares are averages worked out by the source (income divided by traffic), not tariffs. Rates are given per Centner and Meile where the source has it, otherwise per Centner. Fares are per passenger and Meile or per passenger.
- 1863 book: averages over 5 years are dated "1858 to 1862". Averages over 2 to 4 years have no year, because the table does not say which years. The columns per passenger-mile and per hundredweight-mile were not used: the last digits are too small to read safely.
- The cost table on p. 61 prints no money sign; p. 50 of the same book gives running costs in fl.
- Repeated marks (ditto) are left out of quotes with "...".
- Three rows are parts of a company also listed whole or separately: the south-eastern line of the State Railway Company, the Linz-Budweiser Bahn, and the Austrian network of the Südbahn. Do not add them to the company totals.
- "Year" is the year in the table's title. A financial year end is given only for Pressburg-Tyrnau, whose balance sheet date is on the page used.

## Checks and mismatches
- Income and cost parts were added up for all 18 company rows of 1867: they match the printed totals to within 2 Gulden. Averages were divided out again. Buschtěhrad freight is kept although 6.55 is worked out and 6.6 printed; its row says so.
- Not used because the division does not match: Süd-norddeutsche Verbindungsbahn freight (20.9 and 2.3 Kreuzer), Turnau-Kralup-Prager freight and fare, Theissbahn fare (2.82 printed, 2.88 worked out), Brünn-Rossitz fare per Meile (14.03 printed, 14.83 worked out) and freight (3.41 printed, 3.45 worked out; removed by the checker), Nordbahn fare per Meile (20.2).
- Nordbahn (1.72 Gulden) and Graz-Köflach (51 Kreuzer) fares divide only if military travellers are counted; this is said in the rows.
- Nördliche Staatsbahn, goods wagon repairs 1862: the sum and the figure per Bahnmeile do not agree, so only the passenger figure was used.
- 1899: steam tramway income parts add up to 2,123,866 but 2,323,866 is printed, so only the total is given. The printed net of local lines run for their owners does not equal income less expenses; that line was not used and the grand total has no net result.
- 1899 state railways: the money includes the Vienna Stadtbahn, the traffic table counts it separately, so traffic is left empty.

## Sites skipped
- dlib.si and repozytorium.biblos.pk.edu.pl timed out in the browser (biblos was tried twice). forschung.tmw.at refused the browser in batch 036 and was not tried again. econhist.lib.uni-corvinus.hu failed in the page fetcher and was left alone.
- The archive.org full-text search answered with an error, so pages were found from the contents lists.

## Gaps
- No wages: the 1912 locomotive crew pay is on dlib.si. No goods rates by kind. No Hungarian or Czech source could be used, only German ones covering lines in Hungary, Bohemia, Moravia, Galicia, Bukovina, Styria and Tyrol. Nothing for 1837-1857, 1868-1898 or after 1899.
- The Vienna yearbooks named in leads-036.csv were not opened in this batch; those leads remain open.
- Title pages of the 1868 yearbook and the 1901 handbook were not opened; names come from the library catalogue, the contents list and the foreword.

To rebuild: run tools/build.py, then the translation step. Do not rebuild after the checker has made fixes.

## After the check
- 87 records kept, 1 removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.
