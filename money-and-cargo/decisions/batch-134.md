# Batch 134 - Austria-Hungary, Austria and Hungary: railway pay and everyday prices, 1872 to 1980

81 records: 63 wages, 18 costs, plus 8 game notes. Every figure was read on a page image in the browser.

## Sources used
- Austrian federal law gazette (ris.bka.gv.at): pay regulation of July 25, 1963 (printed p. 1721, 1729, 1732-1733, 1740, 1744, 1748, 1752, 1756, 1762, 1770, 1792-1793), notice of December 28, 1978 (p. 3930-3931, 3939), notices of December 31, 1979 (p. 2593-2596).
- Two articles in a Hungarian transport science journal, 2025 (p. 45, 46, 48) and 2026 (p. 2, 7, 9, 10, 11), which reprint old Hungarian railway pay tables. They are later studies, not the old tables themselves.
- An article of 1960 in a Hungarian history journal on factory pay at Csepel (p. 511, 520-523).

## Choices
- Money: Schilling in Austria; forint (gulden) to 1887, korona to 1925 and pengő from 1929 in Hungary, as the pages print them.
- The 1963 salary table prints pay groups; the job list in the same regulation gives the group of each post. Both pages are cited. It applies from April 1, 1963. Tables 3 b and 3 c, from October 1963, were not used.
- 1980 officials: the salary table is from the gazette of December 1979, the starting group of each post from the list in force from January 1979. The 1979 notice changed waiting times, not starting groups.
- 1980 wage workers: the wage table prints neither money nor pay period, so both fields are empty.
- "Lowest step" and "highest step" mean the first and last amounts printed for the group.
- The Hungarian 2025 article also turns old forint into korona; only the forint is used. Pay periods are filled only where the page prints them.
- The 1960 article worked out household costs for a family of four from trade union tables; the summaries say so. Its flat 40 pengő rent and 4 pengő lighting are assumptions and were left out.
- The food table heads its third column 1936, the fuel table 1938. That column was not used.
- The 1943 factory pay stands under October but is December pay (p. 511).
- The word marks pengő, forint and korona were added inside the data file for this run only; the shared tool was not changed.

## Mismatches
- Lowest official on the Hungarian State Railways in 1872: 800 forint on p. 45, 750 forint on p. 48 of the same article. Kept 800, because p. 45 prints its parts (600 + 200); 750 is kept as a conflicting fact.
- 1925 pay: table 6 prints 14 500 000 korona for the president, table 5 prints 14 500 paper korona. All four rows used differ by a thousand times; the article does not explain it. Table 5 prints no year. The millions stay in the records: the article gives 1 pengő = 12 500 korona, and its 1938 pay in pengő only fits the millions. The smaller figures are kept as conflicting facts.
- Class IX grade 1 before the cut: 167 korona in table 6, 166.6 in table 3, 166 in table 4.
- The food columns for 1931, 1940 and 1943 add up to the printed totals.

## Skipped
- real-j.mtak.hu/30385 (Budapest statistical report): client error in the page fetcher; not opened in the browser.
- ojs3.mtak.hu: the link downloads a file instead of showing it. The author's own deposit of the article at real.mtak.hu was used.
- Gazette of June 1972: the table applied only in part until July 1975, so its amounts are not the pay of 1972. In the leads.
- Average pay of two railway workshops in 1905 (2025 article, footnote 25): the page prints no pay period and no clear year.

## Gaps
- No Hungarian railway pay after 1938, no Austrian pay before 1963, no Austrian everyday prices, nothing for the 1850s and 1860s.

## After the check
- 81 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.

## Later: non-commercial source
- The Hungarian rows from real.mtak.hu/249727 and their game note were removed: the item is under a non-commercial, no-derivatives licence. Do not use it again.
