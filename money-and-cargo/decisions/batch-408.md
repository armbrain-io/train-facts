# Batch 408 - China 1932 to 1949: Manchuria and the war years

- Two public domain scans were used. One is the 1945 statistical yearbook of the Chinese Ministry of Communications (National Library of China copy on Wikimedia Commons). The other is the South Manchuria Railway's Fifth Report on Progress in Manchuria to 1936 (archive.org, marked public domain).
- Batch 119 took totals from both books. This batch takes the tables it left: 1945 average income by line and class of travel, by line and kind of freight, and tons and income by line and kind of freight. The aggregate average fares and rates already in batch 119 are not repeated.
- Money: the 1945 averages and income tables print 國幣元, national currency yuan. The table of main cargoes prints only 元. The Manchuria report prints yuan for salt and yen and sen for soya beans and gasoline. Nothing is converted.
- 1945 fares and rates are income divided by traffic, so rates are marked "average". Summaries say they are not ticket or tariff prices.
- The 1945 tables run across two facing pages. Line names stand on the left page only. Numbers on the right page are matched by row, and the row quote for the line name comes from the left page.
- The 1945 tables print no year on their own pages. The year comes from the title page.
- Chinese-language rows use the build script's exception for its quote check, because it cannot match English names to Chinese words. The data script checks instead that each amount, quantity and income figure stands word for word in its quote.
- Shipments use tons originating (起運噸數). The yearbook says tons carried are the same.
- The minerals group may contain the coal rows of batch 119. The yearbook's pages do not say so on the tables read, so do not add the two. In the same way, tobacco leaf, raw cotton and cotton piece goods (SHIP-408-019 to 021) may already be inside the farm products and manufactures groups.
- "ballon" for gasoline is kept as printed.

## Totals checked
- For all three lines, tons, ton-kilometers and income add up to the printed line totals, and the lines add up to the printed grand totals, to the last fen.
- Income divided by ton-kilometers gives every printed freight average, to the last digit. Average income per passenger divided by average journey agrees with every fare within the rounding of the journey length.

## Left out
- Retail salt prices of 22 yuan at Antung to 6.9 yuan at Yingkou: the text puts them beside a wholesale price of 7 to 8 yuan and the wording is unclear.
- South Manchuria Railway payroll (regular salaries 77,052,432 yen, report page 148): a company total, not pay for a job.
- River freight of the Harbin fleet run by the state railways: not railway traffic.
- Locomotive fuel use in the 1945 yearbook: quantities, no prices.

## Sites and sources skipped
- China Handbook 1937-1943 (archive.org): its copyright page forbids any reproduction without written permission. Opened, nothing taken.
- Manchoukuo Year Book at SOAS: non-commercial license.
- University of Wisconsin digital library: refused the page fetcher.
- madspace.org: railway guide of March 1934, no reuse terms found on the pages read. Not used, see leads.
- worldbank.org, dl.ndl.go.jp and cia.gov were not opened.

## Gaps
- No railway pay and no accounts were found for these years in sources that may be used.
- Nothing for the Manchurian railways after 1936, for lines under Japanese control in China, or for 1946 to 1949.

## After the check
- 80 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
