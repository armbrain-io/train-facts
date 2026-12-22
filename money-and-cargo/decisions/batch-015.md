# Batch 015 - American Civil War, Confederate states, 1861-1865

## Sources

- Five documents on csa-railroads.com carry most of the batch: 1864 annual reports of the Richmond & Petersburg, Virginia Central and Wilmington & Weldon, and the railroad conventions of October 1861 and December 1862. The Wilmington & Weldon facts were checked against a page scan of the printed report at the State Library of North Carolina and now cite it. The other four are typed transcriptions, not scans, so typing slips there cannot be ruled out; `source_type` says so.
- The 16 Macon to Savannah cargo rows (SHIP-015-003 to 018) were removed in checking. The website table names no source, and the Central of Georgia superintendent reports for 1861, 1862 and 1863 do not hold it. The table is kept as a lead.

## Money

- Amounts from late 1861 on are recorded as Confederate dollars or cents, inflated paper money, never adjusted. The 1861 convention says payment was in Confederate Treasury notes or bonds. The Wilmington & Weldon report says its figures are in depreciated currency. For the two Virginia companies and the 1862 convention the money is inferred from place and date, not printed.
- For the 1861 figures quoted in the 1864 reports the money is not stated, so the currency reads "money not stated".
- Virginia Central freight lines of 4.00, 1.75 and 2.00 print no dollar sign. They are read as dollars because the same table gives 38 cts. for 1860 and the text says freight rates are about ten times those of 1860.
- Fractions are written as decimals (11 1/4 as 11.25); the quotes keep the printed form.

## Choices

- Convention rates belong to no one railroad, so the railroad field is empty. The December 1862 tariff carries year 1862 and took effect on 1 January 1863.
- Average receipts per ton or passenger are marked `average`. The kind of ton is not stated.
- Oil, tallow, lumber, iron, nails and shovels are filed under `repairs`, the nearest kind on the list.
- Price ranges (meat at five to six dollars a pound, board, clothes) were left out because the amount must be one number. Prices of 1860 appear only in summaries.
- Prices of cars and car wheels were left out, and so was the 1864 line on clothing and feeding enslaved workers, because it states no unit.
- `fiscal_year_end` is empty for the Richmond & Petersburg and for the Wilmington & Weldon's 1863 row, because the page does not state it for them.

## Totals checked

- Richmond & Petersburg receipts, expenses, quarterly expenses and tonnage add up. So do Virginia Central receipts, working expenses and net, and Wilmington & Weldon receipts, cost and net.
- Wilmington & Weldon road repairs: the transcription prints a subtotal of $47,060.50, a typing slip. The scan prints 347,060 50, which adds up. The transcription also dropped the cents of the 1864 net receipts (1,232,301.62), now corrected.
- The scan prints cents after a space (1,777,738 35). Quotes keep that; values use a decimal point.
- Virginia Central expenditure is 2,212,122.38 in the table and $2,212,128.38 in the text. The table figure is used, because it agrees with the net.

## Gaps

- Nothing from Texas, nothing dated 1865, and no accounts for 1861 or 1862. No tie, rail, water, toll or insurance prices, no lodging price, and wages only for mechanics and machinists.
- No seasonal figures; the field is empty in the game note.
- No site blocked the browser. The Official Records and docsouth.unc.edu were not opened.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
