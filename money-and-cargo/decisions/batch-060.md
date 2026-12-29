# Batch 060 - Rest of Asia, 1856 to today

- Main sources: the Railway Bureau of Chosen report for the year ending March 31, 1914, the Annuaire statistique de l'Indochine 1930-1931, the Yearbook of the Netherlands East Indies 1920, the British annual reports on the Protected Malay States for 1889 and the Federated Malay States for 1935, the Federated Malay States Railways travel pamphlet (catalogued 1914), The Book of Ceylon (catalogued 1908), the Imperial Gazetteer volume on Burma (catalogued 1908), the Royal State Railways guide to Bangkok (1927), the US handbook on Turkey (1926), the American Chamber of Commerce Journal of Manila (September 1933 and December 1938), and the Turkish transport ministry's report on 2024 passenger service.
- Where the archive.org scans come from: Ceylon (University of California), the Malay pamphlet (Cornell), Turkey (Google Books, University of Illinois), the 1935 report (Google Books, Stanford) and the 1889 paper (Google Books, University of California) say so in the archive's record. The Indochina yearbook's name (pbc.gda.pl) points to a Polish digital library, and the Burma and Netherlands East Indies books to the Digital Library of India, but the records say no more. The Chosen report is a private upload that names no source; no HathiTrust or other website mark is on any page opened by the researcher or the checker. The Bangkok guide is a private upload whose record says the file came from the Sukhothai Thammathirat Open University repository in Thailand.
- Split financial year: the ending year is used, so the Korean year April 1913 to March 1914 is 1914.
- Undated prices: Ceylon, the Malay pamphlet, the 1927 Bangkok guide and the Burma wages carry no date on the page, so year is empty. The Perak road charges are headed Enactment No. I of 1900; this is in the summaries.
- Korean freight rates are printed in "mo". The table's own figures (freight divided by ton-miles) show a mo there is a ten-thousandth of a yen; this was checked for every rate row used. Only full-rate ("ordinary") consignments are used, because small digits in the reduced-rate columns are hard to read.
- Indochina: amounts are kept in thousands of piastres as printed. "Receipts per passenger" and "receipts per tonne" are averages, not ticket prices or rates. The parts of the 1929 and 1930 receipts and expenses add up to the printed totals, and so does the cargo column for the Haiphong-Yunnanfou line.
- Netherlands East Indies: receipts less expenses equal the printed net figure in all three years.
- Federated Malay States 1935: passenger, goods, road motor and other receipts add up to the printed total. The dollar is not named on those pages, so the currency is "dollars ($, as printed)".
- Philippines 1932: the cargo columns for 1932 and 1931 add up to the printed totals. The printed fall in revenue (1,377,717.31) is 10 centavos more than the two revenue figures give.
- Turkey 2024: the report prints two different averages for cost per train-kilometre (353.61 and 319.34 lira). 353.61 is the plain average of the three kinds of train. Both are in the summaries; the rows use the figures by kind of train. The web address checked in December 2026.
- Burma prices are printed as seers for one rupee, so the amount is 1 rupee and the quantity is in per_unit. Prices with fractions were left out because the small fractions were not sure.
- Skipped, HathiTrust: the Manila Railroad annual report for 1913 on archive.org carries the "Original from Northwestern University" mark of a HathiTrust copy, so it was not used. The Chosen annual report on reforms and progress 1916-17 looked like the same kind of upload and was not opened.
- Skipped, blocked or not loading: the Thai statistics office (nso.go.th) shows a check for bots, left alone; the Sri Lanka railway site (railway.gov.lk) and statistics office (statistics.gov.lk) did not load in the browser, so no figure from them is used.
- The money check in the shared build tool does not know the peso sign or "TL"; both were added for this run in a wrapper kept outside the repo, as batch 059 did. The tool itself is unchanged.
- Gaps: no rows for Persia/Iran; nothing between 1938 and 2024; nothing before 1889; Burma has no railway freight; Siam has fares only; no opium, rubber or tin tonnage. See the leads file.
- Independent check: all 100 records were compared with the pages; none removed. Changes are listed in batch-060-check.csv.

## After the check
- All 100 records kept; the checker changed 12 records, source labels and game notes. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.

## Korea year names (added later)
- The 23 rows from the 1913 report were relabelled from 1914 to 1913, the name the report gives that year (ended March 31, 1914). Every Korea row in the dataset now uses the report's own year name.

## Moved to batch 401 (28 December 2026)
- 4 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
