# Batch 522 - Japan, 1872 to 1889

- Main gap first: no railway fares, freight rates, staff pay or coal prices were found in the pages read, and nothing later than December 1884.

## Sources
- The British report on Japanese railways of 1885 (archive.org item reportonrailway00trengoog). Batch 039 used it for some years; this batch takes the years and lines of the tables it left out. Scan pages read: n5, n7, n9 to n13, n15 to n18. The line name and length (18 miles) on n6 were confirmed in the check.
- A travellers' handbook for central and northern Japan, title page 1881 (archive.org item ahandbookfortra00hawegoog). Scan pages read: n8 (title), n30, n36, n320. No HathiTrust mark was seen on the pages opened. Some carry a plain black block at the top edge.

## Choices
- Year means the ending year for lines whose accounts end in June. The Kioto-Kobé and Otzu table does not say when its year ends.
- Passengers by class are in the shipments file, with the cargo named "passengers, third-class single" and so on. The table prints no money by class.
- Rickshaw, porter and pack-horse prices are not railway charges, so they are everyday prices in the costs file. The handbook does not date them: year is empty and every summary gives the title-page year.
- Ranges such as 8 to 10 sen are kept as printed.
- Salaries (10,544 yen), miscellaneous expenses and running trains on the Poronai line were not recorded: they are whole-year sums that fit none of the cost kinds and are not pay by job.
- The Japan Railway Company row is a running total up to 31 December 1884, not one year.
- "Mail" rows have money but no weight, because none is printed.

## Totals checked
- Kioto-Kobé and Otzu: passengers by class add up to the printed total in all seven years, and tickets, luggage and mail add up to total coaching receipts in all seven.
- Same table, goods: 1879, 1880, 1882 and 1883 add up in weight and money. In 1878 the weights add to 85,238,441 kin against 88,371,641 printed, and the money to 55,215 yen against 57,928. The 1881 weights differ by 4,000 kin, as batch 039 already says.
- Goods receipts for 1878 are printed as 57,926 and as 57,928. Both are kept as conflicting facts and the field is empty.
- Tokyo-Yokohama 1876: passenger and goods receipts add to 9 less than the printed total, so the goods figure is left out. The other five years add up.

## Left out
- Kobe rickshaw fares to Arima and Kakogawa: digits not sharp.

## Sites
- The French-language statistical yearbook of Japan was looked for on archive.org and by web search, and no open copy turned up.
- No site refused the browser and no human check appeared. One archive.org search address was rejected by the page fetcher for its length.

## Check
- Every record was compared with its scan page. All railway figures matched.
- Six Tokyo rickshaw prices (COST-522-002, 005, 011, 012, 013, 019) were removed: batch 356 already has them.
- All other handbook prices, tolls included, now have the kind "everyday price" and start with "Not a railway charge."
- 1884 goods add up once the Kiodo Unyu Kwaisha line in batch 039 is counted.

## After the check
- 130 records kept, 6 removed. `tools/build.py` must not be rerun for this batch from the old data file.
