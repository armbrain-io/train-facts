# Batch 558 decisions: New Zealand and South Australia, 1856 to 1876

## Sources

- Statistical Sketch of South Australia, Adelaide, 1876 (statisticalsket01bootgoog), printed pages 53 to 55, 58 to 64. Pages 30 and 31 were read but give no rows.
- The Official Handbook of New Zealand, second edition, London, 1875 (officialhandboo00vogegoog), printed tables between pages 69 and 73.
- Both are Google scans on archive.org marked NOT_IN_COPYRIGHT, with no licence limits and no "Original from" line on the pages read. This was read in each item's archive.org metadata record, which feeds the details page; the details page itself was not opened.
- All numbers were read on the page images on January 1, 2027.

## Choices

- Country is "Australia" for South Australia, as in earlier batches. The colony is named in the summary or the railroad name.
- "Government railways (South Australia)" is a descriptive name. The book says "Government railways" and "Government lines".
- Railway fare, freight charges, rent, lodging and Adelaide prices: the pages print no date, so the year is empty. The book's title page says 1876.
- Adelaide wages: 1876, because page 58 says the list comes from a newspaper of 29 January 1876.
- New Zealand prices: 1873, printed in the table title.
- New Zealand wages: the year in the table title is cut off in the scan, so it is empty. Another copy may show it (leads-558.csv).
- Town and farm pay is in costs as "everyday price". No railway pay was found. The iron-trade engine-drivers are not said to be railway drivers.
- Amounts from £ s. d. columns keep the printed form, such as 1 12 0. Where the page prints a ditto mark for "to", the amount says "to".
- Passenger charge is called an average in the book. The goods charges are not labelled, so rate_kind is empty.
- Canterbury tea for 1873 is left out because batch 160 has a tea price for that province and year from another table in the same handbook.

## Checks and mismatches

- 1874: receipts less expenditure equals the printed balance of £8,196. Glenelg line: £25,911 less £13,870 equals the printed £12,041.
- 1875: the book prints 386,117 both as passengers and as train miles. Kept, with a note in the row.
- Page 30 lists £183,095 from "Railways and Tramways" and page 31 £177,456 spent. The pages read do not name the year, and the receipts differ from the £166,710 on page 54, so no row was made.

## Left out

- Westland wages: the heading carries a mark whose note was not found.
- Retail bread, flour and sugar in Adelaide, and the New Zealand meat, bread and salt rows: small fractions are hard to read.
- Wage columns for Wellington, Hawke's Bay and Marlborough: not zoomed.

## Gaps

- No new New Zealand rows for the 1860s, and no New Zealand railway accounts, fares or freight rates.
- Nothing new for Victoria, New South Wales, Queensland, Tasmania or Western Australia.

## Skipped

- Victorian Year-Books on archive.org: not opened, because the uploads may copy a site that is off limits.
- archive.org's search inside a book returned an error, so pages were found from contents lists and page numbers.
- One archive.org lookup hit the fetch service's own limit. No site refused access.

## After the check
- 128 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
