# Batch 022 - Britain, 1890-1913

- Every number was read from page images. Sources: the Board of Trade Railway Returns for 1899 and 1912, two volumes of the Abstract of Labour Statistics, a book on railway rates (1905), a book on British railways (1904) and a pamphlet on the Scottish strike of 1891. Machine text and page summaries were used only to find pages.
- The 1905 and 1904 books give no year for most rates and fares, so the year is left empty and the summary says so. The Furness ticket scale is dated 1897 by the page before it.
- Rates are marked published where the book gives them as the companies' charges. The fish parcel charge is an average.
- Meat, fruit and broccoli rates leave the railway empty where the page does not name one.
- Amounts printed in columns keep the printed form, so "25 0" means 25s 0d.
- 1891 pay by job is printed as pay bands. The band holding the most men is given exactly as printed, with the head count in the summary. These are not averages.
- Average weekly earnings with unclear fractions of a penny were not used.
- "Locomotive power" cost has no kind: it also covers wages and repairs, so fuel would mislead. The book names dear coal as the chief cause of its rise.
- Broccoli seasons run over two years; the year field holds the ending year and the season field the printed pair.
- Accounts are for calendar years. No financial year end is filled in. Figures printed in a separate footnote (house rents and the like) are mentioned but not added.

## Totals checked

- For every account: receipts less expenses equals the printed net result, and where both are given, passengers by class add up to the printed total and passenger, goods and other receipts add up to total receipts.
- Exceptions: the 1912 Midland, North Staffordshire and North Sunderland rows were checked only for receipts less expenses. Their traffic pages were not read closely enough to use.
- Maryport and Carlisle 1912: the total miles look like 43 or 48 in the scan. The two parts, 29 and 14, add to 43, which is used. The checker zoomed in and could not settle the digit either; the summary now says so.
- 1891 pay bands add up to the printed number of men for all eight jobs.

## Sites skipped and gaps

- www.dippam.ac.uk refused the browser (403) on the page for the Sixteenth Abstract of Labour Statistics. It was dropped, and no copy of that volume was opened. The abstracts used here are other volumes, scanned by Google from the University of Michigan.
- The 1899 Railway Returns come from the Internet Archive, where the item record names the University of Southampton as contributor and shows a Southampton library upload address, so they are taken from the library's own upload. The page images themselves print "digitised by the University of Southampton Library Digitisation Unit". It was opened before the refusal above. The refusing site covers the same kind of parliamentary papers, so a checker may want to look at this choice.
- HathiTrust was not opened. No human check appeared.
- The Internet Archive's search inside a book failed for the 1905 rates book and for the long Railway Returns volume.
- Wages in a union history were demands, not pay received, so they were left out.
- Missing: milk, flowers, race horses, theatre scenery, newspapers, rails and sleepers, insurance, lodging, the price of locomotive coal per ton, pay after 1904, and company accounts for the early 1890s.

## After the check
- All 100 records kept; 48 changed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.
