# Batch 280 - Korea, Taiwan and Manchuria, 1900 to 1975: pay and fares

- One strong source used: the Taiwan Government-General railway annual report for the 1936 financial year (昭和十一年度), National Diet Library Digital Collections item 1114126, marked as open on the internet and public domain. All numbers were read on page images.
- All records are for Taiwan. Korea and Manchuria are not covered here: Korean pay and fares for 1907 to 1916 are already in batches 060, 082, 146 and 244, and no new open source for either place turned up within the reading limit. See leads-280.csv.
- Years are financial years, labeled by the report's own year name (Meiji 33 = 1900, Showa 11 = 1936).
- Fares are the printed average paid per passenger on the main line (本線), not tariff fares; the table does not split classes. 22 of the 38 printed years were taken. The table also has the Taitung line (臺東線), and the Yilan line (宜蘭線) separately for 1918 to 1923.
- Rates are printed averages per ton for wagonload traffic (貸切扱), kept as rate_kind average. 27 of 40 rows were taken. Every row was checked: charges divided by tons, ton-kilometers divided by tons, charges divided by ton-kilometers.
- Mismatches found in the source: cement on the main line prints 2.423 yen a ton but the printed charges and tons give 2.403 (kept as printed, said in the summary). Sand and gravel on the Taitung line prints an average haul of 38.3 km but the ton-kilometers give 3.83, so that row was left out.
- Found by the checker: liquor on the Taitung line prints 4.66 sen a ton-kilometer but the figures give 4.64 (said in the summary). One digit of the Taitung timber charges is worn (3 or 8), so that total is left out; the 0.812 yen average fits either way.
- The unit 瓲 is kept as printed (ton); the page does not say which ton.
- Pay: averages by rank and by workshop are printed in Japanese numerals. Each printed average was checked against people and total pay. "People from Japan proper" and "from Taiwan" translate the report's own headings 內地人 and 本島人.
- Prices are what the railway paid for stores: average price, with highest and lowest in the summary. Each was checked against the printed percentage change from the year before. One tie wood was left out because its name could not be read for certain.
- The money is yen (円 or 圓) as printed.
- The build was run through a small wrapper that reads Japanese numerals and era years strictly and adds 圓 as a money word, so no row needs "_words".

## Skipped
- archive.org, Annual Report on Reforms and Progress in Chosen 1916-17: marked "Digitized by Google / Original from Princeton University", so treated as a HathiTrust copy. Only its title page was opened.
- archive.org full-text search for Terry's guide: client error. Not used.
- lib1.kostat.go.kr (Korean statistics yearbook): connection timed out; not a refusal.
- Fifth Report on Progress in Manchuria to 1936: a word search showed no pay table.

## After the check
- 89 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
