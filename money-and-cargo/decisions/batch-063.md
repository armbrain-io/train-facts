# Batch 063 - Portugal, 1856 to today

98 records before checking: 29 rates, 24 fares, 0 wages, 13 costs, 24 accounts, 8 shipments, plus 7 game notes.

## Sources used
- Gazeta dos Caminhos de Ferro (Lisbon railway magazine), read page by page from the scans on cp.pt, the site of the national railway CP. Several 1888 and 1900 pages carry CP's own archive or museum stamps on the paper. The checker saw no mark of the Lisbon newspaper library on any cited page. No page says who made the scans, and the source type says so. Issues 6, 8 and 10 (1888), 289, 295, 296, 298, 300, 302, 303 and 312 (1900), 774 and 778 (1920), 1094 (1933). The 1888 issues have the official tariff sheets bound in at the end.
- CP annual report for 2024 (p. 31-32) and CP fare lists valid from 1 January 2026, opened on 23 December 2026.

## Choices
- Money: réis and milréis in the 1883-1900 rows (1$000 is one milréis; 1:000$000 is one conto), escudos in 1919-1933, euros now. Amounts keep the printed form, including the mixed use of : and . for thousands.
- Tariffs with distance steps keep the source's own words in the distance column ("até 100", "de 101 em diante"), because one number would be wrong. Distances are in kilometers.
- Poultry wagons (1900) are priced in Spanish pesetas, as printed. They are dated by the issue they came with.
- The 1920 row with 100 percent is a surcharge on all rates, not a money price; its currency is empty.
- Amieira spa prices and fares are dated by the issue (July 1888). Pre-war coal has no year.
- The Alfa Pendular list prints no money sign, only a footnote about "cêntimos"; the currency quote is from CP's suburban list of the same date.
- The four 1900 rows for Sul e Sueste, Minho e Douro, Guimarães and Póvoa cover part of the year; each summary gives the last day.
- The page used for the 1931 and 1932 receipts speaks only of "a Companhia"; the rows therefore use the names of the lines, not the company.
- Companhia Nacional 1919: receipts and costs are the magazine's corrected figures (with the surcharge share and staff allowances).

## Checks and mismatches
- Added up: receipts less costs for 1883-1887, 1898, 1899 and 1919; the cost chapters of 1899 (57:222$500); the 1932 receipts and the 1931 Tâmega receipts; passengers and tons by line for 1899, 1918 and 1919; the CP 2024 tables. All match, except as below.
- 1931, northern lines: the fast-goods receipts look like 303.450$53 on the scan, but the total and the printed difference need 306.450$53. Fast goods are not used.
- Companhia Real 1899: slow goods are printed as "94.9948" tons, which is misprinted, and the averages of 2$426 a ton and 16.01 réis a ton-kilometer do not divide out. None of these is used. For fast goods the average of 7$322 a ton fits the printed trip length but not the printed tons (7$646); this is said in the row. The 336 réis per passenger does not divide out either (320); also said.
- Sea-bathing tickets: the printed counts do not subtract to the printed difference, so only the money is given.
- Companhia Nacional 1919: the printed total of fast goods repeats the 1918 total; not used. Receipts per kilometer for 1918 and 1919 are printed under the wrong years; not used.

## Sites skipped
- hemerotecadigital.cm-lisboa.pt showed a "verify you are not a bot" page. It was left alone and nothing from it is used.
- www1.cp.pt and www2.cp.pt (staff magazine Boletim da CP, 1929 to the 1960s) and ine.pt (statistical yearbooks) could not be reached in the browser: connection failures (www1 and ine.pt tried twice, www2 once).
- openknowledge.worldbank.org and HathiTrust were not opened.

## Gaps
- No wages by job: none of the pages read gives them. Nothing for 1856-1882, 1901-1917, or 1934-2023. No cork, sardine, port wine or ore rates; the 1888 fish and cattle sheets of the main company are in the leads.
- The southern state lines (Sul e Sueste) are covered only by its 1888 tariffs and 1900 receipts.

To rebuild: run tools/build.py, then the translation step. Do not rebuild after the checker has made fixes.

## After checking
- All 98 records kept. No row was found twice in another batch. Every change is in batch-063-check.csv.

## After the check
- All 98 records kept; wording, quote and source-type fixes. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.

## Reuse terms (28 December 2026)
- The Portuguese railway company's site (cp.pt) bans reproducing or storing its contents without written permission. The 98 rows citing it were removed, with the game notes that rested on them. They remain in the repository's history (commit b446d6e) if permission is obtained. Do not use the site.
