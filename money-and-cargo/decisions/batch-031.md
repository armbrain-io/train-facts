# Batch 031 - Germany, 1871-1913

- Sources, all read from scanned pages: Statistisches Jahrbuch für das Deutsche Reich 1893 and 1910 (Mannheim University Library scans), Archiv für Eisenbahnwesen 1897 (archive.org, Google scan) with its yearly reviews of the Prussian, Saxon, Bavarian, Württemberg and Baden lines, and US Bureau of Labor Bulletin 88, May 1910 (FRASER).
- Money: Mark and Pfennig throughout. The 1893 yearbook prints its whole series from 1872 in Mark, although older coins were still in use in 1872. No Thaler or Gulden figure was found. Wages are in US dollars because the US bulletin prints only dollars; it gives no exchange rate on the pages read.
- Rates and passenger fares are all averages: income divided by traffic. They are not tariff or ticket prices. No published tariff was found on an open page.
- Goods classes (A1, B, special tariffs I to III) keep the German class names. The pages read do not say which goods belong in each class.
- Split financial years stay as printed (1895/96). Where the table shortens a year (91/92, 08, 09), the full year is written and the year quote shows the nearest full year above it.
- fiscal_year_end is empty everywhere. Württemberg's report mentions 31 March 1896 only for building costs.
- Large totals stay in thousands or millions of Mark, as the yearbooks print them. Raised small decimals (4,87) are written 4.87.
- Coal, potato and rye flour prices are wholesale yearly averages, not shop prices. They have no railroad.
- Standard-gauge passenger income up to 1879/80 leaves out baggage and dogs; later years include them.
- Monthly Prussian goods totals are shipments with a season, not accounts.
- The Baden accounts include private lines run by the state.
- Goods tonnages leave out loads under 500 kg, as the 1893 yearbook says.
- The shared build script did not know the printed signs for Mark and Pfennig. It was not changed; a scratch wrapper added the two signs.

## Total checks
- Prussia 1895/96: the twelve months add up to 153,148,107 tonnes and 697,206,028 Mark, as printed; staff and materials spending add up; income less spending equals the surplus.
- Germany 1872 to 1891/92: income parts add up to total income in the five years used. Income less spending equals the surplus in every account row that has both.
- 1891 and 1908 cargo rows: inland, sent abroad, received and transit add up to the total for each row used.
- Bavaria 1894: printed 4.19 Pfennig a tonne-kilometre and 5.96 Mark a tonne do not match the printed totals (about 3.93 and 5.62). Those 1894 figures are not used. The 1895 figures match.
- Bavaria 1895: goods income is 80,552,820 Mark on p. 489 and 80,574,233 on p. 491. The first covers standard gauge only; the second is used.
- Saxony 1895: 4.505 Pfennig on p. 66, 4.50 on pp. 68 and 69.
- Eichstätt 1895: passengers and goods add up to 45,766 Mark; the printed total is 46,708. The page does not explain the rest.

## Skipped
- digi.econbiz.de (Cost of Living in German Towns, 1908): refused with a bot check. Not used, and no other copy was used.
- digital.blb-karlsruhe.de (Baden railway statistics 1878-1881, monthly income 1908 and 1911): bot check on the viewer. Not used.
- elibrary.duncker-humblot.com and the Baedeker Northern Germany PDF on archive.org: did not open.
- Railways and their Rates (1905) and The Argument for State Railroad Ownership (1880): a few pages opened, no rows taken.
- 1908 total accounts in the 1910 yearbook: left out because a footnote on the spending figure was not read.

## Gaps
- Nothing for 1910 to 1913, and little for 1909.
- No ticket price between two towns, no published freight tariff, no hours of work, no Mark wages.
- No water, rails, ties, tolls or insurance costs.

## After the check
- All 99 records kept; one 4th class fare digit corrected (1.95 to 1.96). `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the fixes.
