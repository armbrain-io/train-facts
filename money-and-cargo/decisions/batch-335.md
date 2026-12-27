# Batch 335: United States, narrow gauge and small lines, passenger fares 1870 to 1919 (from the leads of batch 313)

## Sources used (all read on page images)
- Crofutt's Grip-Sack Guide of Colorado, preface dated January 1881: 21 more station pages (scan numbers 73, 74, 76, 81, 82, 83, 88, 89, 93, 94, 98, 105, 113, 115, 117, 119, 124, 129, 140, 144, 152). Scans 77, 107, 109 and 150 were also opened and gave no record.
- Maine railroad commissioners' report, tables for the year to June 30, 1900 (report pages 226 to 231 = PDF pages 264 to 269).

## Choices
- As in batch 313, the guide's fares carry no date: year is empty and the January 1881 preface is named in the source type and the summary. No class is printed, so class is empty.
- Which lines are narrow gauge follows batch 313 (guide pages 48 and 53 and the general index). Colorado Division rows are kept only where the guide points to Tour Two, places the station in Clear Creek Cañon, or the station lies on that branch. Broad gauge lines were left out.
- Where two railways met, shared a joint track, or the entry names none, the railroad is empty and the summary says so (Leadville via Pueblo, Leadville to Buena Vista and Hayden, Malta, Nathrop, Spanish Bar, St. Elmo).
- Combined rail and hack or stage totals were left out; the rail part was used where it is printed separately. Stage and hack fares, miners' and laborers' pay, board, hay and alfalfa are in costs as everyday prices.
- The guide contradicts itself twice. Denver to Beaver Brook is $1.50 (page 75) and $1.55 (page 89). Denver to Webster is $7.00 (page 153) and $5.65 (page 106). The station's own entry is the record; the other figure is a fact named amount_conflicting.
- Maine: accounts net result is "net income from operation", before interest and taxes. PDF page 265 repeats no railroad names or dollar signs, so those are cited from the first page of the same table (PDF page 264).
- Maine: on PDF page 265 only the local ticket line prints "per mile"; the other fare lines leave per_unit empty.
- Maine: Sandy River and Wiscasset and Quebec are known as two-foot lines, but these pages do not print a gauge, so the summaries do not state one.

## Totals checked
- For all five Maine roads the passenger revenue parts add up to the printed total, and earnings less operating expenses match the printed net income. One mismatch: the Rumford Falls and Rangeley Lakes parts (89,900.58 passenger and freight plus 1,191.30 other earnings) make 91,091.88, but the page prints 91,191.88; the printed total is kept and agrees with the printed net income. Sandy River revenue from passengers divided by passenger miles gives 3.88 cents and Washington County 2.57 cents, as printed for local tickets.

## Sites skipped or not reached
- No site refused.

## Gaps
- About 40 station pages of the guide are still unread, and other Maine years were not opened. Monson is not covered.

## Do not rebuild
- The two amount_conflicting facts were added after the build. `tools/build.py` must not be rerun for this batch without adding them again.

## After the check
- 91 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
