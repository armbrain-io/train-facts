# Batch 471 decisions: Russia, Bulgaria, Romania and Portugal, 1893 to 1904

100 records: 30 accounts, 38 shipments, 18 pay totals, 8 average fares, 6 average freight rates. All numbers were read on page images on January 1, 2027.

## Source

- Archiv für Eisenbahnwesen, volume 28, 1905, the journal of the Prussian Ministry of Public Works (archive.org item bub_gb_a9TNAAAAMAAJ; title page is scan page n4). Batches 465 and 470 used other volumes.
- The pages say only "Digitized by Google", with no "Original from" line.
- Used: Russian railways in 1902 (printed pages 1132 to 1136, 1145, 1146), Russian monthly traffic for July to December 1904 (940 to 946), Bulgarian State Railways in 1902 and 1903 (249 to 251, 936 to 939), Portuguese railways in 1903 (1219 to 1221) and Romanian railways in 1903/04 (1222, 1223). Scan page numbers run 0 to 2 ahead of the printed ones.

## Choices

- Pay: the journal prints the number of staff and the total paid, not pay per person. The amount is the printed total for the whole group, and per_unit says so. The rubles a head in each summary are our own division and are marked as such.
- The private-railway pay table prints only "1" above its first column. That column was left out, and only 1902 was used.
- The Ussuri Railway in 1901 was left out: the last digit of its cost cannot be read for certain.
- Portugal: revenue is traffic income without tax, because the printed surplus is that figure less cost. The larger total with side income is in the summary. Freight revenue and freight carried are ordinary goods only; express goods are in the summary.
- Lisbon city line 1903: the page prints the result as 4 025 with no minus sign. The heading says operating surplus, although cost is above traffic income and the printed ratio is 1.04, so the result field was emptied in checking.
- Bulgaria 1901 and 1902: goods income includes baggage. Passenger income for 1903 is printed only as a percentage, so that field is empty.
- Russian monthly cargo is in wagon loads, and no weight per load is printed. Monthly income is printed for passengers and goods together, so it was not put on the goods rows.
- The average freight income per pud in 1901 was left out because its last digit was not clear.
- Romania: years are budget years as printed. No freight tonnes are printed on the pages used.
- The money marks Milr., Frcs. and Cts. were added through a scratch wrapper; the build script was not changed.

## Sums checked

- Russia 1901 and 1902: the European state, Asian state and private lines add up to the whole network for income and for cost. Staff numbers by service add up in 1893, 1901 and 1902, and so do the pay totals. The three parts of the 1902 pay total add to 2 rubles more than printed.
- Russia, printed surplus against income less cost: 3 rubles off for the European state lines in 1901; 1 ruble off for the Siberian Railway in 1901 and for the Central Asian and Transbaikal railways in 1902.
- Russia 1904: the parts add up to all goods carried in every month.
- Portugal: 1 milreis off in the 1902 network surplus and the 1902 Lisbon surplus. All other sums agree.
- Bulgaria 1902: printed income 7,364,703, cost 5,675,194, surplus 1,689,518, but the difference is 1,689,509, and the three income lines add to 7,364,632. Bulgaria 1901: the income lines add to 3 francs less than the total. Bulgaria 1903: income adds up exactly.
- Romania: all three years agree.

## Skipped and gaps

- No site was blocked.
- Argentina, Norway, Japan, Egypt and Serbia were not reached; see the leads.
- No everyday prices and no published tariffs.

## After the check
- 100 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
