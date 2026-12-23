# Batch 061 - Russian Empire, extra batch on leads, 1837 to 1917

## Choices
- Main sources: the Guide to the Great Siberian Railway (Ministry of Ways of Communication, 1900), Baedeker's Russia (1914), the Statistical Yearbook of Russia 1913 (same table as batch 054, new cargo lines only), and a modern article on pay on the Trans-Baikal line.
- Where the archive.org scans come from: the Siberian guide is a University of Toronto (Robarts) copy and Baedeker is a Getty Research Institute copy, both by the archive's own record.
- Undated prices: neither guidebook dates its fares, tariffs or prices, so year is empty and the title-page year is only in the summary. The Trans-Baikal pay figures are also undated in the article, so year is empty there too.
- Money: the guides print "r. k.", "R.", "rb. cop."; the article prints "р." and "коп.". None says silver, gold or paper, so the currency is plain Russian rubles or kopecks.
- Distances are in versts, as printed.
- Omsk freight charges quoted by transport offices (RATE-061-001 to 004) were removed at the check: the guide does not say the goods went by rail.
- Baedeker's zone fares: first, second and third class keep a 5 : 3 : 2 ratio in every row used, which checks the digits.
- "_words" is set on five rows only: the four Moscow-Vladivostok fares (printed as "327 rb. 44") and the watchwomen's pay (printed as "10 р. 40 коп."). In each the printed quote is given.
- Pay printed as a range uses the lower end as the amount, with the upper end in extras.
- Accounts rows for the West Siberian and Mid-Siberian lines hold traffic only; the guide gives no receipts there.
- Cargo rows for all Russian railways do not repeat any item and year used in batch 054.

## Total check
- Petropavlovsk raw products, 1897: the guts column adds to 373,552 against a printed 373,352; the beef column as read adds to 241,856 against a printed 235,857. The lamb column adds to 42,236 against a printed 37,236. The St. Petersburg, Moscow, Perm, Orenburg and Vladimir lines used were read on a zoomed scan. A summary on another page of the guide gives 134,185 puds of meat to St. Petersburg and 62,674 to Moscow, for all of the steppe trade.
- Kurgan grain, 1898: rye is printed "544.13". The other listed lines add to 3,462,498, which leaves 545,169 of the printed 4,007,667. Rye is not used.
- Yearbook 1910: the coal lines as read add to 1,121,399 thousand poods against a printed total of 1,121,513, 114 short; the 1909 lines are 112 short in the same way, as the group also includes dung fuel. The two small 1907 and 1908 coal figures are hard to read and are left out of the quote.
- The guide's page 78 fares for Moscow to Vladivostok are a forecast for an unfinished line, so they are not used.

## Gaps
- Nothing dated before 1896: the pages found for Tsarskoye Selo (1838) and the grain tariffs of 1889 would not load in the browser (see leads).
- No freight tariff by class or cargo, no fuel, tie or rail costs, no dated railway pay.

## Sites skipped
- mirtr.elpub.ru and dspace.ut.ee: the page reader opened them but the browser timed out (elpub twice), so no figure from them is used.
- historyofeconomicthought.mcmaster.ca: no connection in the browser.
- elibrary.duncker-humblot.com: the page reader got a client error; not tried any other way.
- distantreader.org copies of "The Industries of Russia" carry HathiTrust identifiers and were not opened.

## Tool change
- None to the shared tool. Ruble marks ("rb.", "cop", "r. k.", "k.", "р.") were added for this run in a wrapper outside the repo, as batch 060 did. `tools/build.py` must not be rerun for this batch from the old data file once it has been checked.

## After the check
- 92 records kept, 4 removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.
