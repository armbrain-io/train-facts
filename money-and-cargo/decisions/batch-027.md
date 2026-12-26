# Batch 027 - France, 1830 to 1869

- Main sources, all read on page scans at archive.org: a railway manager's published lectures on running railways (2 volumes, 1868, University of Ottawa copy), the Annuaire statistique de la France 1911 (yearly figures back to 1841), a book on railway policy (1843, University of Michigan copy), an engineering textbook (University of Lausanne copy, prices of March 1860) and a guidebook to the Paris area (listed as 1868).
- Money: French francs and centimes. Nothing was converted. "0 36", "0,08" and "7 80" are written 0.36, 0.08 and 7.80. Quotes keep the printed form.
- Dates: legal ceilings, plaster and wine tariffs, the Hungarian cattle tariff and guidebook fares have no date on the page, so the year is empty.
- Average fares by class (Est and Ouest): the text before the table says 1865, but the table heading is lost in the fold and ends in 6. The year is left empty. The amounts were checked by dividing receipts by distance travelled. The Est figures include the ten per cent tax, the Ouest ones do not.
- Wine tonnage by company: the table prints no unit, so the unit is empty. Gray station's figures on another page are in tonnes.
- Coal prices in Paris are printed for groups of years (1835 to 1840 and so on) and kept that way.
- Branch lines in Alsace and Lorraine: the table does not say "per kilometre". Two tables together show it: adding the yearly track-renewal sum per kilometre (710 francs for the Strasbourg-Barr line) to the first expense figure gives the second one exactly. The checker confirmed this for the three lines used (Lunéville 920, Avricourt 560, Schlestadt 550 francs) and now cites the page with those sums.
- Saint-Étienne and Roanne costs: centimes per tonne moved one kilometre. The unit comes from the paragraph just before the table. The Roanne figures have no year.
- Rates given as a range use the first figure printed; the summary gives the range.
- Old-style digits: 3 and 5 look alike in the 1868 book. Doubtful ones were enlarged or checked by adding up. The machine text reads the lowest pay of ticket clerks as 500; the page shows 300.
- English translations are filled in for each quote by a small wrapper outside the repo, which also adds a few French money signs. Distances are in kilometres.

## Total checks
- Receipts less expenses equal net in every yearly row used. 1852 was left out: the printed net (99,890) does not match (79,890).
- Passenger receipts of 1864 for six companies add up to the printed 183,642,288.50.
- Animals carried in 1863 add up by company and by kind.
- Nord and Paris-Lyon-Méditerranée haulage costs for 1865 add up to the printed totals. So do the 1866 coal costs (29.58) and the Saint-Étienne and Roanne cost tables.
- Net result of the Schlestadt line is printed as a loss of 148; the two figures differ by 148.74. Kept as printed.

## Left out
- Running cost per train-kilometre (six companies, 1858 to 1865; Gard, Strasbourg, Versailles and Saint-Germain lines, about 1841): no cost kind fits a total running cost.
- Paris belt line fares: the class headings look swapped (1st cheaper than 2nd).
- Rail prices of 1830 in an 1834 course: the page does not say in which country.
- Rail chairs, March 1860 (19 francs): no unit printed beside the price.

## Sources skipped
- No site blocked the work. Gallica was not tried. The full-text search of several archive.org books was broken or missing (Seguin 1839, Daru 1843, Minard 1834, Lyon-Marseille memoir 1837), so they were only partly used.

## Gaps
- The 1830s rest on one coal price. No company freight receipts, no fares between far-apart towns, no pay for drivers, firemen or track workers, no water or insurance costs, nothing on mail, and no seasonal figures.

## Changes made by the checker
- Paris-Senlis fares: the class is now empty because the page does not name the classes.
- Minimum pay of station accounting staff: the period is now empty because the page does not print one.
- Full list in batch-027-check.csv.

## After the check
- All 100 records kept; 36 changed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.

## Second check (batch 258)
- All 100 records compared again with the page images. No amount or year changed. Pay outside the railways moved from wages to costs (now COST-027-018 to 028). Details in decisions/batch-258.md.
