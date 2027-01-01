# Batch 509 decisions: Denmark 1898 to 1907

131 records: 39 accounts, 44 shipments, 30 average freight income rows, 18 average fare income rows. All numbers were read on page images on January 1, 2027.

## Source changed from the plan

- The plan was Statistics Denmark's own yearbooks on dst.dk. The site timed out in the browser on both addresses tried (www.dst.dk and dst.dk). The page fetcher could not read the site's access rules, so the reuse terms page could not be read. Nothing from dst.dk is used.
- Used instead: Archiv für Eisenbahnwesen, a German railway journal, volumes 1901 (archive.org item bub_gb_CdLNAAAAMAAJ, printed pages 638 to 646) and 1908 (bub_gb_3bzNAAAAMAAJ, pages 702 to 717). The 1908 review says it follows the official Danish operating report printed in Copenhagen in 1907. Earlier batches already used both items. The pages read say only "Digitized by Google", with no "Original from" line.
- So the batch covers 1898/99 to 1906/07, not 1870 to 1980.

## Choices

- Money is in Danish kroner and øre as printed. Years are operating years as printed.
- The 1899/1900 state railway account was left out because batch 055 has it. The North Funen line was left out because batch 212 has it. The state line Nyborg-Ringe-Faaborg was left out.
- Private lines are printed per kilometer of line, not as totals, and were not multiplied out. Only 1906/07 was taken.
- Three private lines use the calendar year; the page does not say which one stands under 1906/07, so their closing day is empty.
- Average income per person or tonne is not a printed fare or rate; every such row says so.
- Vehicles and corpses were left out of the freight averages because the table counts them in pieces.
- The 2.5 øre per passenger-kilometer rows have no class because the page names none.
- Horses in 1906/07: the table prints 97,604 and the text 97,588. The table figure is used and the row says so.

## Sums checked

- State railways: the income lines and the cost lines add up exactly in 1898/99, 1905/06 and 1906/07, and income less costs equals the surplus.
- Passengers by class add up, except 1905/06, which is one person short of the printed total.
- Average income per person and per tonne matches income divided by traffic, within one in the last digit.
- Income by class is less than all passenger income (by 574,000 kroner in 1905/06). The printed average for all classes uses the smaller sum.
- Private lines: income less costs equals the surplus in every row, and the lengths add up to the printed totals of 1,305 and 1,353 km.
- Metals in 1906/07 are printed as 3.2 percent, but the tonnage fits about 3.4. The tonnage is kept.

## Skipped

- archive.org items named archivfureisenbahnwesen.v.NN: an earlier batch found HathiTrust marks in one, so none was opened.

## Gaps

- No railway pay, no coal cost and no everyday prices: the pages read do not give them. Nothing after March 1907.

## After the check
- 131 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
