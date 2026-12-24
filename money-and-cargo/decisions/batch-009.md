# Batch 009 - United States, 1920-1929, outside Texas

- 80 rows were built and 5 dropped to keep to the size asked for (second examples of the same thing).
- Three sources, all read from page images: the Statistical Abstract of the United States for 1929 (most rows), the Railway Earnings Section of the Commercial and Financial Chronicle for February 10, 1923 (calendar years 1921 and 1922), and a visitors' circular for Mount Rainier National Park.
- National figures cover the whole country, Texas included. No Texas company or Texas-only row is used.
- Three different "nets" appear. The 1928 companies and the country rows give net railway operating income. The 1921 and 1922 companies give "Net after rents". Pullman gives operating income. All are before interest; none is the final profit.
- "All roads" and "Class I" are different groups. Rates, fares and accounts for the country are for all roads. Wages, shipments, rails and ties are for Class I roads only. Each summary says which.
- Large figures stay in thousands as printed. Rails, ties and taxes use the currency `thousands of US dollars`.
- For the 1928 companies, freight is in millions of ton-miles, because the table gives no tons.
- Commodity tons are counted once, where the trip began. The headnote of the next table (No. 446) says railroads' own coal and other nonrevenue freight is left out.
- The commodity table has no 1921 column. The 1921 total comes from table 446.
- Car loadings are weekly averages by month, not totals.
- Two Mount Rainier rows (Tacoma to Fairfax fare, hotel room) have no year: the pages read print none. The website files the circular under 1928.
- Rails and coal prices are wholesale market averages. The table says "Ton" without saying which, so the unit is `ton`.
- Yardmasters are paid by the day (footnote), the other jobs by the hour at the plain rate.

## Totals

- Commodity parts add up to the printed group totals exactly or within 1 for: manufactures 1920 and 1923, mines 1920 and 1923, agriculture 1920 and 1922, animals 1920 and 1928.
- Mines 1922: the parts give 532,996. The printed total is hard to read, but table No. 446 (351,846 coal and coke plus 181,152 other) gives 532,998, within 2 of the parts. It is not used in a row.
- Income minus running costs matches the printed net from operations for every 1921 and 1922 company used, and for the country in 1920, 1921 and 1922 and Pullman in 1926. "Net after rents" cannot be checked this way.
- 1928 companies: running costs divided by income match the printed operating ratios.
- Rails and ties 1927: the three districts add up to the printed totals.
- Average hourly pay matches total pay divided by total hours for 1920, 1921, 1922 and 1928.
- The regions of the 1928 company table were not added up: the table leaves out smaller roads.

## Skipped and missing

- The AgEcon site stayed blank in the browser, so a 1920s USDA wheat rate table could not be read. Some FRASER files could not be opened by the page finder but opened in the browser.
- The American Railway Express 1920 loss was seen but not zoomed, so it is not used.
- Brooklyn Eastern District Terminal: the 1922 mileage is not readable, so it is empty.
- Missing: published freight rates by route and cargo (all seven rates are averages), fares by class and sleeping-car prices, 1929 figures, farm day pay, water, repairs and insurance, from-and-to shipments, and which shops struck in 1922. No source read here names the cause of any change.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Recheck (December 24)
- This replaces two lines above: net figures are not labelled "before interest", and only RATE-009-007 is marked average, because the other six rate tables do not say average, published or paid.
