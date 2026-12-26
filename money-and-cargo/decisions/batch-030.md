# Batch 030 - Germany (the German states), 1835-1870

- Sources, all read from page images on archive.org: Die Leipzig-Dresdner Eisenbahn in den ersten fünfundzwanzig Jahren (company anniversary report), Die Eisenbahnen Deutschlands, part 2,2 on the Prussian railways (1840s; only the Berlin-Frankfurt chapter), a travellers' guide to European railways printed in Hamburg in 1843, and the 1869 report of the Palatinate Railways.
- Money: Prussian and Saxon Thaler with Silbergroschen (Sgr., sg.), Groschen (Gr.) and Pfennig in the north; Gulden (fl.) and Kreuzer (kr., Xr.) in the Palatinate. One wage is in British pounds, as printed. Nothing was converted.
- Amounts in two or three coins keep the printed form (2 Thlr. 5 Sgr.; 3,377,769 fl. 9 kr.). Halves and quarters are written as decimals, thirds as fractions. Small raised decimals in the 1869 report (4,32) are written as 4.32. The Thaler sign in the 1843 guide is written Thlr.
- Units stay as printed: Meile, Centner or Zentner, Klafter, Schock. The Berlin-Frankfurt tariff says its Zentner is 110 Pfund. The length of the Meile is not stated in the pages read, so no distance was converted.
- "Frankfurt" on the Berlin line is written Frankfurt (Oder), because the stations are Fürstenwalde and Briesen.
- Berlin-Frankfurt tariff and fares are dated 1844: p. 512 says the newest operating rules date from 1 May 1844 and are given under timetable and tariff.
- "For any longer haul" in that tariff is entered as Berlin to Frankfurt; the discount note on the same page describes case b that way.
- Berlin-Frankfurt accounts and costs cover 23 October 1842 to 31 December 1843, not one year. Printed spending of 280,926 Thaler includes 134,000 Thaler of interest, so operating_cost is left empty and the figure is in the summary.
- The 1843 guide does not date its fares, so year is empty. It lists fares from low to high without naming classes, so the class field says "lowest" or "highest fare listed". Two middle fares with unclear fractions (Augsburg-Munich, Leipzig-Dresden) were left out.
- Rail prices for the first Leipzig-Dresden section carry no date on the page, so year is empty.
- 1869 averages (income per Centner, passenger or animal) are marked average; they are not tariff prices.
- The build script did not know the money words Thlr., Sgr., sg., fl., kr. and Xr. and stopped on 18 records. The shared script was not changed. A scratch copy with only those words added to its list of money words wrote these files. One of the 18 was a real gap (a quote without its money) and was fixed.

## Total checks
- Berlin-Frankfurt: income lines add up to 340,374 Thaler; spending A to D adds up to 280,926; freight by station pair adds up to 328,773 Zentner 74 Pfund, all as printed.
- Freight by month for 1843 adds up to 328,775 Zentner 36 Pfund. The heading says it includes express freight, but it does not reach the 339,600 Zentner of ordinary and express freight together.
- Monthly receipts for November 1842 to December 1843 add up to about 342,440 Thaler, against total income of 340,374. The page does not explain the gap. Monthly receipts are not used as rows.
- Palatinate 1869: income less spending equals net for both lines; livestock adds up for the Ludwigsbahn and Maximiliansbahn.
- Maximiliansbahn goods: income divided by weight gives about 3.51 Kreuzer a Centner, the report prints 3.48. Neustadt-Dürkheim (1.82 against 1.80) and Landstuhl-Kusel (1.93 against 1.92) differ slightly too. Printed figures are kept.
- Neustadt-Dürkheim coal income is 6,815 fl. 34 kr. on p. 66 and 6,815 fl. 24 kr. on p. 67. Not used as a row.

## Gaps
- Only one wage. Pay by job was not found; the Berlin-Frankfurt accounts give only lump sums for groups of staff.
- No water, ties, tolls or everyday prices. No coal or coke price.
- The 1850s have only Leipzig-Dresden yearly totals, and the 1860s have no published rates or fares.
- Not found or not opened: Prussian government railway statistics, Hendschel's timetables, Baedeker guides, Cöln-Minden reports. Berlin-Potsdam and Nuremberg-Fürth are covered thinly or not at all.
- No site blocked the work. archive.org's search inside a book failed with a server error, so pages were found by position.

- 1869 average journey: printed 2.79 Meilen (Ludwigsbahn) and 2.36 (Maximiliansbahn), but the report's own figures give about 2.70 and 2.28. Kept as printed.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Second recheck (batch 276)
- All 85 records were compared again with the page images. No amount was wrong and no record was removed. `rate_kind` was emptied for RATE-030-015; country, railway, rate-kind and ditto-mark quotes were corrected; printed conditions were added to summaries; game notes were trimmed to what their rows show. Details are in `decisions/batch-276.md`.
