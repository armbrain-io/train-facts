# Batch 059 - Africa outside South Africa, 1854 to today

- Main sources: the Egyptian railway administration's report for 1882, the Nigeria Handbook (catalogued 1919), the Beira and Rhodesia Railways time table of 6 February 1939, the Rhodesia Railways time table of 30 November 1959, the Kenya Statistical Abstract 1960, Baedeker's Egypt and the Sudan (7th edition, catalogued 1914), the Sudan railways handbook (catalogued 1921), Senegal's yearly statistics report for 2008, the Nigerian statistics office release for the second quarter of 2024, and one Tanzanian newspaper article on fares set by the regulator.
- Where the archive.org scans come from: the Egypt report (University of Michigan), Nigeria Handbook (Smithsonian Libraries), Baedeker (University of California) and Sudan handbook (Columbia University) name a library. The two Rhodesia time tables were uploaded by individual users, both now marked public domain in the archive's record; no other website is named as the source of the scans.
- Undated prices: the Nigeria Handbook, Baedeker and the Sudan handbook print most prices without a date, so year is empty. The library's catalogue year is only in the source type.
- Egypt money: L.E. is Egyptian pounds and P.T. is Egyptian piastres. The report gives money, not tons, for each cargo. The scan has no title page that was found, so the railroad name is the heading printed in the report ("Chemins de fer et Télégraphes").
- Nigeria freight rates: * means a 3s 6d a ton terminal charge at Iddo is added; † means a 30 percent war surtax is added. Both are in the summaries, not in the amounts.
- Nigeria clerks' pay is the government scale for the civil service, not named as railway pay.
- East Africa 1948-1959: money is printed as £'000 without naming the pound. The accounts are the railway side with road, lake and hotel services; harbours are left out. Net result is empty because the printed balance covers harbours too.
- Rhodesia fares print £ s d without naming the country's pound.
- Nigeria 2023 and 2024 rows are single quarters, not full years.
- Tanzania: the article also gives a Dodoma-Makutupora fare of Sh37,000, more than Dar es Salaam-Dodoma. That does not fit the per-kilometer fare, so it is not used.
- Senegal: the table does not explain Montée and Descente (up and down), but the text above it gives the same percentage falls for exports and imports.

## Totals that do not match
- Egypt 1882 receipts: the parts add to L.E. 1,307,194; the printed total is 1,308,194. The 1881 column adds up.
- Egypt slow goods: the cargo lines add to P.T. 75,853,165 (1881) and 64,786,564 (1882), below the L.E. 768,227 and 662,935 printed for slow goods as a whole (100 piastres to the pound).
- Egypt expenses (page 51): both years add up.
- East Africa 1957: working expenses add to 14,028, printed 14,027. 1959: railway earnings add to 19,515, printed 19,514. Rounding. The balance lines for 1956 to 1959 do not equal earnings less expenses, one more reason they are not used.
- Senegal 2008: the text swaps the 2007 and 2008 figures that the table gives; the table is used. The text says suburban passengers fell 15.8 percent; the two numbers give 9.4 percent, and the report's chart shows 2007 below 2008 at about 3.6 million, so the printed 2007 number is doubtful. It is kept as printed.

## Sites skipped
- libsysdigi.library.illinois.edu: its colonial reports now redirect to a notice that the server is retired.
- lachambre.be: one Congo document would not load. dekamer.be: the Congo budget paper opened but has no railway figures.
- dailynews.co.tz: database error. microdata.nigerianstat.gov.ng: the report only downloads as a file, so it was not read.
- vie-publique.sn: republishes the statistics agency's reports; the agency's own site was used.
- entreprises-coloniales.fr: typed extracts, not opened.
- openknowledge.worldbank.org and HathiTrust: not opened, as instructed.

## Gaps
- Nothing yet for Algeria, Tunisia, Gold Coast/Ghana, Congo, Angola, Ethiopia-Djibouti or Uganda on its own. No cocoa, copper or ivory. Nothing before 1877, and nothing between 1959 and 2004. The best next sources are in leads-059.csv.

## Tool note
- The shared build script does not know "L. E.", "3/-", "mill." or "N537 million" as money, so it refused correct quotes. The batch was built through a small wrapper outside the repo that adds those marks; the shared script was not changed.

## After the check
- All 121 records kept; the checker changed source labels, quotes, summaries and game notes. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.
