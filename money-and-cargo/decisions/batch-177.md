# Batch 177: Brazil, 1910 to 1912

## Source used
- Statistical Yearbook of Brazil 1908-1912, volume 2, printed 1917 (national statistics office scan). Printed pages 42, 43, 46 and 47 (cargo and money in 1912 for the 25 lines owned by the federal government), 140 and 141 (yearly wholesale prices in Rio, 1910 to 1912), 142, 143, 154 and 155 (January and July prices, 1911 and 1912). The page fetcher and the browser both opened it.

## Choices
- Same style as batch 156: money exactly as printed, currency "$ (as printed)", because these pages print only the $ sign. They do not say gold or paper.
- Lines are named as printed. Names are on the left-hand page and totals on the right-hand page, matched by row. Section A lists lines run by the federal government, section B leased lines.
- Spending is the total column, which includes side spending. Footnote 1 on pages 46 and 47 says running costs cover general management, traffic, locomotives, track, and telegraph and telephone services.
- Wholesale prices: the amount is the printed range, lowest to highest. Beef, bacon and coffee type 7 are in batch 156 and are not repeated.
- The monthly tables cover 1911 and 1912 only. January and July were read; the item name carries the month. The printed "médio" is mentioned in the summary, not used as the amount.
- "_words" is set only on the price-range rows and the salt cargo rows, because the checker cannot match a range or a three-letter word. The data file tests that both ends of each range stand side by side in the row quote.

## Totals checked
- All 25 lines: income parts add up to transport income, side income added gives total income, spending parts add up, and income minus spending gives the printed balance.
- All 25 lines: the ten cargo columns add up to the printed total.
- All 25 lines: transport income divided by length gives the printed income per kilometer.
- Monthly prices: the printed middle price equals half of lowest plus highest, fractions dropped.
- Central de Pernambuco: total spending is blotted at 1 402:805$. The printed parts and the balance both give 805.

## Skipped
- No site refused access and no bot check appeared. HathiTrust was not opened.

## Gaps
- No railway pay, fares, freight rates or fuel prices here. The other ten months of prices were not read. See leads-177.csv.

## After the check
- 79 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
