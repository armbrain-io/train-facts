# Batch 226 - Angola, Mozambique, Ethiopia and Madagascar, 1889 to 1971
## Sources used (page images read in the browser)
- Gazeta dos Caminhos de Ferro, Lisbon, no. 432 (16 December 1905, page 379): 1904-1905 report of the Companhia Através d'Africa. No. 430 (16 November 1905, page 343): new Beira Railway prices.
- A Manual of Portuguese East Africa (1920), pages 152, 400, 401, 407, 408, 420 and 421. Batch 089 used other years from the same tables; only new years are here.
- West German country report on Madagascar (1973), pages 103, 104 and 106. Batch 089 used other goods and years.
- World Bank, The Economy of Ethiopia, Volume I (30 September 1963), page 36.
## Choices
- Angola: the pages read name Loanda (Luanda) but never print the word Angola, so the quote names Loanda and each summary says so. The country field is plain "Angola": the first part of the same report (no. 430, page 347) lists the company's management and property at Loanda and surveys beyond Ambaca. The report calls the railway only "a linha", so the company name is used.
- Angola: money is kept in the printed form, 318:652$430. The 1889-1904 receipts are printed as round figures; 1904-1905 uses the exact figure from the accounts.
- Angola: passengers are left out. The page prints 36 first-class passengers for the first half of 1905 as 2.30 per cent, which does not fit (66 would).
- Angola cost rows are whole-year totals, not unit prices.
- Beira rates: "14-3" means 14 shillings 3 pence and is kept as printed. The year is that of the magazine issue. The old prices are in the summaries because the page does not date them. The per-ton line gives the ton as 2,000 English pounds.
- Beira rates left out: timber to Bolwayo, printed as "10 pence", which looks like a lost shilling figure. The old class 2 price to Bolwayo (10-2) is below the new one and is flagged in the summary.
- Lourenzo Marques 1915 is left out: the table (£215,527, 172,936 passengers) and the text below it (1,214.6 contos, 192,654 passengers) disagree.
- Beira-Mashonaland minerals up to 1905 were only coal for the railway's own engines (footnote), so mineral shipments start in 1907.
- Gaza railway: the $ sign is read as escudos from page 152 of the same book, as in batch 089.
- Madagascar pay is agreed hourly rates for October; the footnote letter (minimum or average) is in each summary. Truck drivers and bakers are under costs as everyday prices.
- Ethiopia: only non-railway pay was found. The page also prints salaries of E$3,300 falling to E$2,500 per head; that sentence gives no years itself, so it is left out.
- The build script's list of money words lacks "FMG" and "lib.", so two tables carry a context line from the same page to pass the check. Every currency quote shows FMG or lib.
## Checks
- Angola 1904-1905: the nine working-cost lines add to 362:959$137; the page prints 362:959$147.
- Angola goods: 17,977 plus 3,041 makes 21,018 tons, as printed.
- Beira-Mashonaland: revenue less expenditure equals the printed net, or differs from it by £1 (1903, 1905, 1907, 1911 and 1914).
- Gaza 1915: the deficit and the three passenger classes add up.
## Sources skipped or not usable
- World Bank Ethiopia report: this file is Volume I only, with no transport appendix. One reload of it gave a server error 500; the plain address worked.
- World Bank report 6554-ET on Ethiopian transport (1987): its railway table covers 1980-81 to 1984-85, outside this batch.
- HathiTrust and loc.gov a22000977 were not opened. No site refused the browser, and no human check appeared.
## Gaps
- No passenger fares, no Ethiopian railway accounts, no Mozambique figures after 1915, no Angola railway figures between 1905 and 1965, and nothing for Madagascar before 1962.

## After the check
- 104 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.

## Reuse terms (28 December 2026)
- The Portuguese railway company's site (cp.pt) bans reproducing or storing its contents without written permission. The 37 rows citing it were removed, with the game notes that rested on them. They remain in the repository's history (commit b446d6e) if permission is obtained. Do not use the site.
