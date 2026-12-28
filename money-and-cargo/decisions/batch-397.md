# Batch 397 - Thailand (Siam), 1901 to 1983

## What was used
- German statistical yearbooks of 1930, 1932, 1937 and 1939 (Mannheim University Library, one PDF per page): Siam's state railways for 1926/27 to 1929/30 and 1931/32 to 1936/37. The notes page of each volume was opened. The 1941 volume repeats the 1934/35 to 1936/37 figures.
- German federal statistics office country reports on Thailand, 1982 and 1985: railway income, traffic, tons by cargo, loaders' pay, minimum pay and shop prices. The page fetcher showed the reprint notices: 1982 allows reprint with source credit; 1985 allows it with source credit and asks for a voucher copy.
- The Kingdom of Siam (Siam Ministry of Agriculture, 1904, archive.org): state railway traffic for 1901/02 and Bangkok tram fares.

## Choices
- Years that run from April to March are written as printed, for example 1926/27.
- The 1937 and 1939 yearbooks print the money as "Bath"; it is recorded as baht and the summaries say so.
- The 1982 report does not name the railway. The name comes from the 1985 edition, whose 1975 figures agree with the 1982 ones after rounding.
- 1983 covers January to June only. The summary says so.
- Railway income for 1970 is printed as 935.1 million baht here and 949.4 million in batch 123 (World Bank). Not added as a new row; the difference is not explained on the pages read.
- Minimum pay is general pay, so it is in costs as an everyday price.
- The tram fares have no date on the page, so the year is empty.
- The 1985 report says provisional and estimated figures are mostly not marked as such.

## Checks
- Income less costs equals the printed surplus in all ten yearbook rows.
- Passenger, goods and other income add up to the printed total for 1975 to 1983.
- The build script was run through a small wrapper that knows the baht sign, "Bath" and "atts", and that checks German cargo, item and job names against their English versions. tools/build.py was not changed.

## Not checked
- Of the yearbook title pages only 1932 was opened; the other years come from the library's folder names. The title page of The Kingdom of Siam was not opened; its date comes from the archive's record and its introduction.

## Skipped
- Country report 1990: its notice forbids copying and storage without permission. The 1993 edition was not opened.
- worldbank.org and nso.go.th: not opened, as asked.
- The word search inside The Kingdom of Siam failed with a software error. Some page images were cut off while loading and were left, except page 234, which loaded on a second try.
- State Railway of Thailand and Thai government pages were not searched: the reading budget was used up.

## Gaps
- Nothing for 1893 to 1900, 1902 to 1926, 1930/31, 1937 to 1949, or after June 1983. No freight rates and no railway passenger fares.
