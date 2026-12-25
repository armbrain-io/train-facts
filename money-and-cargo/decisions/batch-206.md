# Batch 206 decisions: unusual cargo, 1850 to 1960

- Six sources were used: a British law handbook of 1893, a French shipper's guide, a Chilean rate book of 1910, a Canadian tariff of 1910, an 1854 freight sheet and the Western Australian rate book of 1935. All rows are published rates.
- United Kingdom: the figures are legal maximum rates, not what each company charged. Each scale is marginal: the rate for the "next 30 miles" applies only to those miles. The milk scale is different: one price per gallon for the whole trip. The book says the orders come into force on January 1, 1893 "or such later date as the Board of Trade may direct"; the year is given as 1893 and each summary carries this warning. Specie, bullion and wild beasts had no fixed rate ("Such reasonable sum as the company may think fit"), so there is no row.
- France: the pages carry no date. The year is empty. The latest dates seen near the price are court rulings of January and February 1905. The folder name on the host site says 1907, which is not proof. The host, ekeving.se, does not say where the scan comes from; earlier batches used the same site and no holder mark was seen. Batch 027 has an undated 0.36 franc rate for oysters and fish from another book; the rate here is lower and both stay.
- French prices printed as "0 fr. 24" are written 0.24. Those rows use the _words switch because the script cannot match the printed split, as does the Chilean "un peso" row and the British "ten shillings" row.
- Chile: batch 057 already has corpses by kilometer and large animals by goods train, so only treasure and large animals by passenger train were added. The treasure rate itself is half a percent of value, not a sum of money, so it is told in the summary of the minimum charge row.
- Canada 1910: the tariff prints "c" and "$" only, so the currency is kept as printed.
- Buffalo, Brantford & Goderich 1854: the sheet names no country and does not say which cents, so country is empty and the currency is kept as printed. The rules at the foot of the sheet are cut off in the scan and were not read. Faint figures (Caledonia, Wainfleet, Canal Feeder) were left out.
- Western Australia: batch 048 has the 1953 circus rates and batch 047 other 1935 goods; the 1935 circus rates are new.
- Not found in the time available: bees, theatrical scenery and racehorse rates. No Indian or German tariff was read.

## Skipped
- A page address for the Madras Railway search was too long for the page fetcher; the book is in the leads.
- Archive.org limited page fetches for a short time on some catalogue searches. Nothing was reached another way.
- No site refused the browser. HathiTrust and irishstatutebook.ie were not opened.
- Sacramento & Placerville tariff 1880 on archive.org (cscrm_000369): three of its page scans were opened and showed only instructions to agents.
- Luxembourg gazette 1909 no. 17: seen only through the page fetcher, which found rules but no rates.

## After the check
- All 69 rows were compared with their pages and kept. The changes are in batch-206-check.csv.
- France: the fast train heading has a footnote that adds a receipt and registration charge to each shipment. The summaries now say so. The words "general tariff" were taken out of the railway name because the price table is not labelled that way.
- Chile: the 50 and 100 percent additions for express and luxury trains stand in the part on ordinary baggage and parcels, before the special rates used here, so they are not in the summaries.

## After the check
- 69 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
