# Batch 103 - China, 1908 to 2015, from the best unused leads

## Choices

- Main sources: The China Year Book 1914 and The China Year Book 1919-20 (University of Toronto scans on archive.org), the China Statistical Yearbook tables on stats.gov.cn (2000, 2004 and 2006 editions), and the freight price notices of 2014 and 2015 from the National Development and Reform Commission.
- The archive.org record of the 1919 book calls it 1919. The page before the title page prints "1919-20", so that is the name used.
- Page images on archive.org were read in the browser. The page fetcher opened the records and the text search of both books, and all the government pages.
- Money: the year books print "$" for most Chinese lines without naming the dollar, so the currency is written "dollars ($)". The Chinese section of the Canton-Kowloon line in 1912 is in Canton dollars, as printed. Other lines are in yen, marks and francs. Modern tables are in yuan (100 million yuan) or fen.
- Taokow-Chinghua 1912: the totals are printed in taels and the parts in dollars, yet the parts add up exactly to the total. The currency is left empty.
- The passenger, tonnage and part-receipt lines in the year books often carry no year of their own. They are used when they stand directly under a dated receipts line, and the summaries say so. They are left out where two years are printed (Peking-Mukden 1916 and 1917) or where the count looks out of line (Sunning 1914).
- The British section of the Canton-Kowloon line is under Hong Kong, as in batch 083.
- The financial year is given by its ending year (South Manchuria Railway, 31 March). fiscal_year_end is filled only where the page prints it.
- Mileage is not entered as route length in most rows, because the books do not tie it to the year of the money figures.
- Lines already in batch 041 for the same year (for example Peking-Mukden 1915 and 1916, Chinese Eastern 1912) were not repeated.
- Quotes in the China Year Book rows leave out dot leaders and set small capitals as capitals. Table rows for Shanghai-Nanking and the national railways are quoted whole, across all years.
- The build tool's checks do not know the word fen or match Chinese cargo names to English ones. A wrapper outside the repo adds those; the tool is unchanged.
- Dust coal at $6.40 is left undated: it is the price before the war that started in January 1911.
- "_words" is set on one row only, the Tientsin-Pukow deficit of 1913, because the page prints the loss without a minus sign.

## Totals checked

- Peking-Hankow 1912: the receipts add up. The spending halves add up to 8,311,413.27, the 1919-20 figure; the 1914 edition prints 5,246,300.29. The 1919-20 figure is used.
- Peking-Hankow 1910: receipts add up; listed spending adds up to 8,339,954.13 against 8,339,924.13 printed. The net profit follows from the printed figures.
- Peking-Mukden 1912: the book says 28.90 per cent of receipts; the totals give 28.98.
- Peking-Kalgan (later Peking-Suiyuan) 1912: 2,119,839.33 in the 1914 edition, 2,591,710 in the 1919-20 edition. Both are kept, in two rows.
- Tientsin-Pukow south 1912, Canton-Kowloon Chinese section 1912, Shansi 1911 and Taokow 1912: parts agree with the total. Fukien 1912: the parts are far below the total.
- Canton-Kowloon British section: the net is one dollar less than the subtraction gives in every year except 1916.
- Shanghai-Nanking: net revenue agrees each year; the faint last digit of 1915 revenue was settled that way.
- National railways 1990 to 2005: revenue and cost lines add up to the totals within 0.1. The profit line cannot be worked out from the others and the pages have no note.
- Shanghai-Nanking 1915 and 1917: spending divided by revenue gives the ratio that the table labels as including depreciation.
- Tonnage by cargo 1998 and 1999: all cargoes, including those not used, add up to the totals.

## Left out

- Kirin-Changchun 1911 and Peking-Suiyuan 1914 spending: the first includes building the line, the second paying back loans.
- Half-year figures for 1914 (Peking-Hankow, Tientsin-Pukow, Kirin-Changchun).
- Capital, cost of construction, locomotives and cars.

## Sites and sources skipped

- mot.gov.cn: the 2023 and 2024 railway communiques gave "Page Not Found" in the browser. The page fetcher only had a stored copy, so nothing is used.
- archive.org China Year Book 1935: a private uploader and no library named, so it was not opened.
- Traveller's Guide, Chinese Government Railways 1922: six pages were looked at and none had fares or prices. It says fares were quoted in dollars. Not used.

## Gaps

- No fares: the pages read had none.
- Pay is thin: only the total salaries of the Peking-Hankow line in 1910.
- Nothing new for the 1920s to the 1980s.

## After the check
- 99 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
