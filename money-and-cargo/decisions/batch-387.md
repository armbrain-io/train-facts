# Batch 387: Sweden and Norway since 1980

89 records: 14 yearly accounts, 61 shipments, 14 costs, plus 4 game notes. All figures were read on page images or on the page itself on December 28, 2026.

## Sources and the terms read for each
- Statistics Norway, transport statistics, 1982 and 1994 editions (ssb.no). Licence page https://www.ssb.no/diverse/lisens: CC BY 4.0, commercial use allowed with credit to Statistisk sentralbyrå.
- Trafikanalys (Swedish Transport Analysis), Bantrafik 2010 (trafa.se). Terms page https://www.trafa.se/om-oss/om-webbplatsen/: statistics may be freely copied and passed on if the source is named; photos may not.
- Swedish ordinance 1998:1827 on track charges (riksdagen.se). Terms page https://www.riksdagen.se/sv/dokument-och-lagar/riksdagens-oppna-data/anvandarstod/anvandningsvillkor/: free to use and pass on with credit to Sveriges riksdag.

## Choices
- Norway 1980 to 1982 uses the working results table in thousand kroner. Its receipts include road services. Norway 1984 to 1994 uses the yearly rows of the monthly table in million kroner. The two are not the same basis: the monthly table in the 1982 book prints lower receipts for 1980 to 1982 (1,711, 1,927 and 2,093 million). It is marked "Railway service only", and the gap equals the road receipts. The monthly table jumps from 2,659 million in 1989 to 3,813 million in 1990 without saying why, and its 1994 totals equal the operating account, which covers road services and a travel agency too. Do not read the years as one even series. 1983 was not found.
- Operating cost is "Driftsutgifter i alt" for 1980 to 1982 (without depreciation and interest) and the printed total expenditure for 1984 to 1994. No net result is given because the tables print none.
- The 1994 book disagrees with itself on some income figures for 1990 to 1994. The other figures are kept as extra facts ending in "_conflicting" and named in the summaries.
- The 1994 book marks some 1993 figures with "r" without explaining it on the page. The Swedish table marks some 2009 figures with "k". The marks are kept in the quotes.
- Swedish track charges are dated by the entry-into-force lines of the ordinance and its changes. The stated year is the first year of that text; the ordinance ended July 1, 2004. The charge for the Öresund link is dated 2000 from the change that rewrote section 2.
- Swedish cargo rows cover all rail freight companies, so the railroad field is empty.

## Checks
- Ore in the six two-month periods adds up to the year totals for 1981 and 1994.
- Tons by length of haul add up to the printed total for all 15 cargo rows of 1982.
- Swedish ore: domestic plus cross-border equals the total in all five years.

## Left out
- 1994 cargo table in the Norwegian book: the unit is printed as ton-kilometers, but the total only fits thousands of ton-kilometers, so the unit is in doubt.
- Passenger-kilometers for 1994 in the monthly table (20 398) look like a misprint next to 2 398 in another table; not used.
- SJ, Green Cargo, Vy, Flytoget and Bane NOR: not opened, terms not checked.
- No site refused access.

## Gaps
- No fares, freight rates or railway pay were found in the sources read. Nothing for Norway after 1994, and nothing for Swedish company results.

## Independent check
- Terms reread on December 28, 2026: all three sources allow reuse with credit to the source. Trafikanalys asks not to be named as the source of figures that others have reworked.
- All numbers match the printed pages. Totals of the 1982 cargo table, the 1980 to 1982 working results and the 1993 and 1994 operating account add up.
- The goods receipts table for 1990 to 1993 does not add up to its printed totals: the lines give 1,260,647, 1,229,113, 1,333,014 and 1,162,504 against 1,255,552, 1,129,799, 1,314,019 and 1,215,367. The 1992 gap equals the line for transport on own account.
- Changes are in batch-387-check.csv: summaries, quotes, the cargo name on the Swedish Ore Railway and four added facts.

## After the check
- 89 records kept, none removed; summaries and quotes fixed. `tools/build.py` must not be rerun for this batch from the old data file.
