# Batch 600: Egypt, Nile steamer and rail fares, baggage charges and everyday prices, from a guide of 1914

## Source
- Egypt and the Sûdân, Handbook for Travellers, seventh remodelled edition, Leipzig, 1914 (archive.org item egyptsdnhand00karl, University of California Libraries). The item page says NOT_IN_COPYRIGHT and names no licence, no HathiTrust and no "Original from".
- Earlier batches (059, 112, 203, 303) used other pages of this scan. New pages here: n23, n24, n25, n206, n207, n436 to n439. From n22, used before for fares per kilometer, only the cloak-room charge and the timetable price are taken.

## Choices
- Year is empty in every record: the guide dates none of these prices.
- Money is kept as printed: milliemes (mill.), piastres (pias.), Egyptian pounds (£E), francs (fr.), and pounds written "l." The guide does not say beside the steamer fares which pound "l." is, so the currency field says "pounds (l., as printed)".
- Nile steamers are in fares, with the company in the class field and "not a train" in the summary. Railroad is empty in all rows.
- Hotel price letters (R., B., déj., D., pens.) are kept as printed because the pages read do not explain them.
- "From 60" is entered as 60, with "from" in the summary. Ranges are kept as printed. Prices printed as "about" or "ca." are marked in the summary.
- The train ticket from Alexandria to Cairo is in francs (22 fr. 70 and 11 fr. 35), sold with the sea berth. Batch 059 holds the same trip in piastres (88 and 44).
- Parcels by post are everyday prices, not freight rates.
- Built through a small wrapper outside the repo that adds "0l." and "6l." as money marks; the shared script was not changed.

## Left out
- Smudged or unclear: Savoy Palace Hotel déj., Metropole Hotel pens. (printed "40 60" with no dash), two-horse cab for each extra quarter hour, price of a cup of coffee.
- Cook's 14-day trip: the sentence does not print the far end of the trip, so the places are empty.
- Telegrams from Great Britain to other parts of Egypt: three prices with no places beside them.
- Pension at Boulevard de Ramleh 35: no period printed beside the price.
- Breakfast and lunch prices at some hotels, British money order fees, and two post and telegraph handbooks, to keep the batch small.

## Not used
- Cook's handbook for Egypt and the Sûdân, 1906 (item cookshandbookfor00budg_0): one page opened (n39, a money table). A text search for "fares" found no fare lists, only pointers to the company's time tables.
- egypthandbookfor00karl (1892): item page read only, scan not opened.

## Gaps
- No pay, accounts or shipments were looked for. Sudan has one row (telegrams).

## After the check
- 100 records kept, none removed, none changed. FARE-600-012/013 (Alexandria-Cairo, francs) and FARE-059-031 (piastres) are the same trip, priced separately on two pages; both kept. `tools/build.py` must not be rerun for this batch from the old data file.
