# Batch 057 - Brazil and the rest of Latin America, 1837 to today (not Mexico or Argentina)

- Main sources: the D. Pedro II Railway report for 1887 (Brazil), the Chilean State Railways rate books printed in 1910, "The Railways of South and Central America" (1914 manual), "Railways of South America, Part III: Chile" (US Commerce Department, 1930), a Panama Railroad handbook dated 1867 by its library, the Cuba Railroad 1910 time table, the Brazilian transport regulator's (ANTT) report on 2024 rates, and one newspaper article on Vale's passenger fares.
- All archive.org scans used name a holding library as contributor (Rio de Janeiro Finance Ministry, Illinois, Boston, California, Library of Congress).
- Money: old Brazilian sums are printed contos:milréis$réis and kept that way (15$500 is 15 milréis 500 réis; $159 is 159 réis). Chile is in pesos, except the 1927 wages and wartime coal, which an American report prints with "$"; those are read as US dollars because it writes "pesos" for local money. The 1914 manual prints pounds and dollars at $5 to the pound; pounds are used.
- The Cuba Railroad fares, hotel and sleeper prices are printed with "$" and no country, so the currency says so. Its cab fares do say: Spanish silver in Camagüey, United States money in Santiago.
- Panama, Costa Rica and Guatemala figures come from the handbook. They are undated, so year is empty, except where the page gives a year.
- The Chilean rates are the starting rate "a" in a formula. The charge per kilometer falls with distance and is half of "a" at 1,000 kilometers.
- 1910 is used as the year of the Chilean rates and Cuban fares because the rate books and time table print it on their own covers.
- The Costa Rica wages page has no country name of its own. The page before (printed page 241) is headed "Costa Rica" and its customs table runs on to it.
- The D. Pedro II report pages do not print "Brazil"; the country facts quote the title page (Rio de Janeiro, national press).
- The Panama Railroad was in New Granada (Colombia) at the time. Its rows are filed under Panama.
- The Chilean freight rates are for full carloads, before a surcharge of up to 20 percent tied to the exchange rate. The summaries say so.
- D. Pedro II accounts before 1877 leave out property income and central administration costs (note under the table), so they do not compare exactly with later years.
- The percent column of the D. Pedro II accounts table does not fit its own figures in many rows, so it is not used.
- 2024 average rates are above the third quartile in some rows. That is how the report prints them.

## Totals checked

- D. Pedro II: gross less running cost equals the printed net for 1858, 1865, 1877, 1881, 1886 and 1887. The 1886 passenger classes add up.
- D. Pedro II, 1887: the total number of passengers was hard to read and did not match the sum of its parts (4,537,252), so it was left out.
- D. Pedro II, 1887: page 4 says coffee fell by 53,385 tons, but the table on page 32 gives a fall of about 51,386 tons. The table is used.
- D. Pedro II: some years between 1870 and 1880 have digits too faint to read or did not check, so they were not used.
- Arica-La Paz: receipts less expenses match the printed result for 1918, 1921 and 1924, and are one peso off in 1927. The printed gains for 1925 and 1926 do not match, so those years were left out.
- Panama Railroad 1857: the parts add up to the printed $1,305,819.60.
- 1914 manual: gross less expenses equals net for all nine companies. Antofagasta (£1,663,836 and 1,663,935, the second misprinted with a dollar sign) and Cuban Central (£617,603 and £617,605) each print two gross figures; the income account is used and the other is in the summary.

## Sites and sources skipped

- archive.org item railways-of-south-america-part-ii: a private upload of a Google Books scan ("Digitized by Google" on each page). Three pages were opened before this was seen. Nothing from it is used.
- hathitrust.org: refused the fetch. "Railways of Central America and the West Indies" (1925) is there, so it was not read, and no copy was looked for.
- Other archive.org items with "goog" in the name were not opened, for the same reason as Part II.
- openknowledge.worldbank.org: not opened (bot trap, as briefed).

## Gaps

- Nothing between 1928 and 2023.
- No rows for Ecuador, Honduras or Nicaragua. No banana cargo. Uruguay, Colombia and El Salvador have one accounts row each.
- No railroad pay by job except the Arica-La Paz line, and no fares for Brazil before 2025.

## After the check
- All 99 records kept. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 4 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
