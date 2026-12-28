# Batch 391 decisions

- Area: Iran (Persia) and Afghanistan, 1880 to 1964.
- Sources: the US Army's official history of the Persian Gulf supply route (first printed 1952, marked public domain on archive.org); a British book on Persia, volume 1 (its archive.org record says "In Public Domain"); the report of the British Indian mission of 1904-1905 (expired government copyright); the West German country report on Iran of 1959 (reprinting allowed with a source credit).
- The archive.org copy dli.pahar.1254 of the same British book is marked non-commercial and was not opened.
- Wartime table (Table 5): every month and year row and every column was added up. All agree with the printed totals, except that the 1942 rows for all freight and for USSR supplies are 63,149 tons above their five months. The table's footnote explains this: that much went before August 1942.
- The table counts freight hauled north of Andimeshk only. "Persian civilian supplies" and the other groups follow the table's footnotes.
- The destination of USSR supplies is given as "Soviet receiving points", from the railway chapter.
- The text gives 710,000 Iranian passengers and 625,000,000 ton miles of Iranian civil freight for 1943. The ton-mile figure is hard to square with 65,110 tons of civil supplies in the table, which counts only freight north of Andimeshk and leaves out oil, so it stands only in a background fact and in the summary.
- The year before the occupation is not dated in the source, so its year is empty.
- Net profit of 103 million rials: the book calls it the yearly guarantee, equal to what the railway earned from 21 March 1940 to 20 March 1941. The year is written 1940-41.
- The rate of three tenths of a rial per ton-kilometer was proposed, never settled. The summary says so and rate_kind is empty. The book does not date the proposal or name who made it, so the year is empty.
- The daily food allowance of 1943 is in wages because it was paid to railway workers on top of wages.
- Pilgrim line at Teheran: fares and daily takings are undated, so the year is empty. The book calls 1891 "last year" on the same page. The checker found the book's title page (scan page n5): 1892. Daily takings are in shipments with a season, because they are not yearly accounts.
- Iranian years 1950, 1953 and 1956 from the 1959 report are already in batch 090; only 1951, 1952, 1954 and 1955 were added.
- Tehran wholesale prices: eight goods for 1949, 1953 and 1957. The footnotes on calendar years and on short averages are kept as background facts. Money is written as printed, "Rl".
- The build script does not know "Rl" as a money sign; it was accepted for this run only, without changing the shared script. Background facts were added after the build, so do not rerun tools/build.py alone.

## Skipped
- qdl.qa: not opened, as instructed. Most search results for the Julfa-Tabriz and Nushki-Duzdap lines lead there.
- The web transcription of the Army history: not needed, the scan was used.
- German statistical yearbooks (Mannheim), two pages of 1939 and 1959: no line for Iran.
- The book of 1926 on Persia's economy: its communications pages up to page 58 give no fares, rates or tonnage; the end of the section was not read.

## Gaps
- Nothing found for the Julfa-Tabriz line or the Nushki-Duzdap line, and no fares or freight tariff for the Trans-Iranian Railway.
- Afghanistan: no railway record for these years was found, so none was added.

- Afghanistan was not searched for in this batch; it has no rows for that reason, not because none exist.

## Reuse terms read by the checker (28 December 2026)
- 1959 Iran country report, page 3: "Nachdruck - auch auszugsweise - nur mit Quellenangabe gestattet". Its host library's site notice: "Die Vervielfältigung und Verbreitung, auch auszugsweise, ist mit Quellenangabe gestattet." Rows kept.
- US Army history: the archive.org record links the Creative Commons Public Domain Mark 1.0.
- British book on Persia, 1892: the archive.org record says "dc.rights: In Public Domain".
- Mission report of 1904-1905: the archive.org record (dated 1906) has no rights mark at all. Kept because of its age.

## After the check
- 100 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
