# Batch 043 - India, 1853-1899

- Sources, all read from page images on archive.org: yearly reports to the Secretary of State on railways in India (1859 to 1876-77), railway administration reports for 1884-85, 1885 and 1894-95, and the government's Prices and Wages in India for 1893.
- Where the scans come from: the 1894-95 report carries a stamp of the library of the Bombay Branch of the Royal Asiatic Society. The archive.org records for the railway reports name no source. The price and wage book is from the West Bengal Secretariat Library, as its archive.org record says.
- Money: rupees, annas and pies (16 annas to the rupee, 12 pies to the anna). Reports up to 1876-77 print pounds and pence, and so do a few 1885 averages; those are kept in pounds and pence. Nothing was converted between the two. Indian digit grouping is kept (3,64,26,406 is 36,426,406).
- "INR (Rs a p)" means rupees-annas-pies as printed, for example 39-3-0. The wage and price book prints a crossed R for rupees and uses decimals of a rupee.
- A maund and a ser are Indian weights. The 1894-95 report takes a ton as 27.22 maunds.
- Fractions such as 2½ pies are written as decimals, with the printed fraction in the quote.
- Fares and rates of 1853 to 1859 carry the year printed over the tariff. "Charges now in force" in the 1869-70 report are dated 1869-70. The average charges and the "last year" grain figures in the 1876-77 report, the Raneegunge coal charge and the Delhi to Howrah grain rate have no date on the page, so the year is empty.
- Many quotes join a column heading to a row; "..." marks what was left out. Accounts for 1894 run over two facing pages. The facing page has no railway names, so rows were matched by position and each was checked: gross less expenses equals the printed net.
- "Coaching earnings" are entered as passenger revenue; the summaries say so.
- For 1860 the page prints no total or profit for each line, so those fields are empty. The 1868 rows hold passengers and line length only.
- About 40 further rows were read and checked but left out to keep the batch near the size asked for.

## Total checks
- 1859 receipts: the parts add to £382,025, the page prints £382,425. The 1860 column adds up. Only 1860 was used.
- 1876: goods and passenger columns add up. The total receipts of the lines add to £8,360,883, the page prints £8,369,883. Total less expenses equals net for each line used.
- 1876, Great Indian Peninsula: passengers, goods and miscellaneous add to £2,236,180, the page prints £2,236,171. Kept as printed.
- 1894 fares: the last facing page (173) is headed 31st December 1893, but the title leaf, page 171 and the chapter text all say 1894, so 1894 is used.
- 1894 cargo, all railways: the tons column adds up. For the East Indian, salt prints as 8,801 tons, which cannot be right; the total needs about 288,801, so it was not used. The East Indian earnings column adds up to its printed total, Rs 3,33,08,368 (re-read and re-added by the checker; the first reading was Rs 20,000 out).
- 1894 cargo, Bengal-Nagpur: the tons column adds up (rows not used in the final set).
- The daily pay of Lahore fitters in 1893 prints as 0.0, so only the monthly figure is used.

## Sites skipped
- dspace.gipe.ac.in holds the same railway reports but showed a bot check in batch 044. It was not opened.

## Gaps
- Nothing between 1894 and 1899. No company accounts or cargo tonnages for the 1880s. Hill lines are missing: the Darjeeling line was not in the tables used. No rails, ties, water or tax costs. No newspaper or guide book was opened.

## After the check
- All 106 records kept; the checker changed quotes, summaries and game notes only. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.

## Second recheck (recorded as batch 292)
- All 106 records were compared again with zoomed page images. None removed and no figure changed. Changes to 45 records and 2 game notes: 15 rate_kind fields emptied, missing conditions added to summaries, weak quotes replaced. See decisions/batch-292.md. `tools/build.py` must still not be rerun for this batch.
