# Batch 519 decisions: England, 1842 to 1865 (three large companies in the 1867 commission returns)

150 records: 124 rates and 26 fares. All numbers were read on page images on January 1, 2027.

## Source

- Royal Commission on Railways, Returns from Railway Companies, printed 1867 (archive.org item B-001-002-977). The pages read say only "Digitized by Google", with no "Original from" line. The print date was taken from batch 518, which read the title page; it was not opened again.
- Pages used: index (n7), London and North-western page 10 (n18), Midland page 42 (n50), South-eastern page 65 (n75).

## Choices

- The "Inquiry No. 9" tables print years at the head of their columns, so their rows are dated. The form asked for average rates, so rate_kind is "average".
- London and North-western: the column headed 1840 holds figures the company marked 1842 (fares, horses, carriages) and 1843 (oxen, sheep). The marked years are used.
- Midland: only the 1850 column is used. The last column has no year printed at its head, so it was left out.
- South-eastern: the 1848 and 1865 columns are used in full. From 1853 only fares, fish, coal and salt are used, to stay within 150 records.
- Ranges such as "½d. to 1d." are kept as printed.
- Goods classes print no "per ton" on their lines, so the unit is only "mile".
- The 11 live stock charges between Lancaster and London have no date, so their year is empty. Their rate_kind is empty too, because the page does not say published, paid or average.
- Country is "Britain", as in earlier batches. Company names follow the returns; the index prints "South Eastern" and "London and North Western".

## Left out

- Iron castings on the South-eastern: the company called it "An indefinite term" and gave no figure.
- Lime on the Midland in 1850: "None carried for long distances."
- Great Northern: the company declined to fill in the Inquiry 9 table.
- Lancashire and Yorkshire: its 1865 figures carry a note calling them "an approximate estimate only".

## Gaps

- No Welsh company is covered. The London and South-western page opened (n141) ends at Inquiry 4 and holds no dated table. Pages not listed here or in leads-519.csv were not read, except n137 (London and South-western mineral charges, not used).

## After the check
- 150 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
