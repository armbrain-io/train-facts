# Batch 067: Switzerland, Denmark and Finland

## Choices
- Money is kept as printed: Danish kroner and øre, Finnish marks and penni, Swiss francs, centimes and Rappen. The Danish state railway results of 1900 to 1904 are in British pounds, because the British author of the 1905 book printed them that way.
- Danish rates are for a truck-load of ten tons. The page does not say which kind of ton. "New" rates are dated 1903, because the text puts the increase in July 1903. "Old" rates have no year.
- Danish tonnage of bacon, butter and eggs is for "a single year". The book does not say which, so the year is empty.
- Finnish 1889 accounts are split by line. The six lines add up to the state total in every row used. Kouvola-Kuopio opened on 1 October 1889, so its row covers about three months.
- Finnish 1873 and 1882 accounts are in thousands of marks.
- Finnish prices of 1870 to 1890 are official prices for taxes and public labour duty, set each November. They are not shop prices, and the day's work is not a wage paid. They are filed as everyday prices.
- Finnish tree cone rates (pine or spruce, the page before says) have no year on the page read. The page speaks of "the railways", so no company name is given.
- Frauenfeld-Wil was a narrow street railway of about 18 km. Its report was written by its own operating manager. Fares and the baggage rate have no year.
- Frauenfeld-Wil freight income covers baggage, animals and goods.
- Swiss accounts of 1868 give receipts only.
- The charges in the Gotthard treaty and in the Frauenfeld-Wil goods concession are upper limits, so they are not rate rows.
- Split years are written as printed (1900-1901).

## Total check
- Finnish goods by kind add up to the printed total in 1884 (516,096) and 1889 (854,024). Receipts and expenses in table 48 add up for every line. Table 46: the months of 1873 and 1889 add up to the year, and the parts of 1873 and 1882 add up.
- Swiss receipts of 1868: all three columns add up to the printed totals. Suisse Occidentale and Nordostbahn are each one franc off between their parts and their total.
- Frauenfeld-Wil: the 1888 transport total is printed as 83,236, but its parts add up to 86,236, which fits the total receipts of 86,271. The printed surplus leaves some receipts and the "various" costs out, so net result is empty.
- Frauenfeld-Wil averages were checked by dividing income by traffic.
- The 1866 Swiss coal note gives 8.83 kg per kilometer, 5,315,253 km, 51.97 francs a tonne and a yearly cost of 1,508,026 francs. These do not agree. Only the price is used.

## Sites skipped or limited
- doria.fi (Finnish railway reports): the page fetcher said robots are not allowed. Skipped.
- paperspast.natlib.govt.nz: the page fetcher got a bot check. Not opened in the browser. Other hosts with the same papers were not used.
- The Danish railway commission report of 1898 (heritage.cvt.dk): the page fetcher got a client error. Skipped.
- Some otos.stat.fi files gave the page fetcher a client error or download instead of opening. Only the 1892 yearbook, which opens in the browser, is used. Two of the files that gave a client error were tried this way: the 1926 yearbook was also opened in the browser and only downloaded, and nothing from it is used.
- dst.dk (Danish statistics) and dam-api.bfs.admin.ch (Swiss statistics): the browser timed out every time. The page fetcher could read them, but its answers are not used for figures. See leads.
- tidsskrift.dk: files download and cannot be shown. No figure used.
- sses.swiss opened normally this time.
- openknowledge.worldbank.org and HathiTrust were not opened.

## Where the scans come from
- The 1905 book on railway rates was scanned from Cornell University Library's copy.
- runeberg.org is a volunteer archive. Its page for the forestry journal was read on the scan.

## Gaps
- No pay rows. Danish railway pay is in a file that could not be shown on screen.
- Nothing after 1917, and nothing from before 1866.
- No mountain lines, no Swiss federal railways, no Danish private lines.
- No Danish fares and no cheese rates.

## After the check
- 77 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
