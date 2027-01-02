# Batch 567: earliest United States railroads, 1835-1848

## Sources

- Western Rail-Road Corporation, annual meeting of March 12, 1840 (archive.org: proceedingsofann00westrich). Details page says "NOT_IN_COPYRIGHT".
- Petersburg Railroad Company, report for the twelve months to September 30, 1848 (reportofpetersbu1848pete). Printed 1848; the details page shows no licence line.
- Philadelphia, Wilmington and Baltimore Railroad, report for 1843 (annualreportofph00phil_34). Details page says "No copyright or title page."
- No sign of a HathiTrust copy was seen on the details pages or on the pages opened. Every figure was read on the page image.

## Choices

- The Western Rail-Road freight and fare table is a proposal printed in the March 1840 meeting report, not a tariff known to have been charged. Every such row says so and rate_kind is empty. Cargo names are short forms of long printed lists.
- Left out of that table: flour from Boston (33 1/3 cents, not a plain number), and the lumber and wood averages from Worcester.
- Boston and Worcester fares: the page does not name the two ends of the trip, so the places are empty.
- The Petersburg report counts its own road and the Greenesville road separately and together. These are separate account rows. "Total 1847" has no printed end date, so fiscal_year_end is empty.
- Petersburg passengers by month were read but not stored as rows, to stay within 150.
- Group pay totals (for example all engineers, conductors and firemen together) are not pay by job, so they are not wage rows.
- Country quotes: the Petersburg and Philadelphia pages read name only the states of North Carolina and Delaware.
- Ice haul and ice price: no year is stated beyond "the past season", so the year is empty.

## Totals

- Petersburg: all nine monthly columns checked (five cargoes, freight money, passengers, through and local travel) add up to the printed totals. The twelve expense lines add up to $76,884.75.
- Philadelphia, Wilmington and Baltimore: every 1842 and 1843 expense line and subtotal adds up.
- The same report prints two sums for 1842, $184,463.63 in the cost-per-mile table and $192,207.44 elsewhere. A footnote on page 8 explains the $7,743.81 difference. The larger figure is used.
- Page 8 prints the fall in expenses from 1842 to 1843 as $15,433.75. The two figures above it differ by $35,433.75, so the printed difference is not used.

## Gaps

- Tanner's 1840 survey, Gerstner's German original and the American Railroad Journal were not read. Catalogue searches found journal issues, but not the two books.
- No freight rate known to have been charged by kind of cargo was found, apart from the ice contract. No site blocked the work.

## After the check
- 150 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
