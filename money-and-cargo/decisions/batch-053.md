# Batch 053 - Mexico, 1911 to today

- Main sources: government statistical yearbooks and reviews on the site of the national statistics institute (1941 yearbook, March 1950 Revista de Estadística, 1980 and 2000 yearbooks, Estadísticas Históricas), "Industrial Mexico" (1919), "The Railroads of Mexico" (1921), the US Monthly Labor Review of November 1927, the 2013 annual report of Kansas City Southern de México, and papers on the Tren Maya company site. All were read on the page itself.
- Money: pesos of the day. Rows for 1948 to 1980 say "old" pesos; three zeros were dropped in 1993. Tren Maya figures are new pesos. Kansas City Southern de México reports in US dollars.
- The 2000 yearbook prints passenger income in thousands of pesos and the average in pesos, but the two differ by a factor of 1,000. Income looks to be in new pesos and the average in old ones. The averages were not used and the currency field does not say old or new.
- "Industrial Mexico" gives no date for its automobile freight rates, so year is empty. The special train rates of 1917 are printed with $ only; the currency field keeps $.
- The Tren Maya fare sheet has no date on the page (its file name says 2026), so year is empty. Checked December 2026.
- Averages were divided out from income and traffic where the page allows. All used rows agree.
- 1948 shipments cover the National Railways, the Interoceanic and (by the same footnote) the Tehuantepec and Veracruz to Alvarado lines, full carloads only. The year from which those two lines were added is blurred in the scan (it looks like 1938). Pesos per tonne in the summaries are our own division.
- Accounts: traffic counts and income stand on different pages; each has its own link. Income less expenses is not printed, so net result is empty for the national rows.
- Summaries by year: the US report "for the year ended June 30, 1918" is entered as 1918.
- tools/build.py was not changed.

## Totals checked

- 1948 monthly carloads: the twelve months add up to the printed year for all eight cargoes used, both tonnes and pesos.
- Operating ratios in the 1941 yearbook match income and expenses in all six years used.
- Kansas City Southern de México: revenue per carload matches revenue divided by carloads in all six groups.
- US dollar equivalents in the 1926 wage table match 48.31 cents a peso in the rows checked, which confirms the row alignment.

## Left out because the page looks wrong

- 1941 yearbook, 1941 railway expenses (119,223 thousand pesos, ratio 0.4946) and the 1940 freight averages (362.620 km and 0.032 pesos do not match the traffic printed beside them).
- 1980 yearbook, average income per tonne: 196.86 pesos in 1980 does not match income divided by tonnes.
- 1948 wheat and machinery by month: some freight figures look swapped between months.

## Sites skipped

- www.gob.mx refused the browser (403), so the rail regulator's yearbooks and the transport ministry's reports were not used. This leaves present-day national freight by product uncovered.
- repositorio.colmex.mx (El Colegio de México) puts a CAPTCHA in front of its files. The page fetcher had opened four of its files before the browser met the CAPTCHA. The check was left alone and nothing from the site was used, although it lists the National Railways' own reports of 1920.
- luznoticias.mx blocked the browser (the page fetcher had read one page before that), so the Chepe Express fares it lists were not used.

## Gaps

- No 1950s or 1960s rows. No figures for single companies between 1911 and 1949.
- No bread or lodging prices, no rail, tie or toll costs. The daily farm wage stands in for everyday prices.
- No fares for the Insurgente, Suburbano or Chepe lines.

## After the check
- All 100 records kept; 38 changed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.
