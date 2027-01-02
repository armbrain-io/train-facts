# Batch 601: Norway, Sweden and Denmark, rail and steamer fares and everyday prices, from a guide of 1899

## Source
- Norway, Sweden, and Denmark, Handbook for Travellers, seventh edition, Leipzig, 1899 (archive.org item norwayswedenden00karl, University of California Libraries). The item page says NOT_IN_COPYRIGHT and names no licence, no HathiTrust and no "Original from".
- Batches 261, 291 and others used a later edition of this guide (item norwayswedendenm00karl). This 1899 scan is new to the dataset. Pages used: n8, n16, n17, n18, n24, n100, n101, n129, n147, n404.

## Choices
- Year is empty in every record: the guide dates none of these prices.
- Money is kept as printed: kr., ø. or ö., l. s. d. and fl. The guide (n16) says the three countries share one crown of 100 øre. "11 kr. 10" is entered as 11.10 and "1 kr. 5" as 1.05.
- Where the page prints fares with no class beside them, the class field says "first of two fares" and so on.
- Steamers are in fares, with the company in the class field and "not a train" in the summary.
- The five Malmö to Lund fares are kept in printed order: the page does not say which train or class each belongs to.
- In the cab table, "1 kr. 50 -" repeats the ø. printed above it; the quote keeps the dash as printed.

## Left out
- Excess baggage charges: the page read (n24) gives only a free allowance (50-70 lbs. usually free), no price.
- Railway restaurant prices on n24: batch 255 holds the same items from another edition.
- Steamer routes printed only as "same fares", and extra carriage charges for a start at Granum or a detour to Lake Tyin.
- Foreign telegram prices, telephone charges, Christiania hotel prices (marked R., B., D.; the pages read do not explain the letters), and the steamers Leith to Christiansand, Grangemouth to Christiania, Grimsby to Malmö and Grimsby to Esbjerg (prices are on n17 and n18), to keep the batch to 100 rows.

## Gaps
- Danish railway fares were not looked for here (batch 261 has some). No pay, accounts or shipments were looked for.
- Sites refused: none.
- Built through a small wrapper outside the repo that adds "ø." and "ö." as money marks; the shared script was not changed.

## After the check
- 100 records kept, none removed; 39 small fixes logged. `tools/build.py` must not be rerun for this batch from the old data file.
