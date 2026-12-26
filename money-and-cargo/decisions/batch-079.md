# Batch 079 - Japan, 1872-1919 (second pass)

- Sources, all read from page images on archive.org: the Department of Finance's Eighth Financial and Economic Annual of Japan (1908), the government handbook of 1904, a 1915 university study of nationalization, The Japan Year Book 1906 and The Japan Year Book 1915.
- Years are written the way each source prints them: "1904-05" in the 1908 annual, a single year in the 1904 handbook and 1915 study (there "1907" means the financial year that began in 1907).
- "State Railways", "Private Railways", "Government railroads" and "State Railroads" are groups of lines, named as printed. Named private lines for 1906-1907 are averages in yen per mile of line per day, not yearly totals.
- All money is in yen, sen or rin as printed. No source page read here says whether it was silver or paper, so nothing is said about it.
- The 1906 passenger, goods and parcel tariff has no date of its own. The year is left empty.
- The 1906 goods tariff heading says "per Mile per Ton", but its 3 to 7 rin are far below the government's own average of about 20 rin per ton-mile. The weight unit is left empty. The Sanyo, Kwansai and Kyushu rows use unclear ditto marks and are not recorded. The last parcel figure, "1.03" under a sen heading, is not recorded either.
- Wages are averages by trade, not railway pay. Prices are market averages.
- In the 1908 annual 3 and 8 look alike. Values that could be read both ways and could not be checked by adding up were left out where noticed.
- Batch 039 already has 1887, 1899 and 1902 for government and private lines, so those years are skipped.

## Totals checked

- 1908 annual: earnings, expenses, net and mileage for the years used add up. Traffic and receipts add up, and receipts divided by miles gives the printed averages. The named lines' parts add up within one hundredth of a yen.
- 1904 handbook: goods tons and receipts for 1891, 1893, 1898 and 1901 add up. The printed 1891 average of 2.69 sen per ton-mile does not match its own table (2.73), so it is not used.
- 1915 study: revenue less expenses equals income for the years used. 1909 is 100 yen out and is not recorded. The last row is printed "1901" but follows 1910, so it is not recorded.
- The handbook and the 1908 annual print different private earnings for 1895, 1897, 1898 and 1899. None of those years has an accounts row.

## Sites and scans skipped

- The Japan Year Book scans for 1910, 1918 and 1919-1920 on archive.org carry the footer "Digitized by Google / Original from" a university, the mark used on HathiTrust scans. One page of each was opened, the mark was seen, and nothing was taken from them. Other years uploaded in the same series were not opened.
- The 1915 railway guide carries the same footer (Cornell University). One page was opened and nothing was taken. Batch 039 uses this scan, so its rows may need a second look.
- No site showed a human check.
- The page fetcher answered "server error", not a refusal, for three page images on archive.org. The same pages open in the browser. Archive.org's catalogue pages work in the fetcher.

## Gaps

- Nothing for 1909 onwards. The 1915 study does run on, but its 1909 row is 100 yen out, its 1910 result is already in batch 039, and its last row has a misprinted year.
- No railway staff pay, water or rail prices, and no tonnage by commodity.

## After the check
- 107 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Wage rows moved (26 December 2026)
- The general-trade and farm day pay rows were not railway pay. They are now everyday prices in the costs file (new COST numbers; the WAGE numbers are retired).

## Wage rows moved (26 December 2026)
- The general-trade and farm day pay rows were not railway pay. They are now everyday prices in the costs file (new COST numbers; the WAGE numbers are retired).
