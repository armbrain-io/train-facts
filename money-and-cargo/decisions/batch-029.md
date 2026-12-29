# Batch 029 - France, 1914 to today

- Main source: the Annuaire statistique de la France 1951 (government yearbook with tables going back over many years), read on page scans at archive.org. Present-day sources: the transport regulator (ART) reports published in June 2026, the SNCF results statement for 2025, an audit office report on regional trains (2009), a government note on transport pay in 2024, and the SNCF tariff book dated 24 November 2026.
- Money: everything up to 1950 is in old francs (used before 1960) or centimes. Nothing in this batch is in new francs. Rows from 2002 on are in euros. Nothing was converted.
- Numbers: "5.391" and "26 294" are written 5,391 and 26,294; "12,15" and "3 25" are written 12.15 and 3.25. Quotes keep the printed form. In quotes, "..." joins the column heading, the year and the figure of one table cell.
- Years are calendar years as printed. No financial year end is printed, so that field is empty.
- 1914 to 1920: the yearbook covers the large networks only, from a trade journal (note on scan page n192). From 1921 the network of Alsace and Lorraine is included. From 1928 tonnes include goods sent by fast trains. From 1930 the way tonnes are counted changed. From 1938 the SNCF counts a tonne once, however many networks it crossed.
- 1950 figures are printed with a star: provisional.
- Bread prices: the first two digits of the year are cut off on that page. The year is cited from the facing page, where the same rows are printed in full.
- Pay rows up to 1950 are for Paris building and metal trades, not railway staff.
- Metro rows hold passengers and length only; the table has no money.
- Regulator averages (euros per 100 passenger-kilometres) are money taken per kilometre travelled, not ticket prices. Track charges for 2024 come from a box headed "euros constants".
- Tariff book: the English edition was used. On-board prices are for distance bands, not named towns.
- The regulator says rail freight cost less than 4 euro cents per tonne-kilometre in 2024. That is an upper limit, not an amount, so there is no row for it.

## Total checks
- Receipts less expenses equal net in every yearly row, within 1 (million in the main table, thousand for local lines) through rounding.
- Passenger totals equal the three classes for every year used. They do not in 1921, 1929, 1932 and 1939, so no passenger figure is given for 1932 and the other years were left out. For 1926 two digits look swapped (800,597 against 800,957 by adding), so it was left out too.
- Cargo by type adds up to the printed total for 1932 and 1937. For 1926 the total is 4,586 thousand higher, which is exactly the vehicles and livestock column.
- 1929 coal is misprinted (16,579, the same as fertiliser), and the 1930 tonnage in the main table repeats 1931. Neither is used.
- Average rate and fare times traffic comes out below total receipts, as it should, except in 1932 and 1936, where it is a little above. Both rate rows say so.
- The average fare for 1924 (8.84) is higher than for 1925 (8.03), which looks odd, so neither is used.
- Tonnes for 1928 differ between the main table (350,898 thousand) and the cargo table (296,375 thousand). Only the first is used.
- SNCF 2025 branches add up to the group total after the printed eliminations.

## Sources skipped
- www.senat.fr and www.ccomptes.fr: connection timed out in the browser (senat.fr tried again once). Copies on another Senate address were not used.
- temis.documentation.developpement-durable.gouv.fr: "not found" for the two files opened in the browser.
- Assemblée nationale questions, the Fourastié price series and the INSEE freight note: the files only download, so they could not be read on the page. Not used.
- A France Travail job advert for an SNCF driver was closed.
- Gallica was not tried. No site showed a CAPTCHA.

## Gaps
- Nothing between 1951 and 2001. No new-franc rows, no early TGV prices.
- No pay for railway jobs before 2024, no accounts for single companies between the wars, no rates for named goods or routes, nothing on mail or cars, no fares by class before 2026, and no seasonal figures.

## Checker notes (December 2026)
- All 99 records were compared with their pages. No figure was wrong; fixes are to quotes, units and footnotes (batch-029-check.csv).
- The audit office report (ACCT-029-021 to 024) was read at www.vie-publique.fr, the government's own public report library, and it opened there. The audit office's own site had timed out; it did not refuse.
- The 1932 and 1936 gap was worked out again: average rates times traffic give 12,811 and 10,729 million, against printed receipts of 12,488 and 10,391 million. All three figures are as printed; the yearbook does not explain it.

## After the check
- All 99 records kept; 50 changed. The audit office report was read on vie-publique.fr, the government's own public report library; the audit office site had only timed out, not refused, so those rows stay. `tools/build.py` must not be rerun for this batch from the old data file.

## Moved to batch 401 (28 December 2026)
- 9 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.

## Moved to batch 401 (28 December 2026)
- 1 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
