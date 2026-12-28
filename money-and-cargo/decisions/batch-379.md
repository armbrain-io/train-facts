# Batch 379 - Canada, railway pay by job group, 1986 to 2024

- Result: 43 pay rows after checking. Managers and supervisors 1986 to 1990 (5), professional and technical staff every second year 1986 to 2024 without 1990 (19), working foremen every second year 1986 to 2024 without 1990 (19). The two 1990 rows were removed as duplicates of batch 178 (IDs 008 and 028 are not reused).
- Source: Statistics Canada, table 23-10-0061-01, Railway industry summary statistics on employment, by occupational categories and mainline companies, release of 2026-04-28. Used under the Statistics Canada Open Licence. The licence page (https://www.statcan.gc.ca/en/terms-conditions/open-licence) was opened at the check: it allows anyone to use, publish or sell the information and products made from it, with a credit. For a product built on the data the notice is: "Adapted from Statistics Canada, name of product, reference date. This does not constitute an endorsement by Statistics Canada of this product." Apart from that notice, the name, logos and government symbols may not be used without written permission.
- Every stored link opens the live table already set to the job group and the years, so nothing has to be chosen by hand. Each link was opened in that exact form.
- The amount is the printed average hourly employee compensation. It is an average cost per paid hour, not a set pay rate. The yearly average and the number of employees are in the summary.
- Money is "dollars (as printed)": the table does not say Canadian dollars.
- Quotes: a row has up to 39 years, so quotes show the value with its neighbors and mark the rest with "...".
- The all-jobs rows for 2020 to 2024 are in batch 357 and are not repeated.
- The table title has a footnote, opened at the check. It warns that figures may change from year to year with exchange rates, reclassified accounts, mergers, and companies entering or leaving the industry. Every summary now says so. It marks no particular year as a break.
- Managers in 1990: this table prints 27.4, the 1990 yearbook in batch 178 prints 27.3 with the same employees, hours and yearly pay. Pay divided by hours gives 27.35. Both are kept and the summary says so.

## Totals checked
- For every year read (not only those used), pay was divided by hours, pay by employees and hours by employees. The printed hourly figures agree to one decimal, rounded; except five that are one tenth off plain rounding: one tenth above for managers 1990, professional staff 1999 and working foremen 1988, one tenth below for working foremen 2019 and 2020 (2020 is used: printed 40.4, division 40.47). The printed figure is kept. Yearly averages differ from the division by at most 40 dollars (working foremen 2015), which fits the employee count being a whole number.
- In 2015 the number of working foremen drops to 849, then returns to 1,247 in 2016. The page gives no reason on the part read. 2015 is not used.

## Skipped
- Nothing refused or blocked. One saved-view link showed "Data currently unavailable", and two job-group numbers tried (11 and 13) showed an empty table.

## Gaps
- Short of the 90 records aimed for: each table page is large and the reading budget ran out.
- Job groups not read: those numbered 4, 5, 7 to 10 and 12 on the page (names not seen), and managers after 1990. Train crews were not found among the groups read.
- Fuel and operating tables were found by search but not opened. They are in the leads file.

## After the check
- 43 records kept, 2 removed (repeats of batch 178). `tools/build.py` must not be rerun for this batch from the old data file.
