# Batch 612 decisions: British colonies, 1870 to 1880

## Sources

- Statistical Abstract for the Several Colonial and Other Possessions of the United Kingdom, Twelfth Number (1860 to 1874, printed 1876), archive.org item statisticalabstr1012grea. Used: printed pages 86 and 87. Title page opened.
- The same yearbook, volume with railway lengths for 1870 to 1880, archive.org item statisticalabst1821grea_0 (the details page lists numbers 18 to 21). Used: printed pages 84 and 85. The scan opens at the contents page and no title page was found, so the issue date is not stated in the rows; the years are printed over the columns.
- Both details pages show no licence and no rights limit ("No copyright page found"), and no HathiTrust mark. Both are British government books of the 1870s and 1880s scanned by the University of Illinois.
- Every figure was read on the page image. WebFetch was used only to find pages and read the details pages.

## Choices

- One row per colony and year. Traffic and money are printed only for 1870, 1873 and 1874; the other rows hold the length of line only.
- The tables print total receipts only, with no split between passengers and goods, and no goods tonnage. Those fields are empty.
- Money is "£ (as printed)". The table prints India in £ too and does not say on that page how rupees were turned into pounds.
- Total cost of construction is in the summaries, because the accounts file has no column for it.
- South Australia lengths with a star include horse railways (footnote on both pages).
- Natal is filed under South Africa, as in earlier batches; the page prints only "Natal".

## Left out

- Already in the dataset with other government figures: New South Wales 1870, 1875 and 1880 (batch 189), Victoria 1879 (batch 046), South Australia 1871 and 1875 (batch 558), Cape of Good Hope 1873 to 1880 (batches 385 and 199). South Australia's 1874 receipts are in batch 558, so the 1874 row here leaves them empty.
- Those earlier rows do not always agree with this yearbook. New South Wales 1870 has the same receipts (£307,142) but 776,707 passengers there and 1,057,368 here. Cape 1875 is 115 miles there and 147 here.
- Dominion of Canada 1877: the second digit is unclear on the scan, so the year is left out.
- Mauritius (66 miles) and Jamaica (25 miles) print the same length every year, so only 1870, 1875 and 1880 are kept.

## Totals checked

- Printed Australasian totals match the sum of the colonies for every year from 1874 to 1880, and for 1870, 1873 and 1874 in the Twelfth Number. The 1873 total in the later volume has an unclear last digit; the colonies add to 1,499.
- Receipts less expenditure equals the printed net receipts in every row that has all three.

## Where the two issues disagree on length

- India: 4,833 and 4,775 miles (1870), 5,702 and 5,695 (1873), 6,192 and 6,277 (1874). Victoria 1870: 274 and 276. South Australia 1873 and 1874: 133 in both years, against 202 and 234 with horse railways. The row keeps the Twelfth Number's figure beside its traffic, and the summary gives the other.

## Gaps

- No row covers 1860 to 1869: neither railway table used goes back before 1870.

## After the check
- 114 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
