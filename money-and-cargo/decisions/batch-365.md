# Batch 365 - China: the rest of the Peking-Hankow tariff book of 1916

- One source: the Peking-Hankow Railway tariff book, 7th revised edition, cover date 1 April 1916, the same scan as batch 349. It is a National Library of China copy on Wikimedia Commons. Every page was read on the page image.
- Money, kilometers, picul and quote handling follow batch 349. Rates printed in jiao, fen and li are written in fen or li. Rates of 1 yuan and more, and whole-trip charges, are written in yuan.
- Numbers are Chinese numerals, so all rows are marked as exceptions to the script's quote check. Each plain numeral was typed beside its Chinese quote.
- The two fourth-class carload rates that batch 349 left open are added from the worked example on PDF page 83: 0.634 and 0.621 yuan. 25 x 0.868, 275 x 0.634 and 394 x 0.621 add up to 420.73 yuan, the printed total.
- Checks: the livestock wagon bands print both the rate and the band charge, and all closed bands used agree. The military carload bands agree within rounding. The joint carload table keeps one ratio in every column: second class is 0.7, third class 0.35 and dangerous goods 1.5 times first class. The joint Mukden figures for coffins, carriages and horses agree with a fixed rate per mile. Second-class less-than-carload rates agree with the example on PDF pages 80 and 81.
- The fourth and fifth less-than-carload classes were read at high zoom and have no printed check.
- The joint tariff gives the two sides of Fengtai in separate tables. Only the Peking-Mukden side was used, so those rows carry that railway's name. Its distance column is headed in English miles; the Peking-Hankow side is in kilometers.
- Hire of whole cars and special trains is filed under fares. The hire is on top of tickets, and the summaries say so.
- After the build script, a second script added summary_note rows that cite the pages behind extra claims in the summaries. `tools/build.py` must not be rerun for this batch.

## Mismatches in the book
- Livestock in a large covered wagon, first 25 kilometers: the rate is 47.6 fen, which gives 11.90 yuan, but the page prints 11.80. That wagon type was left out.
- Peking to Sinsiang is 614 kilometers in the second-class example (PDF page 80) and 640 in the opium example (PDF page 160). The Fengtai distances on PDF pages 185 and 186 fit 614. The opium example over that trip was not used.

## Left out
- Open sedan chairs that can be taken apart (PDF page 73): the first digit may be 1 or 2 on the scan.
- Second-class carloads in small wagons (PDF page 82): some digits are weak.
- To keep the batch short: car hire for the middle distances, livestock in the three other wagon types, military less-than-carload rates, saltpetre, and most stations of the joint tariff.
- No tariff item 4 was found: the contents page goes from item 3 to item 5. No separate parcels tariff is listed in the contents; baggage is item 3.

## Skipped sources
- None. No other source was opened.

## After the check
- 95 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
