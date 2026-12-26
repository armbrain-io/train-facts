# Batch 016 - Texas, 1836-1889 (without 1861-1865)

## Sources

- The Texas Almanac for 1861 prints official railroad reports for 1859-60. Poor's Manual for 1889 gives yearly tables for 1881-1888. The People's Illustrated Almanac for 1880 lists cotton and cattle carried by each road. The Lone Star Guide, the 1882 state report on Texas and the 1885 Internal Commerce report fill in prices, pay and cattle moves.
- All were read as page scans on archive.org. The Texas Almanac scan was made from a University of Illinois copy.
- Archive.org files Poor's Manual for 1889 under the date 1869. Its pages carry figures for the year to December 31, 1888.

## Sites skipped

- The Portal to Texas History (texashistory.unt.edu) shows an "I'm not a robot" check on every page. It was not worked, and nothing from the site was used. This closes off its Texas Almanacs, newspapers and the 1887-88 Texas agricultural report. No copies of its scans were looked for.
- The 1875 Kansas Pacific cattle trail item on archive.org is a map with no money figures.

## Choices

- Undated prices, wages and freight charges have an empty year. The summary says when the book was printed.
- Where the page prints a range, the amount is the low end and the summary gives the high end.
- Average receipts per ton-mile and per passenger-mile are marked average. They are not posted rates.
- Charter and state limits on rates and fares are legal maximums. They are filed as published and the summary says so.
- "H., T., and B. Railroad Company" is kept as printed. Its report covers eleven months but prints no year.
- The Houston and Texas Central rows for 1860 cover nine months of money and eight months of freight.
- Losses are written with a minus sign. The scan prints them on a line called Deficit.
- The page writes "Stock" for the 1884 Nebraska car loads, so the cargo keeps that word.
- Railroad names follow each page, so one road can appear under more than one form of its name.

## Figures that do not add up, or were left out

- Buffalo Bayou, Brazos and Colorado 1860: passengers, freight and mails add to $131,475, printed total $132,477. Net is printed one dollar lower than receipts less expenses.
- Texas and Pacific 1881: parts add to 3,199,777, printed total 3,201,777, and the printed ton-mile rate (3.36 cents) does not match its own earnings and ton-miles (2.35). 1884: parts add to 100,000 more than the total, and the printed fare average (3.87) does not match (2.87). 1885: the freight figure is unclear in the scan. None of these three years is used.
- International and Great Northern 1881: printed expenses (1,106,369) do not fit the printed net, so the accounts row is left out. The 1881 ton-mile rate (2.02) and the 1882 fare average (3.89) do not match their own figures and are left out. The 1882 passenger earnings and 1883 tons are smudged.
- Galveston, Houston and Henderson 1883: parts add to 438,292, printed total 448,292. Year not used.
- Houston and Texas Central 1888: revenue less expenses is $426,105.35, printed net is $426,103.35. Printed net kept.
- Fort Worth and Denver City 1888: the expense lines read as $100 more than the printed total, and the passenger count is smudged. Both are left out.
- 1878 cotton: the eight roads add to 857,209 bales, printed total 857,109. The cattle list adds up to its printed total of 244,765.
- Texas and Pacific 1883: revenue less expenses is $1,648,010, printed net is $1,648,007. Printed net kept.
- 1884 Nebraska car loads: the four printed totals add to 395, the grand total says 396. One row (Cisco) is unclear and left out.

## Gaps

- Nothing was found for 1836-1858. No railroad crew wages, class-by-class fares or tariffs by cargo were found on open pages. The years 1866-1877 have only undated rows or none.

## After the check
- All 100 records kept. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
- The Portal to Texas History showed a robot check, so nothing from it was used.

## Second recheck (batch 315)
- 100 records compared with the page images and kept. No amount changed. Six non-railway pay rows moved from wages to costs (`COST-016-016` to `COST-016-021`). The old `WAGE-016-002` to `WAGE-016-007` IDs are retired.
- The railroad president's addresses carry the dates January 26 and 28, 1889 on the cover, so the coal price and the three-cent fare limit are now dated 1889 and the fuel bill ("last year") 1888.
