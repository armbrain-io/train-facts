# Batch 516 decisions: Austria, Hungary and the Netherlands, 1908 to 1914

67 records: 10 accounts, 13 average freight income rows, 10 average fare income rows and 34 pay rows. All numbers were read on page images on January 1, 2027. The goal was 90 to 130; see Gaps.

## Source

- The planned source, the journal Archiv für Eisenbahnwesen for 1911 to 1920, could not be used. Going by the dates archive.org lists and the title pages checked, the Google scans there end with 1908. The only later volumes up to 1920 found there are the items named archivfureisenbahnwesen.v.NN, and batch 465 found HathiTrust marks in the 1912 one. None of them was opened.
- Used instead: The Railway Library, a yearly handbook of the Bureau of Railway News and Statistics in Chicago, on archive.org in copies of the Carnegie Library of Pittsburgh. Volumes 1912 (railwaylibrary04thom), 1913 (05), 1914 (06) and 1915 (07). Title pages of 1912, 1913 and 1914 (image n6) were opened; batch 490 opened the one of 1915.
- Printed pages used: 1912: 387, 388, 422. 1913: 375, 376, 451. 1914: 449, 451. 1915: 365, 366, 444, 446.

## Choices

- The handbook is a secondary source. It gives dollars, miles and tons, and the pages used do not name the original money, the exchange rate or which ton is meant. Nothing was converted back.
- "Holland" in the handbook is filed under the country Netherlands; the railroad field keeps "Holland".
- Average income per passenger-mile and ton-mile is not a ticket price or tariff. rate_kind is empty.
- The same table is often printed in two volumes. Where they differ, the other figure is an extra fact on the row.
- Hungarian pay for 1910: the 1912 volume prints no year beside the table. The 1913 volume repeats its totals as "Total, 1910".

## Figures that do not agree

- Austria 1911, tons: 146,127,228 (1913 volume) and 164,127,228 (1914 and 1915). The first fits the printed ton-miles and average haul.
- Austria 1911, running costs: 158,522,700 (1913 volume) and 158,552,700 (later). The first fits income less net receipts.
- Hungary 1911, average pay: 289.77 (1914 and 1915 volumes) and 298.77 (1913). The first fits total pay divided by staff.
- Hungary 1910, pay of track staff: printed total 2,513,736; the parts give 7,513,736. The average of 164 fits the second. Only the average is recorded as an amount.
- Austria 1908, staff: 274,987 (1912 volume, matches the classes) and 274,937 (1913 and 1915).
- Austria 1909, day laborers: the average is printed as 164, but pay divided by staff gives about 162.
- Holland 1913 and 1914, income per passenger-mile: 1.62 and 1.56 printed, 1.65 and 1.62 when divided. For 1910 and 1911 the income per ton-mile is printed lower than income divided by traffic (1.38 against 1.41, 1.36 against 1.39).

## Sums checked

- Passenger, freight and other income add up to the printed total in all 10 accounts. Total less running costs equals net receipts in the 7 accounts that print them.
- Total pay divided by staff gives the printed average in every other pay row. Hungarian pay and staff by branch add up in 1911 and 1912.

## Gaps

- No coal, no shipments, and nothing for 1915 to 1919. Dutch pay is printed only as a 1912 total (36,351 staff, $12,158,600) with no average, so there is no row. No accounts for 1908 and 1909.
- Research stopped at the reading limit with 67 rows. Passenger and freight totals were not repeated as shipment rows, because the accounts already hold them.

## Skipped

- sistory.si: a Hungarian economic yearbook of 1912 failed to load; not tried again.
- digi.bib.uni-mannheim.de: one guessed page of the handbook of German stock companies did not exist (404). Four other pages were looked at only as text and not used.
- archive.org word searches hit a fetch limit several times and worked on the second try.

`tools/build.py` must not be rerun for this batch alone: extra facts (conflicting figures and footnotes) were added to batch-516-facts.csv afterwards.

## After the check
- 67 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
