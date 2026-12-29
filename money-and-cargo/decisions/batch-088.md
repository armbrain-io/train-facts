# Batch 088 - Ceylon, Burma, Malaya, Singapore and Hong Kong, 1885 to 1979

## Choices

- Main sources: the Federated Malay States Railways annual report for 1923 (University of Malaya scan), the railway chapter of Twentieth Century Impressions of Ceylon (results for 1905), and the West German statistical office's country reports on Malaysia (1970), Ceylon (1970), Burma (1978) and Hong Kong (1981).
- Where the scans come from: the 1923 report is in the University of Malaya's own repository, KNOVA (record page https://knova.um.edu.my/archives_1920s/278). The Ceylon book's archive.org record names Public.Resource.Org as contributor and sponsor. The German reports are on the joint library of the German statistical offices. No page used has a Google or HathiTrust mark.
- The page fetcher opened the four German reports and read their text. It opened the 1923 report's address but returned only the catalogue details, because the scan has no text it could read. For the Ceylon book it opened the archive.org record and the text search; the single page images were read in the browser. A checker may need the browser for these two.
- Money: Ceylon rupees and cents. The 1923 Malay report prints only "$" and "c.", so the currency is "dollars ($, as printed)", as in batch 060. Malaysian dollars, kyats and Hong Kong dollars are named in the abbreviation lists of the German reports, which the currency facts cite.
- The build tool's money check does not know "K/", "CR" or "cts"; they were added in a wrapper outside the repo. The tool itself is unchanged.
- Ceylon goods rates and fares are printed as in force with no date, so year is empty. Classes with a fraction (46 1/2, 37 1/2, 12 1/2, 5 1/3, 2 2/3) were left out. The section of line is in from_place. rate_kind is empty for these rates because the page does not say published.
- Malay "average receipt per ton" and "average fare" are averages over any distance, not prices.
- Accounts for 1916 to 1921 cover all businesses the Malay railway ran; 1922 and 1923 cover railway working only, because that statement gives freight and passenger income. The two sets must not be read as one series. The all-business figures on page 38 for 1923 are 14,234,939 received and 12,167,331 spent.
- Traffic years: Ceylon runs October to September and Burma April to March; the ending year is used, as printed. Malay and Hong Kong figures are for the printed year.
- Traffic-only rows for the 1960s and 1970s are in the accounts file with money left empty. The Malaysia and Ceylon tables do not print a railway company name, so none is given.
- Burma's 1974 railway traffic covers six months and its 1978 traffic eleven, so neither was used. Malaysia's 1969 goods traffic covers July to December only and was left out.
- Quotes from tables use "..." for columns, rows and dot leaders left out.

## Totals checked

- Ceylon 1905: goods tonnage and receipts add up to the printed totals. Receipts less expenses give Rs. 4,483,753.60. The book prints the profit as 4,483,754 on page 197 and 4,483,753 in another place on the same page; the first is used and the second is kept as a separate fact.
- Malay Railways 1922 and 1923: goods tons, goods receipts, passengers and passenger receipts add up. Every average used was checked by division. The six years of summary results also agree. The twelve monthly goods figures add up to the year's total.
- The locomotive cost items add up to the printed total for both years.
- Net expenditure for 1922 is printed "10,497 687 48" in one place, with a comma missing; the line above it prints 10,497,687 48.
- The 1923 report lists Perak's net profit for 1889 as 37,878.73. Batch 060 has 37,112 for the Larut railway from the 1889 report. Neither was changed; 1889 is not used here.

## Left out or not reached

- Singapore has no rows of its own. The Malaysia railway figures count Singapore's line in.
- No early Burma railway money was found. World Bank papers found by search for Burma, Ceylon and Malaysia had no railway tables.
- The Port Swettenham lines for 1923 were only seen small, so they were not used.
- histsyn.com and hkintexts.histsyn.com carry Kowloon-Canton Railway yearly reports but look like unofficial copies, so they were not opened or cited.
- sunzi.lib.hku.hk now sends every address to the University of Hong Kong repository's front page. The fetcher could not list single reports there, so no Hong Kong figures before 1975 were found.

## Sites skipped

- No site refused the browser or the page fetcher, and no bot check was met.

## After the check
- 111 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 9 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
