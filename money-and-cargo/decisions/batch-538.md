# Batch 538 decisions: Bavaria, Saxony, Württemberg and Baden, 1895 to 1906

149 records: 62 shipments, 39 average fare income rows, 25 average freight income rows, 8 upkeep costs, 8 accounts and 7 staff pay rows. All numbers were read on page images on January 1, 2027.

## Source

- Archiv für Eisenbahnwesen, the journal of the Prussian Ministry of Public Works, as open Google scans on archive.org: 1898 (bub_gb_Ns7NAAAAMAAJ) and 1908 (bub_gb_3bzNAAAAMAAJ). The pages used say only "Digitized by Google", with no "Original from" line. Archive.org's record gives the Public Domain Mark for 1908 (read in this batch); batch 532 records the same for 1898. Title pages were not opened again; batches 473 (1908) and 537 (1898) record them.
- Each article reviews the official yearly report of the state railway. The 1898 articles were found in the journal's own index (bub_gb_KU8wAAAAYAAJ, images n16 and n44), the 1908 ones in that volume's contents page (image n8).
- Printed pages used: 1898: 769, 771 to 778 (Bavaria 1896), 1302, 1304, 1305, 1307 (Baden 1896). 1908: 152, 158 to 163, 165, 168, 169 (Saxony 1905 and 1906), 670, 673 to 677, 679 (Württemberg, financial year 1906).
- Read and not used: 1898: 1303, 1306. 1908: 156, 157, 164, 166, 167, 671, 672, 678.

## Choices

- Batch 031 has the 1895 accounts and averages of all four states. Nothing from there is repeated. New for 1895 here: four upkeep totals and staff spending in Bavaria, and monthly and per-kilometer income in Baden.
- Pay rows are totals for the whole staff. No pay by job is printed on the pages read. A figure per head in a summary is our division and says so.
- Bavaria prints two staff totals for 1896: 53,707,706 Mark for salaries, wages and extras (page 778) and 42,662,467 Mark of staff spending in the operating accounts (page 777). Both are kept. The pages read do not explain the gap.
- Fares and freight rates are income divided by traffic, not posted prices. rate_kind is "average" only where the page says so (Saxony, Baden); it is empty for Bavaria and Württemberg.
- Bavarian goods sent and received leave out traffic district No. 36, as the page says. The page does not say what No. 36 is.
- Württemberg's financial year 1906 ran from April 1, 1906 to March 31, 1907. The year is given as the journal names it.
- The first letters of the goods names on page 775 (Bavaria) are cut off in the scan. They are put in square brackets in the quotes.
- The printed Mark and Pfennig signs are typed as ℳ and ₰. Long s is kept in the 1898 quotes. Small raised decimals are written as ordinary decimals.
- The quote check was switched off (`_words`) for most rows, because names are in English and quotes in German. Figures were checked again by a separate script.
- The build ran through `wrap538.py`, which adds the money signs to the check; the build script was not changed.

## Left out because the print is doubtful

- Württemberg, page 673: 3rd class income is printed as 18,909,510 Mark. The four classes then add to 27,586,910, but the printed total is 23,586,910. The passenger count is kept without the income.
- Bavaria, page 775: income per tonne of ordinary freight is printed as 5.14 Mark; income and tonnes give about 5.64. No income per tonne was taken from this table.

## Sums checked

- Passengers, passenger-km, tonnes, tonne-km and income by class or kind add up to the printed totals for Bavaria 1896, Saxony 1905 and 1906 and Württemberg 1906, apart from the cases named here.
- Saxony 1906: tonnes by kind add to 31,329,772; 31,329,774 is printed. The wagonload share is printed as 91.36 percent, but the figures give 90.36.
- Bavaria 1896: military goods (6.33) and service goods (2.51) differ by 0.01 from the page's own figures. Kept as printed, with a note.
- Income less cost equals the surplus in all eight accounts.

## Gaps

- No coal price and no coal spending of the railways is printed on the pages read. The only coal figures are tonnes carried.
- Nothing for 1878 to 1894 or 1897 to 1904: research stopped at the reading limit. See leads-538.csv.

## Skipped

- No site refused access.

## After the check
- 149 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
