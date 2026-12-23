# Batch 023 - Britain, 1914-1947

- Main sources: three volumes of the government's Statistical Abstract (1913-1927, 1913-1935 and the later Annual Abstract, no. 87), read as page images, and answers printed in the official report of parliamentary debates on the UK Parliament site.
- Where the scans come from: the Internet Archive's own record for the abstracts names the Internet Archive as contributor and its own scanning centre as the place of scanning. The parliamentary debates are typed text on Parliament's own site, not page images, so a few typing slips show (a letter l for 1).
- Accounts are for calendar years and cover all railway companies together. No financial year end is printed, so the field is empty. The 1937 row covers only the four big companies.
- The accounts change basis in 1928 and leave out the companies moved to London Transport in 1933. Figures before and after 1928 should not be compared closely. The 1923-1927 charges per ton-mile are after the cost of collection and delivery; the 1928-1935 figures do not say so.
- Net result is receipts less expenditure on railway working, before other businesses and before the government's compensation of 1919-1921. The 1921 loss is printed with "Dr." and is stored as a negative number.
- The bar iron, milk, yarn and Fenland potato charges were stated by members in Parliament, not by the railways or the minister. In each case the summary says so and gives the minister's answer where it matters.
- Bar iron is marked "actually paid" because the page calls it the cost of transporting a ton. Spalding potatoes are marked published because the minister gives them as the rate.
- Fares for 1938-1947 are average money received per journey, not ticket prices. The workmen's scale was fixed in 1927 to start on 1 January 1928; the year field holds 1927, the year of the page.
- Pay ranges are kept as printed, lowest to highest. The railway field is empty because the table says only "Railway Service".
- Food prices are averages for one date in the year. Prices printed as shillings and pence in columns are written with s and d.
- Left out as unclear on the page: beef ribs in July 1915 (printed "1 14"), cheese in 1918 (an extra digit) and potatoes per lb (the prices look too high for one pound).

## Totals checked

- Every account: receipts less expenditure equals the printed net result, 1919 to 1935.
- 1928-1935: passenger, goods and miscellaneous receipts add up to total receipts, and the parts of passenger and of goods receipts add up to their totals.
- 1928-1932: the lines of expenditure add up to the printed total. 1933-1935 lines were not added up.
- 1940, 1943, 1944 and 1945 tonnage by kind adds up to the printed total. 1938 adds to 265.8 against 265.7 printed, which is rounding.

## Sites skipped and gaps

- No site refused the browser. The page fetcher rejected one long Internet Archive search address as too long; a shorter search was used. No human check appeared.
- HathiTrust, dippam.ac.uk and openknowledge.worldbank.org were not opened.
- Missing: accounts for single companies (LMS, LNER, Great Western, Southern), small and narrow gauge lines, company accounts for 1914-1918, 1936 and 1938-1947, railway pay after 1925, real ticket prices between named places, the price of locomotive coal per ton, and seasonal swings.

## After the check
- All 100 records kept; 52 had wording and quote fixes. The 1933-1935 spending lines were added up by the checker and agree. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.
