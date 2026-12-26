# Batch 304 - American Civil War railroads, second search, 1861 to 1865

## Sources used

- Returns of the railroad corporations in Massachusetts for 1862 (printed 1863), page scans: pay of switchmen, gate-keepers, signal-men and watchmen on nine railroads, fuel, tax and repair bills for three, and accounts for three. Earlier batches used the 1860 and 1863 volumes, not this one.
- Richmond & Petersburg Rail Road freight table in force from October 12, 1863, with a note of December 17, 1864.
- Proceedings of the September and October 1864 conference that set what the Confederate government paid Virginia railroads.
- North Carolina Railroad directors' minutes of January 22, 1864.
- The three southern documents are typed transcriptions on csa-railroads.com, not scans, so typing slips cannot be ruled out. `source_type` says so. The site names no archive on these pages.

## Money

- The Massachusetts returns do not say whether figures are in paper money or gold.
- None of the three southern documents prints what kind of dollar it means. The currency reads "money not stated" and the summaries give the place, as batch 015 did for its 1861 rows.

## Choices

- Massachusetts pay is each company's own average per month. No average was worked out here. The year 1862 comes from the title page; the opened pages print no year-end date, so `fiscal_year_end` is empty.
- The Boston and Worcester prints "$" and a blank for gate-keepers, and the Boston and Lowell and others leave pay lines empty; no row was made.
- Fuel, tax, rail and repair rows are bills for a whole year, with the number of cords or tons in the item name.
- Boston and Lowell net earnings are after interest of $26,720; the summary says so.
- Freight and passenger counts were left out of the accounts because some digits were not checked at higher zoom.
- Richmond & Petersburg: the Petersburg and Port Walthall Junction column is used, plus three rows to Clover Hill. The table prints dollars with a point (2.50) and cents without (30). Rows left out: pianos ("10", unclear whether dollars or cents) and wheat fans ("200" beside 2.50 and 3.00, a likely slip). Guano is printed twice, at 10 cents in the table and in the list of 30 cent goods; the table figure is used and the summary mentions the list.
- `rate_kind` is `published` for the company's table and empty for the government rates, which the page calls agreed rates of compensation.
- $2.62 1/2 is written 2.625. Fares and one rate printed in words are written as numerals.

## Totals checked

- Boston and Lowell, Boston and Maine and Boston and Providence: miscellaneous expense lines add up to the printed totals, and so do total expenditures. Boston and Lowell income and net also add up.

## Skipped

- railroads.unl.edu (army railroad pay rolls of August 1865): the footer says all rights reserved. Only its document list had been read by the page fetcher; no pay roll was opened and nothing is used.
- docsouth.unc.edu: not opened. HathiTrust, core.ac.uk, fraser.stlouisfed.org and the archive.org search address: not opened, as told.
- No site refused the browser and no check was met.

## Gaps

- No pay for engine drivers, firemen or conductors, and no southern pay. Nothing dated 1861 or 1865.
