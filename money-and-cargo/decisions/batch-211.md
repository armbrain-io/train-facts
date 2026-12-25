# Batch 211: Sweden, 1856 to 1937

## Choices
- Money is kept as printed: kr., kronor or öre. The yearbooks print kr. or kronor for years as early as 1856; no riksdaler amount was seen, and nothing was converted.
- Five-year periods (1881/85 and so on) are yearly averages printed by the yearbook, not worked out here.
- State railway expenses for 1914 to 1916 include money set aside for renewals and pensions, as the source counts them. Table 133 (1881 to 1937) counts renewals, taxes and various balances as expenses. For the 12 private lines the surplus is before renewals, taxes and interest, so it must not be compared with the other net figures.
- Table 133 notes say a law on bookkeeping in force from 1 January 1931 makes private railway figures not fully comparable with earlier years. The summaries say so.
- The rows for 1856, 1860, 1870 and 1880 are income, journeys and tons per day and kilometer of line, as the yearbook prints them. They are not yearly totals.
- Passengers are left empty for 1914 to 1916 because the page gives two class groups and no total.
- Göteborg to Falun freight is dated "1881 and 1886" because the text names both rate books. The coal sentence beside it has no year, so its year is empty.
- Pay of 1907 is starting pay, with the end of the scale in extras, and has housing and clothing allowances counted in. So it is not like for like with the 1900 scale in batch 148. The table prints only "Kr."; "per year" is quoted from printed page 418 of the same chapter, as in batch 148.
- The two parts of the Bergslagernas company history on ekeving.se have no title page. The country and railway quotes come from the staff chapter, for the goods rates too.
- The 1906 state railway book does not print the word Sweden on the pages read; the country quote is the title page with Stockholm.
- In two-page tables the row names are on the left page and the numbers on the right page. Both pages are cited.
- build.py does not know the word "kronor", so the batch was built with a small wrapper that adds it (as batch 055 did). The checks are unchanged.

## Total check
- State railways 1914 to 1916: income less expenses equals net income; goods tons add up to the printed totals in all three years, and goods income in all three.
- State goods tons in 1936 and 1937 add up to the printed totals.
- Table 133: income less expenses equals net income in every row used except 1937 for private lines. There the gap is 1,456,708 kronor (standard gauge) and 291,188 kronor (narrow gauge). The same gap is in the printed total for all railways. All figures are kept as printed and the summaries say so.
- Private lines 1937: Stockholm-Västerås-Bergslagens, Gävle-Dala and Hälsingborg-Hässleholm differ by 1 (thousand kr.), the others agree.

## Not done
- No fares were found in the pages read.
- Nothing after 1937: the yearbooks of the 1940s were not opened.
- PDF pages 1, 200 and 230 (yearbook 1918), 1 (yearbook 1939), 8 (goods chapter) and 12 (staff chapter) were opened by a direct page link with a reload mark (?n=...) added. The other cited PDF pages were reached by turning pages in the same files or, for staff chapter pages 8 to 10, taken from batch 148 without opening them again.

## Sites skipped
- None refused or blocked. HathiTrust was not opened.

## Independent check
- Every stored page link was loaded exactly as stored, including staff chapter pages 8 to 10, and each landed on the right page. Changes are in batch-211-check.csv.

## After the check
- 105 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
