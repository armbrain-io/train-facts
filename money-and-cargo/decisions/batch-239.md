# Batch 239 - Chile and Peru, 1850 to 1900

## Choices
- 63 records after the check (67 before four were removed), below the target of 80: most searches led to blocked, empty or off-topic sources, so reading stopped at the usage limit instead of padding.
- Railway law prices (Arica-Tacna, Lima-Chorrillos, Iquique-La Noria) are contract or decree prices, marked "published". Most are ceilings; the summaries say so. The Arica-Tacna contract prints no date of its own (it follows a law of December 16, 1851), so its year is empty. Money is written as printed: pesos, reales, centavos.
- Southern Railway of Peru, 1890: only the "current cents" column was used. Batch 086 already holds the Mollendo-Arequipa first and third class rates, the Arequipa-Puno first class rate and the Mollendo-Arequipa fares, so those are left out here. The 1905 columns are outside this batch's years.
- The text on page 161 of that article says all figures are in constant dollars of 1900, but its Table 1 prints both kinds, so the table rows use the current column. The mule prices on page 162 have no such column, so they are not used.
- The article prints "Cucero Alto" once and "Crucero Alto" once; the second spelling is used and the summaries say so.
- Chile 1878: 3,011,269 less 1,870,467 is 1,140,802, matching the printed net. 863 + 88 km is 951 km, also matching.
- The mountain laborers' pay comes from an 1873 pamphlet that does not date the wage; year left empty.
- Lima-Callao 1848 contract prices (same 1871 book, scan page n25) were not used: the page edge is cut off in the scan and the contract is before 1850.
- The Lima horse tram fare ceiling (scan page n101) was not used: a street tram, not a railway.

## Skipped sources
- University of Chile journal sites (uchile.cl, engineers' journal and others): a bot check page came up. Not worked and not reached another way.
- docutren.com historical statistics (Peru accounts from 1890, and maybe Chile): the browser could not connect. The page fetcher's summary was not used as a source.
- gutenberg.org search page: refused by its robots rule.
- The two memoriachilena.gob.cl reports, copies of them on bibliotecanacionaldigital.gob.cl, and HathiTrust were not opened.
- archive.org items checked through text search and found to have no railway money tables: Peru Memoria de Fomento (item memoriadelminist01peru), Registro oficial de fomento (first part), A Guide to Modern Peru 1908 (first part).

## Gaps
- No Peruvian railway accounts, no cargo shipments, and only one year of Chilean accounts.

## Removed before the check
- The mule freight prices given only in constant 1900 US dollars were removed: they are adjusted for inflation, which this dataset never uses. Those ID numbers are not reused.

## Independent check
- All 63 records were compared with their pages. No number, unit, year or stretch of line was wrong. No repeats of batch 086 or other Peru and Chile batches were found.
- Lima-Chorrillos: the October 1, 1856 paper is a proposal; the government ratified it on December 29, 1856. The summaries now say so. The start of the approval (scan page n55) is cut off, so a price change there would not be seen.
- The 1871 book was made to a private order and printed at the State Press, so it is no longer called an official collection.
- The journal's viewer ignores the #page= part of a link and opens on page 1 or on the last page looked at. Use the number in the link to turn to the right page by hand.

## After the check
- 63 records kept; 4 were removed before the check. `tools/build.py` must not be rerun for this batch from the old data file.
