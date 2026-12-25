# Batch 194: Argentina, 1900 to 1950

## Sources used
- "The Economic Development of the Argentine Republic in the last fifty years", Buenos Aires, 1919 (archive.org scan, University of Toronto copy). Railway tables on scan pages 139 to 144, taken from the government railway board. Price tables on scan pages 290, 291 and 293. Title page on scan page 4.
- "Argentine International Trade", Argentine Department of Agriculture, Buenos Aires, 1914 (archive.org scan), scan page 25. Used only for conflicting figures.
- Government report on working conditions in the interior of Argentina, volume 2, printed 1904, printed pages 118 to 130 (PDF pages 61 to 67). Batch 133 used pages before these.

## Choices
- Yearly totals for all railways: 1912 was left out because batch 056 has a row for that year (from another book, with a different figure). 1901, 1903, 1905, 1907 and 1909 are in the same table and were not used, to save room.
- For 1910, 1911 and 1913 the 1914 booklet prints different figures. They are kept as facts with names ending in _conflicting. For 1900, 1902, 1904, 1906 and 1908 length, passengers, tons, receipts and expenses agree in both books.
- Money is printed as "$ gold" in the railway tables and "$ m/n" in the price tables, and kept that way.
- Buenos Aires and Pacific, 1917: the money of three lines is joined by one bracket, so it has its own row. The rows of the three lines hold traffic only.
- "Coal" in the price table is a household article; the page does not say which coal, so its kind is everyday price, not fuel.
- The 1904 report gives no date for pay, so year is empty. Where the sentence has no pay period, per_unit is empty. It prints only "pesos". The page on Corrientes and Entre Ríos names both railways and the town of Paraná together, so the row keeps the page's own wording.
- `_words` is set only on pay rows where the page prints the pay or the working hours in words.

## Totals checked
- 1917, each railway: length, passengers, tons, receipts and profits add up to the printed totals. Expenses add up to 9,000 more than the printed total. The Argentine Central Northern row is the cause: its printed loss fits an expense of 9,120,301, not the 9,129,301 printed.
- Receipts minus expenses equal the printed profit in every yearly row used.
- Grain table: the five columns add up to the total in every year used.
- Goods table against the total cargo table: 1900 agrees; 1913 is 200,000 tons higher; 1917 is 152,237 tons lower. The book does not explain it.
- Food table for 1919: price times quantity fits for bread and wine. Meat does not fit and was left out. The 1917 yerba price is printed 9,61 and looks like a misprint, so yerba was left out.

## Sites skipped
- gracesguide.co.uk (Railway Year Book 1932) and recyt.fecyt.es (food prices in 14 cities, 1903 to 1912): the browser could not connect. Seen in the page fetcher only, so nothing was used. In leads.
- One archive.org title search got a client error and was dropped; shorter title searches worked.
- ri.conicet.gov.ar: the page fetcher got an empty shell. Not opened in the browser.
- HathiTrust, openknowledge.worldbank.org and fraser.stlouisfed.org were not opened.
- fcbap.ca reports and statistics pages describe files and print no figures. Its essay of 1955 was seen in the page fetcher only.

## Gaps
- Nothing found here for 1920 to 1950, and no fares or freight rates. See leads-194.csv.

## After the check
- 95 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
