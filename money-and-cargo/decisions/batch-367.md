# Batch 367: Hungary, Czechoslovakia, Czechia and Slovakia, 1913 to 2019

## Choices
- Railway results come from the international tables of the German statistical yearbooks of 1926, 1930, 1937, 1939 and 1941 (Mannheim University Library, one PDF per page). The notes page of each volume was read too.
- Hungarian financial years end on 30 June. The year field keeps the split year as printed.
- Hungary 1913 and 1924/25: the yearbook prints "Kr." for both and does not say how the two compare in value. The 1924/25 row is marked provisional. The network is 18,630 km in 1913 and 7,229 km in 1924/25, so the two years should not be joined into one line.
- Hungary 1933/34 to 1935/36: goods leave out the railway's own service freight. The other years carry no such note, so tons should not be compared across those years.
- Hungary 1938/39: the 1939 volume prints income 292.3, costs 319.7 and a loss of 27.4 million pengő. The 1941 volume prints 293.3, 319.2 and 25.9. The later volume is used.
- Czechoslovakia 1927: the row without the jointly run private lines is used, because only that row has costs.
- Czechoslovakia 1921 and 1922 are also in the 1926 volume but are left out: batches 064 and 248 already hold those years from the budget papers, with other totals.
- Czechoslovakia 1937: batch 248 has line length only (12678 km, from another source). This batch has the full results with 13548 km. Both stay.
- Czech charges of 2009 are legal maximum prices. Slovak charges of 2019 are fixed charges. Both are without sales tax and are in costs as tolls.
- Slovak slot charges for line categories 2 and 4, station stops of category C, ticket office rent and the zero charge for yard category D are left out.

## Checks
- Income less costs matches the printed surplus or loss in all 18 rows with money.
- The 1941 volume prints Czechoslovakia 1937 with a minus sign (- 329,8), but its own income (4,568.9) and costs (4,239.1) give a surplus, as the 1939 volume prints. The 1939 volume is used.
- Passenger and goods income do not add up to total income. The tables do not say what fills the gap.
- Whether the Czech order of 2009 was changed later in that year was not checked. The same goes for the Slovak measure after 2019-01-01.

## Skipped
- njt.jog.gov.hu (Hungarian law site): its terms of use forbid commercial use, any other publishing and building a database from its texts. A full table of 1996 rail fares was opened there before the terms were read; none of it is used. Batch 249 holds 1991 fares from the same site and should be looked at again.
- zsr.sk (Slovak infrastructure manager): the file gave a "not found" page. The same measure was read on the official Slovak law site.
- worldbank.org, real.mtak.hu, e-rara.ch, HathiTrust and archive.org search were not opened.
- Reuse terms: see the check section.

## Gaps
- Fewer records than the target of 80: the Hungarian fare tables had to be dropped.
- Nothing new for the 1850s to 1900s, the 1960s or the 1990s. No fares, pay, freight rates or shipments were added.

## Check
- All 56 records were compared with the cited pages. No amount changed and no record was removed. Changes are in batch-367-check.csv.
- Czech Ministry of Finance: the site footer says "© Všechna práva vyhrazena. Ministerstvo financí České republiky 2024" (all rights reserved). No terms page, no ban on commercial use and no rule on reproduction was found. The price order is an official act. Kept, as in batches 274, 321 and 353.
- Slovak law site: no copyright notice or reuse terms on its start page, its static start page or the cited page, which says only that the text is for information. Its questions page did not load and was not read.
- Mannheim University Library: the library's start page prints no licence, but it links to the university's site notice, which says pages may be copied only for private use unless stated otherwise ("Die Seiten dürfen ausschließlich zum privaten Gebrauch vervielfältigt werden"). Kept, as batch 300 decided for the same yearbooks: only single figures and short quotes from old official yearbooks are used, no scans.
- Hungary 1938/39: the differing figures of the 1939 volume are now also kept as facts.
- No other batch holds the same railway, year and item, apart from the 1937 line length noted above.
- `tools/build.py` must not be rerun for this batch from the old data file.

## After the check
- 56 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
