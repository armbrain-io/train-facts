# Batch 142: countries with no rows yet

## Used
- Afghanistan: CAREC railway assessment (2021), pages 19 and 28 (PDF pages 27 and 36). Accounts and tonnage 2012-2019.
- Djibouti: World Bank report 6554-ET (1987), pages 13-14 (PDF pages 24-25). Traffic 1980-81 to 1984-85.
- Liberia: World Bank report 3479-LBR (1981), pages 10-11 (PDF pages 16-17). Ore shipped by the mining company NIOC, 1974-1980.
- Nepal: Ratopati news story of April 7, 2026, quoting the railway company's business plan.
- Laos: Vientiane Times, December 2, 2021. Opening fares and freight price.
- Albania: INSTAT release for the second quarter of 2026.
- Guinea: official journal of French Guinea, June 1912, pages 286 and 337.

## Choices
- Djibouti: the railway is shared with Ethiopia and the table is headed Ethiopia. The rows say so. They carry Djibouti because the report says import and export tons travel all the way to or from its port.
- Djibouti: the 1983-84 export and local tons were left out because the digits could not be read for certain. The 1981-82 row is printed 1931-82, clearly a slip.
- Liberia: tons shipped by the company, not a railway count. The company's sales and profit were left out because they are mine money, not railway money. The table says only tons; the report's measures page defines the long ton.
- Nepal: years are the Nepali calendar (B.S.) as printed and were not converted. The page says rupees only.
- Laos: the fares were announced two days before trains started. The page does not call the freight price published or average, so rate_kind is empty.
- Guinea: the fees are for small government tracks in three towns where users ran their own wagons, not for the Conakry-Niger main line.
- Albania: the page names no railway company, so that field is empty. The budget paper found for Suriname holds estimates only and was not used.

## Sums checked
- Afghanistan: income less both expense lines gives the printed profit in all eight years; the line tonnages add to the printed totals.
- Djibouti: import, export and local tons add to 313 (printed 310) in 1980-81 and 303 (printed 305) in 1984-85. 1981-82 and 1982-83 agree. The 1984-85 import and export tons add to the 233,000 in the text.
- Guinea 1910: receipts less spending gives the printed surplus.
- Nepal: the five yearly earnings add to 192.18 million, the story prints 192.12 million.

## Skipped
- tourismlaos.org: bot check in the browser. Its article on 2026 fares was not looked for elsewhere.
- dbnl.org: robots rule refused the Lawa railway article.
- search.library.wisc.edu (Minerals Yearbook, Liberia): answered "Browser not allowed".
- instat.gov.al/media/14827 (fourth quarter 2024): the page fetcher got a client error.
- hal.univ-reunion.fr: the browser timed out twice, so no Reunion rows; kept as a lead.

## Gaps
- No rows for Suriname or Reunion. No pay by job for any of these countries.

## Check
- All 74 records were compared with their sources; every number matched. None removed. Changes are in batch-142-check.csv.
- Djibouti: the country stays because the report calls the line the jointly-owned Ethio-Djibouti railway (page 5). The report's port paragraph gives far fewer export tons at Djibouti than the rail table; the export rows say so.

## After the check
- 74 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
