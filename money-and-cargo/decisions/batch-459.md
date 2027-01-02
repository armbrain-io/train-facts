# Batch 459 - India: yearly accounts of 40 railway systems, 1901, 1904 and 1907

- Result: 104 account rows and 1 game note, all from one official book. Every number was read on the page image.

## Source
- Statistical Abstract relating to British India from 1899-1900 to 1908-09, forty-fourth number, London 1910 (archive.org item india.history.resource.108760; title page is scan page n4). Printed pages 139 to 142: passengers, tons, gross earnings and working expenses. No Google or HathiTrust marks were seen on the pages opened.
- The same scan also holds the next abstract (1900-01 to 1909-10). Its railway pages were not opened, so later corrections to these figures are not ruled out.

## Choices
- The tables run from 1900 to 1909. Every third year was taken (1901, 1904, 1907) to keep the batch near 100 rows.
- The brief covers India and the colonies. One dense Indian source filled the batch, so there is nothing here for other colonies.
- Money is in pounds sterling because a note at the front of the book (scan page n5) says rupees were converted at 15 rupees to the £, except where the rupee was kept. These tables print £.
- Passengers and tons are printed in thousands and kept that way. Passengers include season ticket holders.
- Net result is left empty because the book prints no net column in these tables. The difference is given in the summary and marked as worked out here.
- The pages do not say whether a year is a calendar year or a financial year, so fiscal_year_end is empty.
- Footnotes listing the smaller lines counted in with a system are copied into the summaries. They do not say from which year each line was added.
- The book spells some names differently from table to table (Barsi and Barsi Light, Jodhpur and Jodhpore, Tarakeshwar and Tarakeswar). The earnings table spelling is used.

## Totals
- All twelve columns used (four tables, three years) add up to the printed Grand Totals. Two blurred figures were settled by a closer look and agree with the totals: Bengal Dooars expenses 1907 (28,533) and Eastern Bengal passengers 1901 (13,498).

## Left out
- Rajputana-Malwa 1901: already in batch 044, with the same passengers and tons.
- Mileage: the mileage table lists each small line on its own, not by system, so it does not match these rows.

## Gaps
- 1900, 1902, 1903, 1905, 1906, 1908 and 1909 are in the same tables and still free, apart from a few rows in batch 044.
- No split of earnings between goods and passengers. No rates, fares, wages, costs or shipments.

## Sites
- No site refused the browser.

## After the check
- 104 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
