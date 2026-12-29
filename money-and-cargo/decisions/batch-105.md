# Batch 105 - Germany and the Netherlands, best unused leads

- Sources, all read from page images: German statistical yearbooks for 1914, 1933, 1935, 1962 and 1964 (Mannheim University Library, one PDF per page), the NS annual report 2024 and the journal Economisch-Statistische Berichten of 12 July 1916. The title page of each yearbook was opened. The page fetcher opened at least one page of every volume, the NS report and the journal's issue page. It was not run on every cited page: title pages, 1914 pages 90 and 129-132, 1962 page 509, 1964 page 350 and the journal's scan file were opened in the browser only.
- Money: Mark and Pfennig (1903-1914), Reichsmark and Reichspfennig (1925-1932), Deutsche Mark and Pfennig (1950-1962), Dutch guilders (1915), euros (2015-2024). Nothing was converted.
- The printed signs for Mark, Reichsmark and Reichspfennig are written ℳ, RM and Rpf in quotes. A scratch wrapper added the money marks Rpf, RM, DM, Pf and ℳ to the build script. The script was not changed.
- The 1914 yearbook shortens years after 1908 to two digits. The wrapper accepts 1910, 1911 and 1912 only with the quote of that printed year column. No other check was switched off.
- 1912 rates per tonne-kilometre are income divided by traffic, marked average. All other rates are tariff rates, marked published. The 1950 and 1961 town-to-town charges are yearly averages of the tariff; the summaries say so.
- The tariff tables do not name the railway, so the railroad field says "German railways, general tariff" or "railways in West Germany".
- Reichsbahn pay: the note reads "plus local-pay and social allowances". The page does not make clear whether the printed figures already hold them, so the summary quotes the note.
- Day labourers' pay in 1914 and shop prices have no railroad.
- 1961 shop prices are on page 509 and the names of the goods on the facing page 508, joined by line number.
- Lignite prices are maximum wholesale prices at the mine, not railway purchases.
- NS figures are for the whole group as printed in the ten-year table, which the report does not adjust. Operating cost is the line Bedrijfslasten. PDF page = printed page plus 1.
- 1915 Dutch income is one round figure for the two big companies together. The 1939 and 1956 issues of the same journal were already used in batch 081.

## For the checker
- Read at whole-page size, not zoomed: 1912 passengers (1914 yearbook p. 131), narrow-gauge passengers and tonnes (p. 132), shop prices for bread, potatoes and coffee (1962 yearbook pp. 508-509), iron ore and hard coal in 1962 (1964 yearbook p. 352; their columns add up).
- The notes under the 1933 lignite table (p. 263) run on below the part that was read. The columns used carry no note mark.

## Totals checked
- Standard gauge 1910-1912, narrow gauge 1910 and 1912, Bundesbahn 1960-1961: income less spending equals the surplus.
- Lines not owned by the federation: income parts add up in all three years. In 1960 income less spending is 0.2 million, but +0.3 is printed. Printed figure kept, said in the summary.
- 1912 averages: income divided by tonne-kilometres gives every printed figure.
- NS: operating results add up, except 2023 (-539 against -540 printed). The table gives the 2023 result as -379, page 95 gives -380. Both are in the summary.
- Goods 1962: the nine columns of each row used add up to its total within 0.4 thousand tonnes.

## Skipped
- archive.org bub_gb_StFRAAAAcAAJ (Prussian railways, 1840s): a Google Books item already used by batch 030; not opened.
- Jaarcijfers on digitale-sammlungen and deutsche-digitale-bibliothek, East German yearbook 1978 p. 193 (definitions only) and German yearbook 1921 p. 300 (miners, not railway staff): not used.
- No site refused the page fetcher or the browser, and no bot check was met.

## Gaps
- Nothing for the 1840s to 1890s, the 1940s, or West German railway pay. Dutch rows are few and have no wages or freight rates.

## After the check
- 108 records kept, none removed. The lignite notes have since been read to the end. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 4 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
