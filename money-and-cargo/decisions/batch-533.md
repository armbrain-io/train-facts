# Batch 533 decisions: Britain and Ireland, 1848 to 1865 (four companies in the 1867 commission returns)

All numbers were read on page images on January 1, 2027, with closer crops of the same scan for most small fractions.

## Source

- Royal Commission on Railways, Returns from Railway Companies, printed 1867 (archive.org item B-001-002-977). The pages read say only "Digitized by Google", with no "Original from" line. The print date was taken from batch 518, which read the title page; it was not opened again. The item's details page was not opened again either.
- Pages used: index (n7), North-eastern page 89 (n99), North Staffordshire page 100 (n110), Glasgow and South-western pages 120 and 122 (n132, n134), Belfast and County Down page 230 (n244).

## Choices

- "Inquiry No. 9" tables print years at the head of their columns (North-eastern 1864; North Staffordshire 1848, 1850, 1865; the other two 1865). The form asked for average rates, so rate_kind is "average".
- Tables under Inquiries 6, 7 and 8 have no date and do not say published, paid or average, so year and rate_kind are empty.
- Ranges are kept as printed. Goods classes on the North-eastern and the Belfast and County Down print no "per ton" on their lines, so the unit is only "mile".
- North Staffordshire oxen and sheep: one average is printed across all three year columns, so the year is empty. Round timber is priced in the row name, not in a year column, so its year is empty too.
- North Staffordshire salt: the row says owners' wagons, while a note beside the column says all rates were for the company's wagons. Both are stated in the summary.
- Glasgow and South-western salt: the first distance band is printed "88 to 112 miles", while other goods print 98. Kept as printed.
- Belfast and County Down dealers' horses: the general distance bands do not line up with one station each, so no distance is given. "Down" is kept as printed.

## Left out

- Smudged fractions: North-eastern sheep, iron ore, bar iron and potatoes; Belfast and County Down one horse by passenger train.
- Glasgow and South-western goods marked only "same as" another line, and its stepped coal and brick rates.
- Belfast and County Down's column headed with two years (1850 and 1859).

## Gaps

- The Ulster Railway left the Inquiry 9 table blank (n252). The London, Brighton and South Coast return ends at Inquiry 4 (n161).
- No Welsh company is covered.
- The checker opened the item page: 1867, no HathiTrust or licence line.

## After the check
- 150 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
