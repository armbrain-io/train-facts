# Batch 040 - Japan, 1920 to today

- Sources used: an American economic study of 1931 that prints Japanese official figures (Digital Library of India scan on archive.org), the 1948 National Railways Fares Act on the House of Representatives website, four transport ministry white papers (1965, 1971, 1981, 1982), a JR Freight news release of April 2026 and JR Central's 2025 data book. Every figure was read on the page itself.
- Money is yen. One fare row uses sen (100 sen to the yen). One average fare is in US cents, as the American book prints it. Large sums keep the printed unit: thousands, 100 millions or billions of yen.
- Years: the 1931 book prints split financial years (1928-29) and these are kept, against the usual preference for the ending year. Japanese sources print era years (Showa 45); the year column gives the matching western year (1970) and the quote keeps the era year. JR years are as printed. None were moved to the ending year.
- Because era years, Japanese names and loss marks do not match the western year, English name and minus sign, rows from Japanese pages use the "words" setting, which turns off part of the build check. To make up for it the data file ran its own check that every Arabic number stands in its quote. The two fares per kilometre are in Japanese numerals and were checked by eye.
- The 1948 freight table gives rates by goods class only, so the cargo column says "goods class 1", "6" or "11". The list of which goods fall in which class was not found. Four distances were taken out of a longer table.
- The 1948 law was published on 7 July 1948 and was to start within 20 days. The exact start date is not on the page.
- National railway accounts: rows for 1955-1965 and 1971-1981 show spending before depreciation; rows for 1969 and 1970 come from another table where cost includes depreciation. They should not be compared directly.
- Power and repair costs include pay of staff in that work, by the note under the table.
- Factory wages of 1929 stand in for railway pay, which was not found.

## Totals checked

- National railways, all years recorded from 1955 to 1981: income parts, spending parts and net results add up. This also settled blurred digits. The 1969 and 1970 accounts add up too.
- National railway freight, 1964: the ten product groups and dangerous goods add to 180,826 thousand tons, but the table prints a subtotal of 183,995. The same table adds up for 1963, and the printed percentages agree with each 1964 line, so the lines are kept and the subtotal is not used.
- The same page gives total freight for 1964 as 206.74 million tons in the text and 206.61 million in its first table. The product table totals 203,332 thousand. No total is recorded.
- JR Freight 2025: container lines add to 18,914 against 18,918 printed, wagon-load lines to 8,366 against 8,368. Rounding.
- Private railways, 1928-29: 3,689 miles in one table, 3,575 miles in the text of the same book. The table figure is used and the other is in the summary.
- Total length, 1928-29: 12,198 miles in the text, 12,199 in the table.

## Sites skipped

- The Japan Year Book scans on archive.org (1930 volume opened; others from the same uploader): the page footer shows they came from HathiTrust, which this project does not use. Nothing was taken.
- Pomeranian Digital Library (pbc.gda.pl), Financial and Economic Annual of Japan 1931 and 1934: refused the browser (error 403). Copies of its files on archive.org were not used.
- Kobe University newspaper clippings: the site's rules bar automated reading of the article scans and text. One article page was opened before this was known. Nothing was taken.
- Hitotsubashi University data repository: scans only download and could not be read in the browser. In leads.
- Miyako city plan for the Sanriku Railway: the pages needed did not load in time. In leads.
- JR Central 2025 fact sheets: page not found at the address the search gave.
- No sign-in or human check was met.

## Gaps

- Nothing for the 1930s, 1990s and 2000s, so no game notes for those decades. The 1940s have only the 1948 law, and the 1950s only 1955.
- No railway pay, no everyday prices, no rural third-sector line, no freight rate by named cargo.

## After the check
- All 93 records kept; 52 changed (quotes, summaries, translations). `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.

## Moved to batch 401 (28 December 2026)
- 9 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
