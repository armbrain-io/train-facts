# Batch 616 decisions: South Africa, railway fares, goods rates and prices, 1886 and 1893

## Sources

- Illustrated Official Handbook of the Cape and South Africa, 1893 (archive.org illustratedoffic00nobliala): title page n12, Natal Government Railways notice n678 (signed "Natal, 1893"), Cape Government Railways notice n679 (dated 27 February 1893). Details page: "NOT_IN_COPYRIGHT", no HathiTrust mark. Batch 058 used other pages of this book (n271, n433, n554, n587).
- Official Handbook of the Cape of Good Hope, 1886 (archive.org b24748651, Royal College of Physicians, London): title page n8, index n15, dock dues n172, household prices n222 (n223 read for the end of the passage), mine pay n265. Details page: Creative Commons Public Domain Mark. A second scan was used because the 1893 pages hold no pay or household prices.
- Every figure was read on the page image. WebFetch was used only to find pages and read the details pages.

## Choices

- The 70s. a ton list is entered as one row per named cargo, with both stations in one field because the notice gives one rate for both. That sentence does not name the starting station or call the rate published, so from_place and rate_kind are empty. Only the 75s. rate is called average by the page.
- The word "or" between "cases" and "tied" in the galvanized iron entry has a line through it on this copy, so the quote skips it.
- Coach fares from Charlestown are kept as two rows with no railroad: they are road coaches printed in the railway's own fare table.
- The 1886 prices, pay and dock dues carry no date on their pages, so year is empty and each summary gives the title-page year.
- Domestic servants' and mine workers' pay is in costs as "everyday price" because these are not railway jobs. The source's racial terms appear only inside quotes.
- Dock dues are entered as tolls, for the Table Bay docks.

## Totals

- Rail plus coach fares from Durban to Johannesburg add up to the printed totals in all three classes (£7 12 6, £6 11 8, £5 10 10). The totals were not entered as rows.

## Skipped and gaps

- The Colony of Natal handbook of 1895 (colonyofnataloff00ingr, already used by batch 385): its page 48 points to tables of fares, but a text search of the scan found none.
- No Transvaal or Orange Free State railway fares or rates were found beyond the Natal line's Harrismith figures. No railway staff pay was found.

## After the check
- 99 records kept, none removed; 20 summaries corrected. `tools/build.py` must not be rerun for this batch from the old data file.
