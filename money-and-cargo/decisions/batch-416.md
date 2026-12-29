# Batch 416: Finnish railway pay, 1968-1984

43 wage rows and 8 everyday pay rows, all Finland. The target was about 80; three of the four leads could not be read as page images and the reading budget ran out.

## Sources
- Hourly pay reports of Statistics Finland on otos.stat.fi: PA 1981:18 (July and November 1980), PA 1983:1 (November 1982), PA 1984:7 (November 1983, and a run of months from September 1981), PA 1984:32 (March 1984). Monthly pay of state contract staff in November 1968: PA 1969:33.
- Licence: the item pages of all five reports show CC BY 4.0 (the check opened each one). The covers of the 1981-1984 reports ask that the office be named as source. Credit: Statistics Finland. The item page of PA 1984:32 is titled March 1983 in Finnish by mistake; the report's cover and tables say March 1984.
- Every figure was read on the page image.

## Choices
- Batch 405 has July 1981 and May 1984 from the same series. The month is part of the job name here so that months of one year stay apart.
- The rows for men and women come from the table by branch, row "Liikenne/VR". The rows for all staff together come from a separate run of months that counts both sexes.
- Checks: men plus women equal the combined count in November 1982 (1,295 + 167 = 1,462) and November 1983 (999 + 148 = 1,147). Time and piece rates for men, weighted by the printed share of hours, come slightly under the printed regular average, as expected, because that average also holds working-condition supplements.
- The 1980 report (cover) says that the total adds overtime, emergency work and the holiday-work raise to regular pay, and leaves out standby pay and separately paid holiday money.
- Women on piece work in November 1982 and March 1984 are a tiny share of hours (1.2 and 0.1 percent), so those rates rest on very little work. In November 1983 no piece rate is printed for women.
- The November 1968 pay total for VR is for 753 people together, not per person. Its cover says that railway construction and track workers doing earthwork and similar jobs are left out, and that only full-time staff paid for the whole month are counted. VR, Tieto and Muu add up to the printed transport line in the columns checked (number, basic pay, total earnings).
- The locomotive cleaner of November 1968 is in a table of all state jobs, so the railroad is empty. The other jobs taken from that table are general state pay and sit in costs as everyday price.
- Currency is written "Finnish markka (mk)" as in batch 405. The reports do not say that these are new marks (from 1963), so the check took that sentence out of the summaries.
- The table title for November 1980 (men) misprints the month as "marrraskuussa"; the quote keeps it.

## Skipped
- Three leads only download in the browser and never show a page: the 1938 railway statistics, civil servants' pay of October 1985 and contract staff pay of October 1987. The page fetcher got a client error on the first and text only for the other two, so no number was taken from them.
- The March 1986 hourly report was opened. Its table uses a new list of branches with one transport column and no VR row, so nothing was taken. Other hourly reports after May 1984 were not opened.

## Gaps
- Nothing before 1968 or after 1984. No engine drivers or conductors. No fares or freight rates: none were on the pages read.

## Check
- All 51 records were compared with the page images; every figure matched. Changes are in batch-416-check.csv.
- From September to November 1981 the VR count fell by 2,972 while the industry count in the same table rose by 2,620. The pages read (cover, page 2 and the tables used) give no reason, so rows before and after may not count the same group.

## After the check
- 51 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
