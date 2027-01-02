# Batch 500 decisions: German state railway pay, running costs and fares, 1895/96 and 1906

## Source

- Archiv für Eisenbahnwesen, 1897 volume (archive.org item bub_gb_bXAwAAAAYAAJ) and 1908 volume (bub_gb_3bzNAAAAMAAJ). Every cited page was opened as an image. The pages say only "Digitized by Google", with no "Original from" line.
- Used: the Prussian state railways in 1895/96 (printed pages 267 to 269, 274, 275, 278 to 280) and the Prussian-Hessian state railways in financial year 1906 (printed pages 390 to 401). Batch 031 took the yearly accounts and two upkeep totals for 1895/96 from the same 1897 review; those are not repeated.
- The volume year of the 1897 book comes from the printed line "Archiv für Eisenbahnwesen. 1897." at the foot of page 277. Its title page was not opened in this batch.

## Choices

- Pay is by staff group, as printed. The pages do not give pay for single jobs such as engine driver or guard. The amount is the group total; a figure per head in a summary is our division and says so.
- Fares by class are averages (income divided by traffic), not ticket prices. Rows by kind of ticket hold the total income for that kind; a figure per ticket is our division.
- Coal prices per tonne are our division of two printed figures. No price for a rail or a sleeper is printed; track materials are one sum, kept under "repairs".
- Liability and damage payments are under "insurance" because the list has no closer kind. The summaries say they are payouts.
- Ticket tax was paid by passengers; the summaries say so and give its start dates.
- Spending on buying locomotives and cars is printed but left out, as the method asks.
- The country follows from the railway named in the heading. Long s is kept in 1895/96 quotes. The printed Mark and Pfennig signs are typed as ℳ and ₰. Small raised decimals are written as ordinary decimals.
- The 1906 figures include Hesse, and the 1895/96 figures do not, so the two years are not the same network.

## Total checks

- 1906: every spending group used (titles 3, 4, 6, 7, 8, 9 and 12), the ticket kinds and the ticket tax add to the printed totals.
- 1906 mismatch: temporary officials are printed as 9,391, but the three grades add to 9,381, and the printed staff total of 448,035 fits 9,381.
- 1906: track laborers are 71,383 on page 394 and 73,994 on page 391. The pages do not explain it.
- 1895/96: coal, oils, track upkeep, workshop costs, welfare costs and ticket kinds add to the printed totals.
- 1895/96 mismatch: the five groups of staff spending add to 279,634,260 Mark; the printed total is 279,640,410.
- Each average per passenger-km was checked by dividing income by traffic. The checker found one exception: FARE-500-038 is printed as 4.05 Pfennig where the page totals give 4.04; the printed figure is kept.

## Skipped and gaps

- Other volumes uploaded to archive.org under names like "v.34.1911" were not opened, because where the scans come from is not stated.
- One archive.org text search hit a fetch limit. No site refused the browser.
- No years before 1895 or after 1906, and no Bavarian, Saxon or Baden rows.
- The build ran through `wrap500.py`, which adds money marks to the quote check; the build script was not changed.

## After the check
- 110 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
