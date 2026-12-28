# Batch 393 decisions

- Asked for: thin decades of Central America and the Caribbean. Found: only Panama, 1923 to 1939. This falls well short of the target of about 80 records. Cuba, Jamaica, Trinidad, Guatemala, Honduras, El Salvador, Nicaragua, the Dominican Republic, Puerto Rico, and Panama after 1939 have no new rows here.
- Sources: annual reports of the Governor of the Panama Canal for the fiscal years ended June 30, 1930, 1933, 1936 and 1939. They are US government works, scanned by the University of Florida library and hosted on archive.org. The pages opened carry no Google or HathiTrust mark and the item records list no licence limit.
- Only the 1930 title page was opened. The other years are fixed by the text of each report ("fiscal year 1933", "fiscal year 1936", "fiscal year 1939") and by the archive.org item names.
- Years are fiscal years, named by the ending year. fiscal_year_end is filled only for 1930, where the title page prints it.
- Money: the pages print "$" and no fuller name, so the currency is "$ (as printed)".
- Accounts cover the railroad line only, as the reports say. The 1939 report prints no operating expenses or result for the railroad, so those fields are empty for 1937 to 1939.
- Freight is "commercial freight" in the 1930 report and "revenue freight" in the later ones; the pages do not say whether the two mean the same thing. No freight tonnage was found on the pages read for 1928, 1931, 1934 and 1937.
- Totals checked: revenue minus expenses agrees with the printed result for all nine years that have both. First plus second class agrees with the printed passenger total for every year except 1931, where the parts add to 494,286 and the page prints 494,246.
- The 1934 column contradicts itself: the printed revenue and expense per mile of road do not fit the printed totals over 47.61 miles. The other eight years fit. The totals are kept and the summary says so.
- Average pay of alien ("silver") employees covers the canal and the railroad together, all jobs, so it is in costs as an everyday price, not in wages. The hourly average printed for November 1, 1925 (.2835) is far above the years around it and may be a misprint; it has no row.
- Hourly averages printed without a leading zero (".2323") are stored as 0.2323. These rows use the script's _words switch for that reason only; the digits were compared with the printed row.
- The maximum pay for silver workers ($80 a month or 40 cents an hour) is a limit, so it has no row. Revenue per train-mile is not a freight rate or a fare, so it has no row.
- Links use page/nNN_w600.jpg because the w1000 version broke off while loading. Every stored link was opened in the browser and showed the right page.

## Skipped
- govinfo.gov: two Panama Canal Company documents (one of them the 1970 annual report) sent the browser to a "Page Not Found" error page. Not opened by any other route; the rest of the site was left alone.
- Colonial Office reports on archive.org: Jamaica 1946 and Trinidad 1948 and 1954 are described as Google Books scans of US university copies. Not opened, because of the rule on such marks. Jamaica 1948: the word search broke off and no page was opened.
- Word search inside archive.org books broke off, so pages were found by hand from the contents pages.
- Governor's report 1919, page 178: broke off while loading twice; not used. Reports for 1927 and 1950: only front pages were opened, no railroad table found yet.

## Independent check
- Every cited page was reopened from its stored link and every figure compared; no amount changed. The four archive.org item records show no rights or licence field and no Google or HathiTrust mark.
- Pay rows now quote the line that names both the Panama Canal and the Panama Railroad Co., and carry the report's warning that these are average rates, not earnings. Changes are listed in batch-393-check.csv.

## After the check
- 38 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
