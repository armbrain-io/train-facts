# Batch 014 - American Civil War, Union states, 1861-1865

## Sources

- All figures were read on page scans at the Internet Archive: Pennsylvania state returns for 1861, Pennsylvania Railroad reports for 1864 and 1865, Lehigh Valley report for 1864, Massachusetts state returns for 1863, the 1866 report on the US military railroads, a Chicago trade review for 1864, and the 1893 US Senate report on prices, wages and transportation.
- The 1893 Senate report was compiled long after the war. It says the older averages came from "sources believed to be reliable".

## Money

- Greenbacks (paper money) and gold were both in use, but none of these sources says which its figures are in. Each summary says so. Nothing was converted.
- Batches 003 and 004 hold average rates for some of the same railroads for 1860 and 1866, from another table with different figures. The two series should not be joined up without checking which money each uses.

## Choices

- Grain rates change by date within a year, so several rows share one year; the date is in the row quote and summary. A small wrapper outside the repo lets the build script accept them.
- Grain rates have an empty `rate_kind`. The table says rates "charged" and does not say whether they are published rates or what was paid after discounts. The independent check removed the earlier `published`; every change is in batch-014-check.csv. Rerunning the script would undo the check.
- The wages table hides the railroad's name (Establishment No. 76, Massachusetts), so the railroad field is empty. Fractions are written as decimals (1.16 1/2 as 1.165). Where men in one job had two rates, the printed average is used.
- Pennsylvania returns print no year end. The Pennsylvania Railroad's accident table runs November 1860 to October 1861. Year is given as 1861 and `fiscal_year_end` is empty.
- Fuel and tax totals for a whole year are kept as costs with `year` as the unit. They are bills, not unit prices, and the summaries say so.
- The army ran southern lines in Virginia and Tennessee. They are kept here because the Union worked them.
- The Pennsylvania Railroad's first class way fare of 2 1/2 to 3 cents was left as a note, because the amount must be one number.

## Totals checked

- Tonnage by cargo adds up for all four Pennsylvania returns used, and so do their earnings. The Delaware, Lackawanna and Western's three expense tables add up to its 891,483.64.
- Lehigh Valley receipts, expenses and net add up. So do the Amherst line's income and expenses.
- Pennsylvania Railroad 1865: the earnings lines add up to 40.00 more than the printed total. The troops line prints 1,278,884.60, but 1,278,844.60 fits both the total and the stated increase over 1864. The printed line is kept and the summary says so.
- Pennsylvania Railroad 1864 calls 2,366,213 the "whole number of passengers" on one page and first class passengers on another. The 1865 total does include emigrants and troops.
- The 1893 report gives other freight earnings for the Pennsylvania in 1861 (5,398,026) than the state return (4,812,291.65). Only the state return is used.

## Sites

- No site blocked the browser and no check was met. One search address on an Internet Archive server gave a 404 page; another copy of the same volume was used from the same archive.
- One scan of the Pennsylvania returns printed in 1864 holds only a few pages, so it was not used.
- The Official Records of the war were not opened; the only copies found in searching were on the Portal to Texas History, which is barred for this work, and on sites that republish the text.

## Gaps

- No fares after 1861, no petroleum figures, no tie prices, no lodging price, and no agreed national troop tariff. The only troop fare is the Philadelphia and Erie's 2 cents a mile in 1861.

## After the check
- All 99 records kept; 15 corrected. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.

## Second recheck (batch 306, 26 December 2026)
- All 99 records compared again; 49 had summaries or quotes fixed, none removed. See decisions/batch-306.md.
