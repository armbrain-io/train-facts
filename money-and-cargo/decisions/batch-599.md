# Batch 599: China, railway fares, baggage charges and everyday prices, from a guide of 1924

## Source
- Guide to China, second (revised) edition, Japanese Government Railways, Tokyo, 1924 (archive.org item guidetochinawith00japa, scanned by Boston Public Library). The title page calls it "Official Series. Vol. D."
- Rights: the item page prints no licence or copyright line and names no HathiTrust or "Original from" source. It is treated as public domain in the United States because of its age (1924); archive.org itself does not state this. The title page says "All rights reserved".
- Not used: the 1915 first edition (item b-17-e.-asia-guide-book-vol.-4-china-wm). Its licence is non-commercial, no derivatives.

## Choices
- Year is empty in every record, because no price used is dated. The editor's note (scan n8) says this edition reproduces a new edition burned in the fire after the earthquake of September 1, 1923. The preface (scan n10) describes material collected from 1908 and again in 1913. Scan n241 mentions a line completed in September 1921. So the prices may come from different years.
- Money: the guide prints "$" and "cents" and does not say which dollar beside any fare used. Scan n253 lists the silver dollars in use along the Peking-Hankow route: Hupeh, Mexican, Hongkong and Pei-yang dollars, and notes of several banks. The currency field therefore says "dollars ($)" or "cents (as printed)".
- Excess baggage charges are in rates as 0.2 cent; the page prints ⅕ cent or "one fifth of a cent". The second class rate of 3¾ cents a mile is entered as 3.75.
- Minimum ticket prices, berth and express charges are in fares, with the charge named in the class field.
- The Shanghai-Nanking page prints "Express baggage" where the Shanghai-Hangchow page prints "Excess baggage" for the same charge. Kept as printed.
- Peking-Suiyuan fares to Ta-tung-fu and Feng-chen: the starting station is not printed beside the fare, so from_place is empty.
- Mukden to Shanghai runs over more than one railway, so railroad is empty.

## Mismatches
- Peking to Hankow at the printed basic rates works out at $43.67 first class and $29.11 second for 1,213 km. The page prints $43.50 and $29. Both kept.
- The Tientsin-Pukow Line is given as 628.4 miles (n294), 628 miles and 631.1 miles from Tientsin East Station (n183). Only 631.1 is used, for the fare from that station.

- Shanghai to Nanking, first class: scan n423 prints $9.20 ordinary and $11.60 express; scan n413, in the Nanking pages, prints $9 and $11.40. The rows use n423, the page for that line, and carry the other figure as amount_conflicting (added to the facts file after the build script ran). The berth, $3, agrees on both pages.

## Left out
- Tsinan to Pukow second class (scan n322): the last digit is damaged.
- Chou-kou-tien branch fares, 60 and 40 cents (scan n255): no classes printed.
- Steamer fares, price ranges and prices given as "about".

## Gaps
- Few third class fares were printed on the pages read. No pay, accounts or shipments were looked for.

## After the check
- 91 records kept, none removed, none changed. Shanghai-Hangchow: the page prints 193.6 km while the converted figure from 121 miles is 194.7; both are kept. `tools/build.py` must not be rerun for this batch (facts were added by hand).
