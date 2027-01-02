# Batch 504 - Portugal, 1868 to 1877
- 93 records: 17 yearly accounts, 70 shipments, 6 pay rows for state telegraph staff. All are from the 1870s except two accounts rows for 1868 and 1869. Nothing was found for the 1920s or 1940s, and there are no fares, freight rates or railway pay.
## Sources
- Geographia e estatistica geral de Portugal e colonias, Lisbon, Imprensa Nacional, 1875 (archive.org Google scan geographiaeesta01perygoog, listed there as not in copyright): title page and pages 191 to 198.
- Le Portugal en 1878 (archive.org Google scan leportugalencon00lemagoog, listed there as not in copyright): half title and pages 129 to 133. The page with the printing year was not opened, so the source label says only that the book is about 1878.
- Neither scan shows a HathiTrust or "Original from" mark on the pages opened.
## Choices
- Money is réis. The 1875 book prints 226:760$000, entered as 226760000: the last three digits after $ are réis, and the colon and the dot mark thousands. The quotes keep the printed form. The 1877 table in the French book prints the same kind of sums in plain reis (427.982.195), at the same scale.
- The batch was built with a scratch copy of tools/build.py whose number check also ignores ":" and "$", because of this way of printing sums. The tool in the repository was not changed and will report false mismatches on these rows.
- Line names are kept as printed in each book. "Nord et Est" and "Linha do norte e leste" are not merged.
- Freight revenue: for the south and south-east line it is goods, livestock and carriages. For the north and east line it is the whole slow-train total with storage and sundries. It is left empty for 1871, 1872 and 1873, where the total is too faint to read safely.
- Expense is printed only per kilometer, so operating_cost and net_result are empty.
- Passengers on the north and east line for 1868, 1869 and 1871 are left out: a digit is blurred.
- 1875-76 receipts of the south line (430:566$000) are a budget figure, not a result. Left out. 1873-74 receipts (377:509$000) overlap the 1873 row and were left out.
- Livestock revenue is one sum for all animals, so it has its own row without a count.
- Telegraph staff: the salary lines do not print the period, and the line guards' 300 réis stands beside a daily rate without repeating "daily", so per_unit is empty there.
- Lighthouse pay on page 198 is not clearly dated. Left out.
## Sums checked
- South and south-east line, 1870 to 1873: passengers plus goods equals the total in all four years.
- North and east line: fast plus slow equals the total on page 197 in 1868, 1869, 1870 and 1874.
- North and east line, fast trains: the printed columns add up to less than the printed total (1868 by 10:742$000, 1869 by 5:992$000, 1870 by 3:442$000, 1873 by 4:019$000, 1874 by 4:354$000). The page does not explain it.
- North and east line, slow trains: 1868 adds up to 1$000 less than printed; 1869 and 1874 agree. The first digit of the 1874 goods revenue is faint and was settled by this sum.
- 1877 table: lengths and receipts add up to the totals. Receipts per kilometer do not match receipts divided by length for Porto à Povoa, Nord et Est, Minho, Douro and the total. Both facts are in the summaries.
## Looked at without result
- Commerce Yearbook 1930, volume 1 (archive.org): word search shows only United States trade.
- German statistical yearbook 1930, page 70*: read on the scan, no Portugal row. The 1941/42 volume has Portugal only for 1937 to 1939, according to the page reader (in leads).
- Portugal, a survey of her wealth (1922): word search shows railways in the colonies, little on Portugal itself.
- archive.org word search failed with an error on both books used here, and its plain text was cut short, so the rest of both books was not searched.
- No site refused the browser. cp.pt was not opened.
## Gaps
- 1920s and 1940s are still empty. Research stopped at the usage limit.
## Check
- Now 87 records: the 6 state telegraph pay rows were removed on checking (not railway pay, nothing in the batch to compare them with). All other figures matched the scans. Details are in batch-504-check.csv.
- Two baggage tonnage rows (SHIP-504-055 and -059) were removed: a smudged digit made each figure a guess.

## After the check
- 85 records kept, 8 removed. `tools/build.py` must not be rerun for this batch from the old data file.
