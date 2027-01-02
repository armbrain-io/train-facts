# Batch 510 decisions: Serbia, Bulgaria and Romania, 1904 to 1907

130 records: 13 accounts, 106 shipments, 6 average freight income rows, 4 average fare income rows and 1 cost row. All numbers were read on page images on January 1, 2027.

## Source

- Archiv für Eisenbahnwesen, the journal of the Prussian Ministry of Public Works, as open Google scans on archive.org: 1906 (bub_gb_kLrNAAAAMAAJ), 1907 (bub_gb_j7vNAAAAMAAJ) and 1908 (bub_gb_3bzNAAAAMAAJ). The title pages of 1906 and 1907 (image n4) were opened; batch 473 opened the one of 1908. The pages say only "Digitized by Google", with no "Original from" line.
- Printed pages used: 1906: 632 to 636 (Serbia 1904), 797, 800 to 802 (Bulgaria 1904). 1907: 998, 999 (Romania), 1000, 1004 to 1006 (Bulgaria 1905), 1007, 1009 to 1012 (Serbia 1905). 1908: 1250 (Romania), 1252, 1255, 1257, 1258, 1260 (Bulgaria 1906).

## Choices

- Money is as printed: francs (Franken, Frcs.), centimes and lei. Nothing is converted.
- Serbia 1904 covers the full-gauge lines only; Serbia 1905 income and costs cover all lines. The summaries say so.
- Average income per passenger-kilometer and tonne-kilometer is not a ticket price or tariff. rate_kind is "average" only where the page prints "durchschnittlich", and is empty for Bulgaria.
- "Goods of all kinds", a mixed group, was left out of every cargo list.
- Serbian transit cargo on printed page 636 stands under a heading on page 635; each of those nine rows has an extra fact citing it.
- The sign for "the same" („) is kept in the quotes.
- Romania 1903/04 was left out because batch 471 has it. Bulgaria 1905 and 1906 income in batch 093 is a round figure from another source; both are kept.

## Left out because the print is doubtful

- Serbia 1904, transit horses: the two routes (909 and 1,549) add to 2,458, but 2,258 is printed.
- Serbia 1904, income of 7.14 centimes "per kilometer" of customers' goods and 11.408 centimes per tonne-kilometer of freight: the units or meaning are unclear.

## Sums checked

- Income less costs equals the surplus in all five full accounts. Income parts add up for Bulgaria 1904 and 1905 and for the Serbian income table of 1905.
- Passengers by class or kind of traffic add up for Serbia 1904 and 1905 and Bulgaria 1905 and 1906. Goods by kind of traffic add up in all five cases.
- Serbia 1904: imports are 47,219.6 t in one table and 47,319.6 t in the next on the same page. Neither is recorded.
- Serbia 1904: transit sugar routes add to 10,105.1 t; 10,115.2 is printed and kept. The surplus is called 45.29 percent of income, which is the share of the costs.
- Serbia 1905: printed averages are higher than income divided by traffic, most for freight (6.85 against 6.28). Kept as printed, with a note.
- Bulgaria 1905: costs by service add to 7,565,941.08 francs, but 7,372,103 is the printed total.

## Gaps

- The 1908 scan has no image for printed pages 1251, 1253, 1259 and 1261, so Romanian money for 1906/07 and Bulgarian total income and costs for 1906 are missing.
- Nothing for Egypt, Uruguay or Chile, and nothing before 1904: research stopped at the reading limit.
- No staff pay and no fuel price. Only the coal and firewood used in Bulgaria in 1906 is printed, and it is in the account summary.

## Skipped

- No site refused access. One archive.org word search hit a fetch limit and worked on the second try.
- SHIP-510-023: grain imports by Zaribrod (7,658.1 t) exceed the total printed for all imports at that crossing (7,148.3 t). Kept as printed.

## After the check
- 130 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
