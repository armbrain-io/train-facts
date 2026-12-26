# Batch 320 decisions

- Area: Ottoman Empire and Turkey, 1856 to 1975, railway pay by job and passenger fares.
- Result: 16 fare rows from two pages (printed pages 18 and 35) of the German guide to Constantinople of 1905. No pay rows and no everyday prices. This is far below the aim of 80; see Gaps.
- Year is empty on every row: the guide is from 1905 and does not date the fares.
- Country is Ottoman Empire because every trip ends in Constantinople. The trips start in Budapest, Belgrade, Vienna, Berlin or Constantza.
- Amounts printed as "115 fr. 70" are written 115.70. These rows carry the word flag because the money sign stands inside the number; each was compared with the scan by eye.
- "K" is kept as printed. The two pages read do not explain it.
- Where two prices are printed without a class (sleeping places from Belgrade, Convention train from Berlin), the class is left empty and the row says which of the two it is.
- Two rows are ship fares on the Romanian State Railways' own steamer, and two are combined rail and ship fares. The summaries say so.
- The railroad field is empty for the Orient Express rows: it is a train name, and the page names no railway company for the whole trip. The train is named in the summary and, for the fares, in per_unit.
- The independent check compared all 16 rows with the scans; its changes are in batch-320-check.csv. The money sign of the Berlin fares is recorded as marks, since the page does not say German.
- Built with a small wrapper outside the repo that adds the old mark sign to the list of money words. tools/build.py was not changed.

## Read, nothing usable
- Labor in Europe, volume II (1884): the index (page 1757) lists only general trades and household wages for Turkey (pages 1652 to 1656), no railway pay table.
- Die Tuerkei, guide of 1870 (archive.org dietrkeireiseh00buscuoft): the Smyrna page 130 names the three railways but prints no fare. Other route pages were not read.
- Corps de droit ottoman, volume 4: pages 115, 170, 176, 179, 214, 216 and 217 print no fares and mostly refer to the Anatolian text already used in batch 264.
- Guide of 1905: scan pages n58, n72, n79 and n80 are maps or blank; n116 is Odessa.
- German country report for Turkey, 1955: its contents page lists no wages and no fares, so its prices were left alone (see leads).
- Turkish articles on dergipark.org.tr (files 4627477, 4269359, 33329, 1521973, 2160588, 2271926, 555419, 2371618, 3097933, 2526918, 909612, 3386569): page summaries showed no fare table or pay table by job. Not opened as pages.

## Sites and documents skipped
- Wellcome Collection scan of the 1911 Mediterranean guide: marked "In copyright". One viewer page had been opened before the mark was read; no figure was taken. The Gutenberg version was fetched once as a page summary and not used.
- Gaziantep University Journal of Social Sciences (article on the Izmir railway school, which has a staff pay table): licence is non-commercial and share-alike.
- Belleten: licence is non-commercial.
- International Labour Office reports on Zenodo: non-commercial.
- trkeirumnienser00reisgoog on archive.org: the word search gave a client error; the book was not opened.
- HathiTrust and Qatar Digital Library came up in searches and were not opened.

## Gaps
- Railway pay by job: nothing usable found in English, German or Turkish searches. The thesis on Anatolian Railway employees (1888 to 1914) has only a record page without a file.
- Fares after 1914, and any fare with a printed year: nothing found.
- French search (Guides-Joanne) gave no open scan that was checked.

## After the check
- 16 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
