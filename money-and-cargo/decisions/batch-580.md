# Batch 580 - Trinidad, British Guiana, Barbados, Costa Rica and Panama, 1860 to 1920 (Panama only)

## Source used (page images read in the browser on archive.org)
- US House of Representatives subcommittee testimony on the Panama Railroad Company, 1905 (item reportsubcommit00commgoog): printed pages 3, 6, 7, 8, 24, 25 and 28. Page 28 (spending on new works) gave no rows.
- Its details page says "NOT_IN_COPYRIGHT", names no licence, and says the book was scanned by Google from the New York Public Library. It does not mention HathiTrust or "Original from".

## Choices
- Earlier batches hold no Panama Railroad accounts for 1896 to 1904 and no 1905 pay list, so these rows are new.
- Pay is printed in "$" only. The pages do not say whether it is US or local money, so the currency is "$ (as printed)".
- Most pay rows are for the company's New York office, New York pier and steamers; each summary says so. The country field is Panama because the railway ran there.
- Repeated job titles carry their department or entry number so that they stay apart. Two posts printed without a department name have that field empty.
- The pier lines do not repeat a pay period. They sit in the column headed "Per annum", and the head watchman's "$3 per day" beside 1,080.00 fits a yearly figure.
- Left out as unclear: pay of the secretary to the general superintendent (3,300 or 3,800), and the first of two stenographers in the secretary's office (blotted digit). The last digit of 1896 net earnings is cut at the page edge, so that field is empty.
- Gross earnings less expenses equals net earnings in every year from 1897 to 1904. The 1904 row covers eleven months.

## Gaps and sources not used
- Trinidad, British Guiana, Barbados and Costa Rica got no new rows. No fares, freight rates, prices or cargo were found on the pages read.
- Hand-book of British Guiana (1893), British Guiana and its resources (1895), Industrial Trinidad (1903) and Costa Rica and her future (1889) were only checked through machine summaries of part of their text. Those showed no railway fares, rates or earnings; see leads-580.csv for what they may hold.
- archive.org's search inside the books gave errors.
- Otis's Panama Railroad guide (1861 and 1862 Google scans) was skipped because other editions of it are already used in earlier batches.

## After the check
- 91 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
