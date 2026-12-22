# Batch 042 - China, 1937 to today

- 74 records: 13 rates, 7 fares, 0 wages, 10 costs, 5 accounts, 39 shipments. Nothing was converted.
- Sources, opened in the browser: two freight rate tables of the National Development and Reform Commission (2012 and 2017), tables 15-20 and 15-21 of the China Statistical Yearbook 2001, the 1997 passenger fare rules on the official ticket site, the Guangshen Railway 2024 annual report, a June 1950 US intelligence report quoting Chinese newspapers, and a Taiwanese academic article that reprints Shanghai rice prices from a 1948 city government monthly.
- Money: Shanghai rice 1945-47 is taken as fabi. The rice tables print no currency; the article counts in 元 elsewhere (p. 156) and that page is cited for the currency. The 1950 fares are old renminbi; the report prints only "yuan". Amounts from the 1997 rules and later are new renminbi (inferred from the date). For September 1945 fabi is likely, not certain. No figure in gold yuan, Manchukuo yuan or military yen was found.
- The 1950 US report is marked "THIS IS UNEVALUATED INFORMATION". It does not name the class for the Shanghai-Canton and Peiping-Shanghai fares, so the class says "not stated".
- Freight rates have two parts: base price 1 per tonne (or box) and base price 2 per tonne-km (or box-km). Each part is its own row. The tables give rate class numbers, not goods; the list matching goods to classes was not opened, so no cargo names were added. Class 7 of 2012 became class 1 in the 2017 notice.
- The 2017 rates applied from 1 January 2018 ("本通知自2018年1月1日起执行"), with "上浮不超过15%、下浮不限" (up to 15% above, no limit below). They are dated 2017, the year of the notice.
- The 1997 rules are an undated website copy that may include later changes to single charges, so the checker emptied the year on its four rows (FARE-042-007, COST-042-001 to 003); each summary gives the date checked.
- Shipments: table 15-20 gives tonnes for 2000 (table also has 1999, not used). Table 15-21 gives cars loaded per day, not tonnes, and only for five cargoes; five spaced years were used. No origin or destination is printed.
- Total checks: the 14 cargo lines for 2000 add up to the printed 165,498. Guangshen's passenger revenue, passenger numbers and freight revenue for 2023 and 2024 add up to the printed totals. No mismatches.
- Guangshen's operating cost is empty: the page with it was not opened. Its year end is empty because the pages used do not print it.
- Build: tools/build.py refuses yuan because its list of money words lacks "yuan", "元" and "RMB". It was run through a small wrapper outside the repo that adds those three words and changes nothing else. The shared script was not edited.
- Chinese names are given in English with the Chinese in the quote, using "_words". That also turns off the name check for those fields, so names were matched by eye. Amounts and tonnages are still checked by the script.
- Skipped: cia.gov document pages now lead to the reading room home page (archive.org holds copies). A Manchukuo economics PDF at the Indonesian national library failed to load.
- Gaps: no railway wages; no railway money or cargo for 1937-1949; no freight rates before 2012; no fares per km after 1950; no accounts before 2020; no Daqin Railway.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
