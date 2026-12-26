# Batch 278: Yugoslavia, Bulgaria, Estonia, Latvia and Lithuania, 1870 to 1970 (passenger fares)

## What was found
- Fares and a few town prices in three old travel guides, all read on page images at archive.org: Baedeker's Russia (title page 1914, item russiawithtehera00baed), Baedeker's Austria including Hungary, Dalmatia and Bosnia (ninth edition, title page 1900, item austriaincludin00firgoog) and the German Baedeker for Constantinople (title page 1905, scan n12, item konstantinopelu00baedgoog).
- The two Google scans carry no "Original from" mark on the pages opened.

## Choices
- None of the guides dates its prices, so the year is empty and the summary gives the title-page year.
- Country is the state named by the book: Russian Empire for the Baltic lines (the summary says which country the town is in now), Bosnia, Croatia and Serbia for their lines, and Dalmatia (Austria) for Spalato to Salona.
- Russian guide: its railway pages say fares in the text are first and second class unless stated, so the class is filled in. The same page says tickets over 2 rubles paid a 10-kopeck Red Cross tax. The Walk to Reval light railway had no first class, so its class is empty.
- The ordinary fares from Wirballen, Reval and Riga were compared with the guide's own zone fare table where a zone could be matched (Reval to St. Petersburg 10.75 and 6.45, for 326 to 350 versts): they agree.
- Austrian and German guides: two or three fares are printed with no class names, so the class is empty and the summary says highest, middle or lowest. Sofia trams do name their class.
- Money: Russian rubles and kopecks; old Austrian florins of 100 kreuzer (the 1900 guide says a new crown existed, but people still counted in florins); francs in Belgrade, which the guide equates with the dinar; "fr." as printed in Sofia, because the page does not name the lev.
- "8 fl. 7" is read as 8 florins 7 kreuzer (8.07), and "8 rb. 5 cop." as 8.05.
- Distances are the guide's own English miles.
- Budapest to Belgrade and Budapest to Fiume are filed under Serbia and Croatia, though part of each trip was in Hungary.
- The build ran through a small wrapper outside the repository. It reads "8 fl. 7" as 8.07, accepts " c." as money, and counts the amount when looking for repeats, because three unnamed fares share a route.

## Left out
- Spalato to Salona, third fare: the last digit (13 or 18 kreuzer) is not clear.
- Sarajevo to Mostar, distance: the printed mileage is not clear in the scan.
- Most seat and sleeping-car extras, and hotel prices printed as ranges.

## Skipped
- None refused a page. The University of Michigan copy of the 1900 Austria guide was not opened, because its terms and origin were not clear.

## Gaps
- Nothing after 1914, no freight rates and no railway pay. No fares wholly inside Serbia, Bulgaria or Lithuania. See leads-278.csv.
- The tables have no totals, so there was nothing to add up.

## Independent check
- Every cited page was opened again, most of them zoomed (scans n150, n380 and n381 of the Russian guide were clear at page view); all amounts, routes and distances matched. Ordinary Russian fares over 300 versts fit the guide's zone table.
- The old florin of 100 kreuzer is printed on scan n16 of the 1900 guide, and page 429 (scan n622) says Bosnia used Austrian money.
- Changes are listed in batch-278-check.csv: wording, two shortened quotes and one game-note id list. No record was removed.

## After the check
- 94 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
