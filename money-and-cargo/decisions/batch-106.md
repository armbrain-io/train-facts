# Batch 106 - Spain and Portugal, 1909 to 1944

66 records: 26 wages, 20 costs, 20 accounts, plus 5 game notes. No rates, fares or shipments. All figures were read on page images.

## Sources used
- INE statistical yearbooks (scans on ine.es): 1916 (p. 234 and 414), 1930 (pay p. 547-549, food prices), 1944-1945 (railway receipts, p. 788).
- Gazeta dos Caminhos de Ferro no. 745, first issue of 1919, p. 13 (scan on cp.pt).

## Choices
- Money: pesetas in Spain, escudos in Portugal. Escudo amounts keep the printed form with $.
- Madrid pay 1929: the pay columns print no money sign. Pesetas is taken from the notes column of the same table, and every summary says so. The table names no company, so railroad is empty. "_words" is set on these rows because the hours are printed as words ("Ocho", "Idem", "Según servicio"); the quote for "Idem" is the nearest row above that prints the word.
- Food prices by half-year (1909-1930) print no money word, so currency is empty. Only April to September rows were used, so that each has one year.
- The 1939-1944 table has a separate column for fast goods; freight revenue is slow goods only, as in batch 035. Renfe's receipts are called "netos" and are not comparable with the gross ones.
- The Gazeta receipts run from 1 January to a printed day, not a full year. Each summary gives the day. fiscal_year_end is empty.
- Farm and dock pay is there as a yardstick, not as railway pay.
- The country quote is the statistics office's own page about the yearbooks, because the table pages do not name Spain.

## Checks and mismatches
- The parts add up to the total in all six rows of 1939-1944.
- Madrid pay: day pay divided by eight gives the printed hourly pay in the rows used that print both, within the printed cents.
- Coal, charcoal and wheat: the printed percentage rises follow from the first and last months. Food prices: the printed indexes follow from the 1909-1914 averages.
- Gazeta: the printed difference equals 1918 less 1917 for the seven lines used. It does not for Companhia Nacional, Madrid-Caceres-Portugal and Lorca a Baza, so they are left out.
- Gazeta: the averages per kilometer of Sul e Sueste do not follow from its totals and length; not used. The closing day of Porto a Povoa is printed as "31 Setembro". The 1918 average of Norte is printed as 49.001; the total and length give about 49.011.

## Not used or not reached
- Yearbook 1972 railway tables: the numbers tried (183649, 183654) opened other chapters. Yearbook 1980 and the 1858-1867 yearbooks: the menus did not give the table numbers. All in leads-106.csv.
- 1944-1945 wages and living costs opened (162160, 162165, 162167) are index numbers only.
- 162155 (wholesale prices 1944) did not load twice.
- No site refused the browser or the page fetcher in this batch. BRes141851 and ine.pt were not opened.

## Gaps
- Nothing for 1855-1867 or 1960-1997, no fares or freight rates, and only part-year receipts for Portugal.

## After the check
- 66 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Reuse terms (28 December 2026)
- The Portuguese railway company's site (cp.pt) bans reproducing or storing its contents without written permission. The 14 rows citing it were removed, with the game notes that rested on them. They remain in the repository's history (commit b446d6e) if permission is obtained. Do not use the site.

## Moved to batch 401 (28 December 2026)
- 7 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
