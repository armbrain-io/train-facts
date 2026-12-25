# Batch 193: Germany 1870 to 1895

- Sources: page scans of the Statistisches Jahrbuch für das Deutsche Reich 1888 (pp. 101-108, 127-128) and 1892 (pp. 102-108, 132-133), Mannheim University Library. Every cited page was opened as an image.
- Page numbers: in the 1888 volume the file number is the printed page plus 9; in the 1892 volume it is the printed page plus 11.
- Years already in batch 031 for the same item (1872, 1877/78, 1882/83, 1887/88, 1891/92 accounts; 1872, 1877/78, 1880/81, 1891/92 goods rates; 1872 and 1891/92 fares; 1891 goods) were not repeated.
- Which lines are counted: the 1888 volume leaves narrow-gauge lines out until 1879/80 and includes them from 1880/81. The 1892 volume is standard gauge only, so its totals for the 1880s are a little lower. This is a difference in coverage, not a conflict. The rows say which one applies.
- Years: up to 1876 calendar years; from 1877/78 partly calendar years and partly budget years from 1 April or 1 July (1888 volume, p. 101, note 1). fiscal_year_end is left empty.
- Checks: for every accounts row the income parts add up to total income, and income less costs equals the surplus. For every goods row the four movements add up to the total. No mismatch.
- Average income per tonne-kilometre and passenger-kilometre is printed by the yearbook, not worked out here. In 1870 and 1871 the goods traffic count leaves out the Bavarian state railways. From 1878/79 it includes livestock, vehicles and chargeable service goods, so the 1870s and 1880s are not exactly alike.
- "_words" is set only on rows from the 1892 volume, which prints short years (88/89, 90). Their quotes show the short form next to a full year or the "18.." heading.
- Prices are wholesale yearly averages. The checker read the notes under the tables on pp. 127-128 of the 1888 volume and pp. 132-133 of the 1892 volume: none changes a row used here.
- Route length is left empty. The checker read the notes on that column (1892 volume, p. 102): it is the length owned at the end of the year and includes lines run for the building fund, whose income is left out of the accounts, so the two do not cover the same lines.
- Skipped: Archiv für Eisenbahnwesen 1891 on archive.org, because its text search returned an error twice. The other two Archiv volumes were not opened. No site refused the browser.
- Gaps: no railway pay by job, no fares by class, no published tariff rates, no single state railway for this period.

## After the check
- 75 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
