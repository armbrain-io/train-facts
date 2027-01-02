# Batch 470 decisions: Denmark 1867 to 1896 and the Netherlands 1894 to 1895

98 records: 49 accounts, 26 shipments, 14 freight rates, 9 fares. All numbers were read on page images on January 1, 2027.

## Source

- Archiv für Eisenbahnwesen 1897, the journal of the Prussian Ministry of Public Works (archive.org item bub_gb_08zNAAAAMAAJ). Used: an article on the Danish railway law of April 24, 1896 (printed pages 437 to 444), the review of Danish railways in 1895/96 (pages 820 to 824) and the review of Dutch railways in 1895 (pages 1160 and 1161).
- Reuse: archive.org marks the item with the Public Domain Mark 1.0. The pages say only "Digitized by Google", with no "Original from" line.
- The title page (scan page n4) was opened in the check: volume 20, 1897, Berlin.

## Choices

- Money is as printed: Danish kroner, thousands of Dutch guilders, and German money for the Danish fares and freight rates, because the journal turned them into German money.
- The fares table prints "Mark". The freight table prints only "Deutsche Währung" (German currency) and no coin, so the currency field says that. Its Prussian rate for general piece goods at 120 km (152) equals the pfennig rate on page 437 (20 + 1.10 x 120), which points to pfennigs.
- The Danish fares and freight rates have no year. The footnote says they applied before the rates set under the 1896 law. Year is empty. The tables name no railway, so that field is empty too.
- The running head on page 440 misprints the law's year as 1986. Page 438 is cited instead.
- Years are operating years as printed (1867/68). The closing day is given only for the private lines.
- Passenger journeys leave out season tickets. Livestock income is separate from goods income in the 1867 to 1895 tables; in the 1895/96 row goods income includes livestock.
- State railway income for 1894/95 and 1895/96 is the final total, which includes money held back for the pension fund, because that total less costs gives the printed surplus.
- Private Danish lines are printed per kilometer of line, not as totals, and were not multiplied out. The North Funen line was left out because batch 212 has it. The state line Ringe to Faaborg was left out.
- Livestock: 8 of 28 years taken. The table heading names no railway; the tables beside it name the state railways.
- The Zentner is not defined on the pages read, so nothing was converted.
- The Dutch names are printed in German and are kept beside an English name. The 1895 rows of the two large companies were left out because batch 038 has them. Three foreign companies were left out because their income seems to cover lines abroad.
- Two money marks (Deutsche Währung) were added through a scratch wrapper; the build script was not changed.

## Sums checked

- 1867/68 to 1894/95: journeys, passenger income, goods and goods income divided by their printed per-mile figures give the same line length in every year. Livestock income does too, except 1867/68, where the printed per-mile figure (1,109) should be about 1,195.
- 1894/95 and 1895/96: income less costs equals the printed surplus. The income lines for 1894/95 add up.
- Private lines: income less costs is within one krone of the printed surplus in all 12 rows.
- Dutch table: passengers plus goods equals the total in every row used.

## Skipped

- www.dst.dk: one try, timed out in the browser. The page fetcher could read it, but no figure was taken from it.
- digitale-sammlungen was not used in this batch.

## Gaps

- No pay, no everyday prices, nothing after 1896 and nothing for the 1850s. The Dutch rows cover only 1894 and 1895.

## After the check
- 98 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
