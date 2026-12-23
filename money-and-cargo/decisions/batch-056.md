# Batch 056 - Argentina, 1857 to today

- Main sources: the Mulhall handbooks of 1869, 1875 and 1892, "The Railways of South and Central America" (1914 manual), the "Baedeker of the Argentine Republic" (1914), two essays on fcbap.ca that copy company reports and the government railway statistics (second-hand), and the transport regulator's yearly reports for 2019 and 2023.
- Money: each row says which money it uses. Early accounts for 1866 and 1867 are printed with no money unit, so currency is empty; other sums on the Western Railway page are in paper dollars ($ m/c). The 1912 and 1920s figures are gold pesos. The 1914 manual prints pounds and US dollars at $5 to the pound; pounds are used where printed.
- The two fcbap.ca essays are the author's own work and name their sources: directors' reports for the year to June 30, 1925, and volume 37 (1928) of the government railway statistics. The original reports were not seen. Average freight per ton is the author's sum; the pounds and tons behind it are in each summary and were spot-checked.
- Undated prices in the 1869, 1892 and 1914 books have an empty year; the summary gives the book's date.
- The 1914 guide prints francs without saying which country's, and "$" or pesos without saying paper or gold; the rows keep the printed words. The Chaco forest figures come from a French traveller, who gives the water figures "with all reserve".
- The sleeper price page prints a cost of about 3 francs, a price of 9.60 francs and a profit of 7.60 francs, which do not fit together. Only the sale price is a field.
- The 1960 rows are planners' estimates of operating cost. No kind on the list fits, so kind is "other: operating cost".
- 2019 rates come from numbers printed on the regulator's bar charts. The regulator's initials are kept as the railway name. The distance is the average haul.
- 2023 fares are averages per paying passenger (defined in the report's glossary, page 71) on Buenos Aires commuter lines, not ticket prices.
- "Carting" is a road rate, kept for comparison with rail.
- tools/build.py was not changed.
- The check removed RATE-056-013 (wood) and RATE-056-014 (oxen): their pages do not say the freight was by rail. Every change is in batch-056-check.csv.

## Totals checked

- 1928: the 20 railways add up exactly to the printed totals for expenses (208,700,879), revenues (289,619,581) and kilometers (36,645).
- 1912-13: receipts less expenses equal the printed net for all five companies. Buenos Aires and Pacific grain and vine products add up to the printed totals in tons and pounds for 1912-13.
- 1912, all railways: receipts less expenses equal the printed profit.
- The manual says the Central Argentine had the largest gross receipts in 1912-13, but its own page for the Great Southern prints more. Both are kept.

## Sites skipped

- magyp.gob.ar (Ministry of Agriculture freight rate tables 2019 to 2024): did not load in the browser (connection timeout). Not used.
- openknowledge.worldbank.org (2010 report on Argentine logistics): the browser got a consent page and a bot-trap link instead of the report. Not used.

## Gaps

- No fares before 2023, no railway pay by job after the 1860s, and nothing for the 1880s, 1930s to 1950s and 1970s to 1990s.
- No sugar or yerba shipments were found. Sugar and yerba traffic should be in the government railway statistics, which were not found as scans.
- "Railways of South America, Part 1: Argentina" (1926) was not found as an open scan.

## After the check
- 96 records kept, 2 removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
