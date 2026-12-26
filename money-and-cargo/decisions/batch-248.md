# Batch 248 - Czechoslovakia and Austria, 1919 to 2000
- Sources used: Czechoslovak parliament print 5329 (railway papers for the 1926 budget, official typed page); German country reports on Czechoslovakia, 1967 and 1977; the August 1938 monthly report of the Austrian economic research institute.
- From the parliament print only past results were taken. Its budget and expected figures were left out. 1923 and 1924 accounts are provisional and say so. The 1912 column of the fuel table (all Austria, before Czechoslovakia existed) was left out.
- Footnotes to the 1919, 1920, 1922 and 1923 accounts say some spending was charged to other budget chapters. They are in the summaries. With that spending 1923 becomes a loss of 237,485,930 Kč (the page prints it with a misplaced point, "237,48.5.930").
- Totals checked: income less spending matches in all six years. The four kinds of transport income add to the printed total except 1921 (printed total 60,000 Kč higher) and 1924 (printed total 500 Kč lower).
- Printed wagon percentages do not always match the counts beside them (covered wagons 1919: 56% printed, 54.5% by division; 1921: 82% printed, 83.9% by division). The printed figure is kept.
- Lubricant is filed under "fuel", the nearest kind in the list.
- Traffic for 1965 differs between the two German reports (21,636 million and 19.8 billion passenger-kilometers; 53,250 million tariff and 56.9 billion net tonne-kilometers). The 1967 report's figures are held and the others are in the summary.
- The 1972 line length is damaged on the scan and left out. Wholesale flour was left out because its unit is misprinted. The wholesale prices are one figure for 1971 to 1975.
- The 1967 report prints 1937 prices in Kčs like the later years and does not explain the money.
- Austrian monthly figures: the twelve months of 1937 were averaged and match the printed yearly averages (goods income 17.5, passenger income 7.7, goods tonne-kilometers 315). They are monthly sums (footnote 2). Batch 037 holds yearly accounts to 1936 and wagon counts, not these.
- Average pay outside transport is in costs as "everyday price". Transport branch pay is in wages, as in batch 096.
- No site refused access and no human check appeared.
- Gaps: no freight rates, no fares, no railway pay by job, nothing for Austria outside 1937-1938. See leads-248.csv.
- Independent check: every figure was read again on its page and matched. Batch 064 had already used the same parliament print, so seven repeated rows (six fuel prices, the 48 local lines) were removed, and the repeated freight and passenger income was taken out of the 1919 to 1924 accounts. Two passenger-income rows without a quantity were removed because rows 021 and 026 hold the same figures. The Austrian tonne-kilometers cover goods trains only. Wagons "supplied" are wagons placed for shippers to load, not rolling stock bought, so those rows stay. Changes are in batch-248-check.csv.

## After the check
- 104 records kept, 9 removed. `tools/build.py` must not be rerun for this batch from the old data file.
