# Batch 285 - Spain, 1858 to 1915 (railway pay by job on MZA)

All rows are wages. All numbers were read on page images in the browser.

## Sources used
- Research paper on M.Z.A. staff 1858-1874, on asihf.org (2026 railway history congress; the first page says CC BY 4.0): p. 5-7, 10, 13, 14.
- Article on the pay of MZA's track and works staff in 1915, in the journal Transportes, Servicios y Telecomunicaciones, number 18, on asihf.org: p. 178-186 (PDF pages 7-15). The article itself prints no licence; the journal's submissions page, read with the page fetcher, names CC BY-ND, which has no non-commercial or share-alike condition. Only facts and short quotes were taken.

## Choices
- Both sources are modern studies that print figures from the company's own records in the railway archive. source_type says so.
- The 1915 tables come from the company's staff list ("Presupuesto de las plantillas de personal"). It gives the pay fixed for each post, so it is a pay scale, and every summary says so.
- Money: reales in 1858, pesetas in 1911 and 1915, as printed. The head office and section tables of 1915 print no money word; the currency quote is from the text on the page after the first table and beside the second. That text speaks of the head office. The summaries say so.
- Where a job has a lowest and a highest pay, the amount is the highest and the summary gives both. The averages printed by the article were not used.
- When one job name has several pay lines, the job field adds the size of the group to keep the rows apart.
- 1858 station chiefs: the year is from the board session of 15 September 1858, which has the same archive reference as the table. The other 1858 rows are from the first staff pay list, approved January to March 1858.
- Pay with no time printed (some service heads, telegraph operators, the family bonus) has an empty per_unit.
- The family bonus of 1911 is an extra, not a wage; it is kept as wages because it is pay by staff group.
- The railroad is M.Z.A. or MZA as each source prints it. It is the same company as M. Z. A. in batches 035 and 068.

## Checks and mismatches
- Staff numbers add up to the printed totals in all five 1915 tables (84, 143, 1,648, 1,994, 57).
- Printed averages follow from the rows for foremen, track workers, day crossing keepers (men), blacksmiths and bricklayers.
- Carpenters: the line "1 - 5,75" does not fit the printed average of 3,50 (it gives about 3,58; 4,25 would fit). That row was left out.
- 1915 head office: the text on p. 177 calls the messenger's 1,125 the lowest pay, but the table has an assistant at 900. No row says lowest of all. The text on p. 179 puts office staff at 900 to 3,250, but the table has a person in charge of the office at 3,750; the table is kept and the summary says so.
- 1858 head of train movement: 32,000 in the table, 23,000 in the text on the next page. Left out. The head of stores (24,000) was left out because no money word stands next to it.
- 1858 collectors at Alicante and Almansa, and the legal agent: no year printed. Left out.
- The housing table of the article has its column headings mixed up; only the plain counts per group were used.

## Skipped
- uvadoc.uva.es: a bot check stopped the page fetcher. Not opened in the browser.
- elsevier.es (article on MZA pay and welfare 1915-1935): all rights reserved, text mining named. Not used.
- dialnet.unirioja.es article 66339 (Norte workshops, pay by job 1913 and 1931): connection failures in the browser, three tries, not a refusal. In leads.
- INE yearbook tables were not reopened: earlier batches hold their railway pay.
- HathiTrust, boe.es, digital.csic.es, core.ac.uk: not opened.

## Gaps
- One company only. Nothing for 1859-1910 or 1916-1975, no train crew, no fares or everyday prices (these sources give none).

## Independent check (Dec 26, 2026)
- All 80 rows were compared with the page images; every amount, year and staff count matches. No row was removed. All 15 stored page links open on the right page.
- The 1915 tables print a rate per person for each job (yearly pay or day pay), not spending totals, so the rows stay as a pay scale.
- Family bonus of 1911 (WAGE-285-015 to 018): kept in wages because no cost kind fits it and the war bonuses of batch 131 are kept the same way. The job field now says it is an extra and not a wage.
- WAGE-285-014: "Recaudadora" is now "collector", not "fare collector"; the paper does not say fares.
- WAGE-285-019: the money quote now comes from the page with the table, which prints "20.000 pesetas anuales".
- Translations of the yearly pay rows mixed Spanish and English number marks; fixed.
- Section table (WAGE-285-042 to 051): neither the table nor the text about it prints a money word. Pesetas rests on the head office text on the same page and on the pesetas headings of the other 1915 tables from the same company file.
- Licence: the 1858 paper prints CC BY 4.0 on its first page. The 1915 article (journal number 18, 2010), its issue page and the asihf.org home page print no licence and no ban on reuse. The journal's site today names CC BY 4.0 on its About page ("all works published") and CC BY-ND 4.0 on its submissions page. Neither has a non-commercial or share-alike condition. Whether they were meant to cover the 2010 number is not stated for that number.
- Do not rerun `tools/build.py` for this batch from the old data file; it would undo these changes.

## After the check
- 80 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
