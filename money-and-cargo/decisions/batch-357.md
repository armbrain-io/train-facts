# Batch 357 - Canada, 1854 to 2024: fares, freight rates and railway pay

- Result: 18 fares (1857), 37 freight rates (1857, 1860, 1863, 1872) and 50 pay rows (1854, 1899, 1900, 1977, 2020 to 2024). Numbers were read on the page image, or on the live table page for Statistics Canada.
- Sources: four tariff sheets and books and one pay book on archive.org, an 1855 inquiry report, and two Statistics Canada sources.
- 1857 Grand Trunk fares: the sheet prints sterling and dollars side by side. Dollars are recorded and sterling is in the summary. Each pair was checked at about 4.11 shillings to the dollar. Row 12, Collingwood, does not fit that ratio and was not used. The date is printed at the foot of the sheet. The sheet does not say if fares are one way, so per_unit is empty.
- 1863 Grand Trunk rates: the sheet prints no money name and no unit, so both are empty. The Toronto rates on the same sheet carry no date and were left out.
- 1860 Brockville and Ottawa rates: the lumber and live stock columns use a decimal point under a heading that says cents, with no dollar sign. Currency is empty for them. The figure for distance to Franktown is damaged, and salt to Smiths Falls is a fraction. Both were left out.
- 1854 Great Western pay: the evidence gives no period for the 70 dollars of engine drivers, so per_unit is empty.
- 1899 and 1900 pay: each schedule prints its own start date, which is the year used. The Canadian Pacific Eastern Division table for passenger trains shows no date on the page read, so it was not used. The title page of the book was not found among the leaves opened. "About 1900" in the source type comes from the dates of the schedules and the archive.org catalogue.
- 1977 pay: the hourly figures are printed in the table and recorded as printed. Every row was also recalculated from the printed pay, hours and staff as a test. All agree within the last digit. The yearly figure for section foremen at Canadian National is faint and is not used.
- 2020 to 2024 pay: the table opens with all jobs together, and only that view was read. Dividing its rounded totals gives the printed hourly figures cut off, not rounded up (43.58 against 43.5 for 2020).

## Totals checked
- No column was used whole, so no totals were added up. The 1977 rows were checked by division, as above.

## Skipped
- canadiana.ca: its terms page refused the page fetcher, so nothing was opened there. The scans cited are the copies hosted on archive.org by their contributors.
- Great Western emigrant fare from Hamilton in the 1855 report: the page does not print the year.
- Negotech collective agreements: terms for commercial reuse were not checked, so nothing was opened.
- Not opened, as told: HathiTrust, otc-cta.gc.ca, cn.ca, the Transportation Data hub, viarail.ca, worldbank.org.
- No sign-in and no human check was met.

## Gaps
- No ticket prices for 1970 to 2026 were found on a usable page in the time given. The French search led only to yearbooks already covered and to sites not opened.
- Nothing before 1854. No freight rates after 1872 were added.

- Canadiana.org: its terms page returned a client error, so nothing was opened on that site. Four public-domain scans (1854 to 1872) were read on archive.org, where Canadiana.org is listed as contributor.

## Independent check
- All 105 records were compared with the cited page images or live table. No amount was wrong and no record was removed. Changes are in batch-357-check.csv.
- The names of the Brockville and Ottawa Railway and of the Grand Trunk Railway (1863 sheet) run across two page images, so the railroad quotes show only the part on the cited image.
- The 1977 report links show a notice page about archived content first; after Continue the PDF opens, and the page number may have to be typed again.
- Terms: the archive.org records print no reuse restriction; the 1977 report asks only for credit to Statistics Canada.

## After the check
- 105 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
