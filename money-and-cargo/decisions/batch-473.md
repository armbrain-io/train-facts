# Batch 473 decisions: Russian and Italian railway pay, 1896 to 1907, and suburban fares in eight cities about 1891

107 records: 51 pay rows and 56 fares. All numbers were read on page images on January 1, 2027.

## Source

- Archiv für Eisenbahnwesen, the journal of the Prussian Ministry of Public Works: volume 15, 1892 (archive.org item bub_gb_ycnNAAAAMAAJ) and volume 31, 1908 (bub_gb_3bzNAAAAMAAJ). Both title pages (image n4) were opened. No earlier batch used either item. The pages say only "Digitized by Google", with no "Original from" line.
- Used: suburban fares (1892, printed pages 335 to 339, 342, 348, 356, 364, 376), Russian railways in 1905 (1908, pages 1160 to 1162), the railway question in Italy (1908, page 272).

## Choices

- Russian pay: the table prints totals for a whole group, not pay by person. The total is the amount, and the average per head in the summary is our division. Permanent staff and day laborers are kept apart; batch 471 has the two together for 1893 and 1902.
- Italian averages come from a parliamentary committee, as the journal says. The page does not say what they include.
- Foreign suburban fares have no year, because the journal says only "the newest official sources". The railway is left empty because the tables name only the station. Money is in German marks, as the journal converted it; its rates are on printed page 336.
- The foreign tables name cities, not countries. The country field follows from the city.
- Berlin suburban fares have the year 1891, because the text dates that tariff to October 1, 1891. The City and Ring railway fares have no printed date.
- Only part of the places in the fare tables was taken.

## Total checks

- Russian staff: every department column was added. Two printed totals do not fit: 1905 day laborers (parts 308,464, printed 308,461) and 1905 permanent staff pay (parts 182,609,928, printed 182,609,931).
- 1905 day wages: the department table adds to the printed 88,302,050 rubles, but the three groups of railways add to 85,302,049. The summaries of the 1905 day-laborer rows say so.
- State and private lines: permanent and day pay add to the printed total in all nine cases.
- Foreign fares: most of the marks used were checked against round local amounts at the journal's rates.

## Skipped and gaps

- No site was blocked. Some archive.org lookups hit a fetch limit, so other volumes were not checked for pay by single job.
- No freight tariffs were on the pages used.
- The build ran through `wrap473.py`, which adds money marks to the quote check; the build script was not changed.

## After the check
- 107 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
