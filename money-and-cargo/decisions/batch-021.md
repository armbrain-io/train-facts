# Batch 021 - Britain, 1870-1889

- Every number was read from page images on the Internet Archive. Six books were used: one on railway economics (1887), one on railway rates by a railway general manager (1886), two scans of one 1889 book by another general manager, one on English railways (1889) and one on Scottish railways (1890). Machine text was used only to find pages.
- The year is left empty where the page does not date the figure. That covers the food, fish, export and local rates (1886 book), the fish, flower, milk and coal passages (1889 book) and the seaside fares and cattle (1890 book). The summaries say so.
- (Changed by batch 328: `rate_kind` is now empty for rates 001 to 022 and 025.) `published` was used for rates that the books state as the companies' charges. One 1889 page calls the railway charges "fixed and published"; the 1886 book does not use the word.
- Fares per mile for the North-Western in 1871 and 1888 were removed at checking: the book calls them assumed averages, so they are not fares anyone was charged.
- National figures cover the United Kingdom, so they include Ireland, except where a row says England and Wales. They are printed in thousands of pounds and kept that way.
- "Last year" and "last spring" in the 1889 book are not turned into a year.
- Raised decimal points are written as ordinary points in values.
- The Irish companies in the fuel and tax tables were left out: they belong to batch 025.

## Totals checked

- Water, fuel, wages and stores for 1885 add up for both companies.
- Maintenance wages add up for 1876 and 1885. The printed 1876 average per mile for the Great Western (£122) does not match its own total and miles (about £127), so the total is used.
- The 1874 to 1884 changes in the tax table match for the companies used. Its last column prints 50 per cent for the Great Northern, which does not fit; that line is not used.
- North-Western 1888: the two receipts add up to the printed total, and expenses plus profit add up to receipts for each part.
- North-Western 1871 passenger receipts by class add up. The Midland's 1885 receipts and passengers add up; one table misprints the third class row as second class.
- United Kingdom 1883 tonnage adds up.
- Two pages differ slightly on distance to York (188 and "about 189" miles). The table's 188 is used.

## Sites skipped and gaps

- No site refused the browser and no human check appeared. HathiTrust was not opened, as instructed.
- The Internet Archive's search inside a book failed for the 1886 rates book, one 1889 scan and the 1889 English railways book, so their later pages were only sampled.
- One page image of the 1900 edition of the English railways book did not load; it was not needed or used.
- Missing: beer, excursion fares, prices of rails and sleepers, insurance, lodging, bread, weekly pay of guards, porters and signalmen, and full accounts of small companies.

## After the check
- 93 records kept, 6 removed (assumed average fares nobody was charged). `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.
