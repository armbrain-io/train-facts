# Batch 284 - Italy, railway pay by job (1906) and season ticket prices (1909)
- Sources: two issues of the Gazzetta Ufficiale del Regno d'Italia on gazzettaufficiale.it, read as page images. The issue of 1 September 1906 prints the staff regulation of the state railways with its pay tables (printed pages 4310 to 4331). The issue of 28 September 1909 prints the season ticket tariff of the state railways (printed pages 5246 to 5254).
- Pay is the scale set by law, not money paid out. The amount is the starting step. The field "extras" holds the top of the regular raises, which stands on the facing page of the same table. Many jobs print two lines, one by the day and one by the year; the note above the first chart says the line shown first is the normal form, so only that line is used.
- Article 57 (page 4310) puts the tables in force from 1 January 1906, so the year is 1906 although the gazette is from September.
- Tops of scale for engine drivers, head car inspectors, firemen, car inspectors, fire lighters, workshop watchmen, greasers and workmen's gang foremen agree with the minimum and maximum table on printed pages 4314 and 4315. Workmen of the three classes and workshop labourers have a higher maximum there, because raises after the last regular step come only by selection.
- The women crossing keepers row prints "da 0.30 a 0.75" without saying per day. The unit is left empty and the summary says so.
- The 1906 pay tables print no money word. The money comes from a note to the grade table on printed page 4312 ("lo stipendio di L. 3000").
- Season tickets: the tables are for lines of the first price group. Distance bands are kept in the unit field and the distance field is left empty. Twelve-month prices were checked: each is 6.5 times the one-month price, give or take 1 lira (the whole-network prices do not follow this).
- The 1909 tariff began on 1 August 1907; the year field is 1909 because these pages are the text approved on 29 July 1909. It ran to 31 July 1910.
- Page links end in #page=N. Pages 20 (1906) and 10 (1909) were loaded with that exact form; the others were reached with an added ?n= or by turning pages.
- The build ran through a small wrapper that adds "L. " as a money mark. tools/build.py was not changed.
- Overlap: earlier Italian batches have no pay for 1906 and no season tickets.
- Gaps: only 1906 and 1909 are covered. Nothing for 1850 to 1905 or 1920 to 1970, and no single-ticket fares or everyday prices.
- No site refused in this batch. Sites refused earlier (listed in earlier Italian decisions files) were not tried.
- The page fetcher was used only to find tables. No figure comes from it.

## Independent check
- All 88 records were compared with the scanned pages. No amount, job, class, unit or date had to change. Changes are in batch-284-check.csv.
- All 17 stored page links were loaded exactly as written and each opens the cited page.
- Two spots on the 1909 page 4 are worn. The 2nd class, 1 month, 19 to 20 km price (36) has a broken first digit; it was read at 400 percent zoom and agrees with the rest of its row (54, 72, 90 ... 234). The "91" in the band 91 to 100 km has a broken 9 and stands between the bands 81 to 90 and 101 to 110.
- Site terms (home page of gazzettaufficiale.it): "La riproduzione dei testi forniti nel formato elettronico è consentita purché venga menzionata la fonte, il carattere non autentico e gratuito." Reproduction is allowed if the source, and the non-authentic and free nature of the text, are stated. So: the source is the Gazzetta Ufficiale website, whose electronic text is free and not the authentic version; the printed gazette prevails.
- No duplicates found in the pay and fare files of other batches for Italy, 1900 to 1919.

## After the check
- 88 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
