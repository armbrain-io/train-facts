# Batch 038 - Netherlands, 1839 to today

- Main sources: the official yearbook Jaarcijfers for 1896 (home territory volume, scans of the Bavarian State Library), a German book on railway results in 1842, a Baedeker guide, Economisch-Statistische Berichten of 17 August 1955, ProRail's price list for 2024, the NS collective labour agreement for 2024-2025 and the statistics office's online table of goods by rail for 2022.
- Money: guilders and cents up to the 1950s, euros for 2022-2024. Yearbook accounts are in thousands of guilders, the 1950s accounts in millions.
- The yearbook prints small raised digits for tenths of a cent (0,02⁸). They are written as 0.028. The four company averages for 1896 were checked against income divided by traffic and agree.
- Company rows for 1896 carry no year of their own. They add up to the line marked 1896, so that year is used and its quote is that line.
- The yearbook sorts goods by kind of service (wagon loads, piece goods, fast goods, livestock), not by product. Shipments by product were found only for 2022.
- The guide's fares have no date, so year is empty. The title page says fifth edition, 1878. The guide prints three fares without naming the classes.
- The 1842 book is German. It writes "fl." and does not say which florin it means; the currency is recorded as "fl.". The surplus on its next page is left out because the start of that sentence is missing on the scan.
- Coal at Amsterdam is an army contract price. Its unit is empty because the fold of the book hides part of the weight.
- NS pay is listed by pay scale; the table names no jobs. The first source was a sheet marked "NS Intern"; the check replaced it with the agreement NS publishes itself. For scale 63 that agreement prints a starting amount (5,407.92) that does not fit its own table per contract hour, so the end amount is used.
- The goods names for 2022 are cut short on the page and copied that way. The figures are marked provisional.
- tools/build.py: two money marks added to its list ("× f" and "f 0,"), because the yearbook prints guilders as a plain f.

## Totals checked

- Goods by kind for the State Railways in 1896 add up. Holland Railway 1896 adds to 2,690 against 2,689 printed (rounding).
- Income per company in 1896 adds to the printed totals within 1.
- Holland Railway 1896: printed surplus 3,397, but income less spending is 3,261. The printed figure is kept and the difference is in the summary.
- Holland Railway 1896: page 188 gives passengers 7,585 and goods 5,363; page 187 gives 7,606 and 5,749. The first pair is used. The second goods figure seems to include baggage and livestock (5,744 when added); the second passenger figure is kept as a conflicting fact.
- State Railways 1894: printed surplus 1,662, but income less spending is 1,667. Not recorded.
- All lines 1887: the goods columns add to 7,367, but 6,367 is printed. Not recorded.
- Netherlands Central Railway 1896: the cost columns add to 529 of 775; the table does not explain the rest.
- NS 1950-1954: all five rows add up.
- Goods by rail 2022: the 20 groups add to 44,468 against 44,469 printed (rounding).

## Sites

- historisch.cbs.nl refused the browser (403). Skipped.
- The Bavarian library viewer showed an automatic "not a bot" page that cleared by itself; nothing was done to it.
- One statistics office PDF only downloads and could not be read on screen.

## Gaps

- Nothing for the 1850s and 1860s, 1900s to 1940s, or 1960s to 2010s.
- No fares by class with a date, no published freight rates, no railway pay before 2024, no named jobs, no seasonal figures.
- Delpher was not searched.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
