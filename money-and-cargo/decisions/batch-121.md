# Batch 121 - Italy, 1870s and 1880s (1950s still empty)

- 75 records: 21 rates, 10 fares, 4 wages, 10 costs, 2 accounts, 28 shipments. Two game-notes rows (1870s, 1880s).
- Sources, both read from page images on archive.org: the Ministry of Public Works railway statistics for 1877 (Roman railways section, printed pp. 256-264, with 1876 beside 1877) and for 1881 (tables 13, 14 and 15, printed pp. 378-388).
- Money: the pages say lire and centesimi. They do not say gold or paper in the parts read, so the field says only lire.
- Years are the calendar years named by the tables. The 1881 tables print no year themselves, so the year comes from the book's title page.
- Fares and rates are average receipts printed by the ministry, not ticket or tariff prices. Rate kind is "average".
- Fuel, water, repairs and engine crew pay are per useful train-kilometre. The two pay lines are what the railway spent on a group of staff, not one person's pay.
- Freight revenue in the accounts is slow goods only. The tables print no net result, so that field is empty.
- 1881 rates use the general average column. For Calabro-Sicule the ordinary-price figure per tonne-kilometre is too blurred to tell 0.067 from 0.087, so only the general average (0.086) is quoted.
- The scan of the 1881 volume shows "Digitized by Google" and no "Original from" line. Its title page has a small "UM" library mark. It is not the 1880 volume, which was not opened.

## Total checks
- Match: Roman railways goods by kind 1877 and 1876, goods by class both years, receipts and expenses both years. Average receipts per passenger, per tonne, per tonne-kilometre and per train-kilometre were divided again and agree to the last digit or within one unit of it. 1881 coal, cereals, building stone, timber, drinks and firewood columns match their printed totals.
- Traction costs 1877: on recheck the ten lines add up to the printed total exactly. The first reading was 8.80 lire short because of two misread digits: engine cleaning is 212,069.61 and crew pay is 630,287.32. The 1876 column matches.

## Sites
- ebiblio.istat.it: refused earlier batches (403), not tried.
- parlamento.it, Senate report 352120 (1906-1954 accounts): no refusal, but the file did not finish loading in the browser in two tries of over a minute. The page fetcher's figures were not used.
- bancaditalia.it, 1956 report: seen by the page fetcher only; no figure used.
- trenidicarta.it and the 1880 statistics volume: not opened, as instructed.

- archive.org: the browser opened every page image used, and the page fetcher read both items' record pages. A last check of two page images with the page fetcher came back as a general server error, not a refusal.

## Gaps
- Nothing for the 1950s. No pay by job, everyday prices, rails, ties, tolls, taxes or insurance. No goods movement with start and end stations or by season. In the 1870s only the Roman railways are covered.

## After the check
- 75 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
