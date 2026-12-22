# Batch 036 - Austria-Hungary, 1837 to 1918

91 records: 14 rates, 22 fares, 9 wages, 14 costs, 9 accounts, 23 shipments, plus 4 game notes. All figures were read from page images, none from machine text.

## Sources used
- Tariff of the Kaiser Ferdinands-Nordbahn in a Vienna almanac (catalogued by the library as 1845), p. 70-72, 76, 77.
- Vienna city statistical yearbook for 1891, p. 398, 400 (prices), 542, 544, 546 (goods by kind), and for 1914, p. 768.
- British Foreign Office report No. 513 (1899) on the Hungarian zone tariff, p. 6, 7, 9-11.
- New Zealand parliament paper I-6A of 1911, p. 171: pay on the Austrian and Hungarian state railways.

## Choices
- Country is Austria-Hungary on every row; the railroad name shows which half.
- Money: the 1840s fares are in Conventions-Münze (convention money). The goods table prints only "kr.", so its currency is plain Kreuzer. The yearbook prints fl. and kr. without saying österreichische Währung; the British report says Gulden, and crowns for the 1896 fares.
- The Nordbahn tariff prints no year, so year is empty on all its rows.
- Distances stay in the printed Meilen and are not converted; the page does not define the Meile.
- Prices printed "von - bis" are kept as ranges, lowest to highest.
- Wages are in British pounds as New Zealand's railway department gave them, with no year. The Hungarian half does not print the pay period, so per_unit is empty there. In the Austrian half "per annum" is printed only beside the raises of 1st class stationmasters; it is taken for the whole table.
- Accounts: operating cost is "Working Expenses"; sundry expenses are in the summary. The report prints no total income, so revenue is empty.
- Yearbook tonnes for 1891 print the decimal as a small last digit after a point (39.519.7 is 39,519.7). The table runs on to a facing page that was not opened; quotes end in "..." there.
- The State Railway Company did not record arriving goods by kind, as the table itself says.
- The title pages of the almanac and the yearbooks were not opened; their names and years come from the library's catalogue, and the tables print their own years.

## Mismatches
- All Hungarian rows used were added up: passengers, receipts, goods and expenses match the printed totals for 1891-1898. One average does not: for 1893 the report prints 5,857 Gulden of expenses per kilometre, but its own total and length give 5,845. The Vienna totals sent by the Aspang line and the State Railway Company also match.
- Mixed train, class III, Vienna to Hohenau (9 Meilen) prints 45 kr., less than the 48 kr. for 8 Meilen. Probably a misprint; that fare was not used.
- 1891 arrivals by Nordbahn print the same 3.117.0 for barley and malt and for manure. Neither was used.
- The Hungarian fare table prints class III express fares, but the text on the page before says expresses there have no 3rd class carriages. The fare was kept with a note.

## Sites skipped
- forschung.tmw.at refused the browser. dlib.si timed out. The Mannheim handbook pages gave "not found". They are in leads-036.csv where useful.
- digital.wienbibliothek.at first showed a page that checked the browser by itself; nothing was pressed or solved, and the site opened on the next visit.

## Gaps
- No rows for the 1850s, 1860s and 1870s, or for 1899-1910 and 1915-1918.
- No wages in kronen, no wages of drivers, firemen or guards. No accounts of private companies or the Austrian state railways. No rates after the 1840s tariff. No fares in Austria after the 1840s.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
