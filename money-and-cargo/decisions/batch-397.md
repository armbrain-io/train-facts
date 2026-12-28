# Batch 397 - Thailand (Siam), 1901 to 1979

## What was used
- German statistical yearbooks of 1930, 1932, 1937 and 1938 (Mannheim University Library, one PDF per page): Siam's state railways for 1926/27 to 1929/30 and 1931/32 to 1934/35. The notes page of each volume was opened.
- German federal statistics office country report on Thailand, 1982: railway income, traffic and tons by cargo. Printed notice, page 3: "Nachdruck - auch auszugsweise - nur mit Quellenangabe gestattet" (reprint, also in part, allowed only with source credit). The hosting library says: "Die Vervielfältigung und Verbreitung, auch auszugsweise, ist mit Quellenangabe gestattet."
- The Kingdom of Siam (Siam Ministry of Agriculture, 1904, archive.org): state railway traffic for 1901/02 and Bangkok tram fares.

## Choices
- Years that run from April to March are written as printed, for example 1926/27.
- The 1937 and 1938 yearbooks print the money as "Bath"; it is recorded as baht and the summaries say so.
- The 1982 table is headed rail traffic only. The report's text (page 58) calls them the state railways, so that name is used.
- Railway income for 1970 is printed as 935.1 million baht here and 949.4 million in batch 123 (World Bank). Not added as a new row; the difference is not explained on the pages read.
- The tram fares have no date on the page, so the year is empty.

## Checks
- Income less costs equals the printed surplus in all eight yearbook rows.
- Passenger, goods and other income add up to the printed total for 1975 to 1979.
- The build script was run through a small wrapper that knows the baht sign, "Bath" and "atts", and that checks German cargo, item and job names against their English versions. tools/build.py was not changed.

## Changed by the independent check
- Country report 1985: all rows and facts removed (minimum pay, loaders' pay, shop prices, railway results 1980 to 1983, line length 1977 and 1978). Its printed notice makes a voucher copy a condition: "Nachdruck - auch auszugsweise - nur mit Quellenangabe unter Einsendung eines Belegexemplares gestattet"; in English "subject to acknowledgement of the source and submission of a voucher copy". The hosting library's own notice asks only for source credit.
- Yearbooks 1939/40 and 1941/42: their prefaces say they were issued for official use only ("nur zum Dienstgebrauch", "nur für den Dienstgebrauch"). 1934/35 was moved to the 1938 yearbook, which prints the same figures. 1935/36 and 1936/37 were removed because no openly published volume was found for them.
- Tons for 1933/34: 1.17 million in the 1937 yearbook, 1.16 million in the 1938 one. Both kept.
- The yearbook years 1930, 1932, 1937 and 1938 were confirmed from their prefaces. The title page of The Kingdom of Siam shows 1904, and its front page says "There are no known copyright restrictions in the United States on the use of the text."

## Skipped
- Country report 1990: its notice forbids copying and storage without permission. The 1993 edition was not opened.
- worldbank.org and nso.go.th: not opened, as asked.
- The word search inside The Kingdom of Siam failed with a software error. Some page images were cut off while loading and were left, except page 234, which loaded on a second try.
- State Railway of Thailand and Thai government pages were not searched: the reading budget was used up.

## Gaps
- Nothing for 1893 to 1900, 1902 to 1926, 1930/31, 1935 to 1949, or after 1979. No freight rates, no railway passenger fares, no pay and no shop prices.

## After the check
- 40 records kept, 29 removed (the 1985 German country report makes a voucher copy a condition; a 1939/40 yearbook is marked for official use only). `tools/build.py` must not be rerun for this batch from the old data file.
- Correction: ACCT-397-010 and 011 restored (42 kept, 27 removed). A wartime "official use only" marking is not a ban on reuse; batch 312 decided the same.
