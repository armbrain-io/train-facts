# Batch 542 decisions: staff pay and coal from Archiv für Eisenbahnwesen

130 records: 40 wage rows, 86 shipments, 2 cost rows and 2 accounts. All numbers were read on page images on January 1, 2027.

## Source

- Archiv für Eisenbahnwesen as open Google scans on archive.org: 1889 (bub_gb_actAAAAAYAAJ), 1890 (bub_gb_8GIwAAAAYAAJ) and 1892 (bub_gb_ycnNAAAAMAAJ). The pages used say only "Digitized by Google", with no "Original from" line. The details pages and title pages were not opened again in this batch; all three volumes are already cited by earlier batches.
- Printed pages cited: 1889, pages 424 to 429 and 677; 1890, pages 454 and 455; 1892, pages 964, 967 and 968.
- Read and not used: 1889, pages 430 and 431; 1890, page 427; 1891 (bub_gb_NsnNAAAAMAAJ), pages 666, 966, 975 and 982; 1892, pages 223 and 966; 1895 (bub_gb_nsrNAAAAMAAJ), page 975.
- Finding aid: the journal's own index for 1878 to 1898 (bub_gb_KU8wAAAAYAAJ), printed pages 2, 4, 6, 7, 22, 26, 37, 40 and 41. On those pages there is no heading for pay or coal prices; the nearest are working hours, workers' pension funds and the Saxon hard coal industry.

## Choices

- Russia 1887: the table gives head counts and total pay by service. The rows hold the totals for the group. The summary adds pay divided by head count and says it is our division.
- Bavaria: page 968 (1889 and 1890) covers standard-gauge lines and says staff spending means salaries and other staff costs. Page 677 (1886 and 1887) prints neither note, so its rows do not claim it.
- "Nutzkilometer" is kept as printed with a literal translation; the pages used do not define it.
- Saxon coal has three kinds of rows that must not be added together: all coal carried by the State Railways, Saxon hard coal taken away by rail, and coal used in Saxony by origin.
- The Saxon coal tables start before 1878 (1846 and 1869). They are kept because the same tables run to 1887.
- The coal article prints no price per tonne. The two cost rows give the value of all coal used in Saxony, as printed.
- Coal that came by road or ship is not a railway shipment and is left out.
- Ditto marks are kept in the quotes as „. "..." marks left-out columns. Half tonnes are written .5.
- The build ran through a copy of the batch 541 wrapper, which adds the Mark and ruble signs to the check and appends the extra facts. The build script was not changed.

## Sums checked

- Russia: all services add up to the printed totals for people and money, in all columns.
- Saxony: coal divided by line length fits the printed average within 1 tonne in all 19 years. Rail share of output fits the printed percent in all ten years. Coal kept plus coal sent out equals output in all eight years. Coal used by origin adds up to both printed totals.
- Bavaria: income less cost equals the surplus in both years. Inside plus exchange traffic equals all goods in both years.
- Bavaria 1889: the three kinds of income add up to 103,937,910 Mark, 100 more than the printed total. Total income less cost fits the surplus, so the total is kept and the income by kind is left out.

## Gaps

- No pay by single job, no daily or weekly hours and no coal price per tonne: the pages read on English working hours and Prussian pension funds had none. Research stopped at the reading limit. See leads-542.csv.

## Skipped

- No site refused access. The word search inside the index volume returned a server error, so the index was read page by page.
- The two Saxon coal value rows were removed: a whole country's coal bill is not a railway running cost or a price.

## After the check
- 128 records kept, 2 removed. `tools/build.py` must not be rerun for this batch from the old data file.
