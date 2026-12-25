# Batch 133: Brazil and Argentina, railway pay and everyday prices

## Sources used
- Decree 406 of 17 May 1890 (Brazil), rulebook and pay tables of the Central do Brasil railway, on the Brazilian presidency's law site. This is a typed official text, not a scan, and it says it does not replace the printed collection of laws. Only two of the five pay tables are on the page, so engine crews and track staff are missing.
- Government report on working conditions in the interior of Argentina, volume 2, printed 1904, on the Argentine government site (scan). PDF page = (printed page + 4) / 2 for the left-hand page.
- Statistical yearbook of Brazil 1947, printed pages 345, 346, 348, 349 (scan).
- Brazilian national price survey, November 1975, printed page 26 (scan).

## Choices
- 1890 pay: the table prints no pay period and no money name, only the $ sign, so per_unit is empty (except the two store rows below) and the currency is "$ (as printed)". Where the table prints a full-pay column that is the amount. For conductors, ticket sellers and first-class telegraph operators it prints only salary and bonus for one person, so the amount is the salary and the bonus is in extras.
- The two day-pay rows for the stores are the range the director was allowed to pay, not pay handed out; the summaries say so. The note calls the pay jornal (day's wage), so per_unit is day there.
- Argentine pay: the tables carry no date, so year is empty; the report was printed in 1904. The page does not say paper or gold pesos. The engine crew table does not print "per month", so per_unit is empty there.
- The food cost for a laborer's family is the report author's own estimate and is marked so.
- The 1938 prices in the yearbook are printed in Cr$ like the later years. Kept as printed.
- The 1975 prices are averages for the state of Rio de Janeiro, not the city. Only the shop column was used.
- Bread rows are marked to skip the word check because the Portuguese word has three letters.

## Checks
- 1890: salary plus bonus adds up to full pay in every row used. In the central station telegraph and ticket rows the group totals also fit.
- Central Norte: 61 drivers, 86 firemen and 47 wood passers in the pay table match the staff count printed above it.
- One 1946 butter figure for Rio de Janeiro was smudged, so butter was left out.

## Skipped
- www2.camara.leg.br (decrees of 1883 and 1885 with railway pay tables): the page fetcher got a client error, so the site was not opened in the browser.
- sociohistorica.fahce.unlp.edu.ar: only downloads, not tried again.

## Gaps
- No railway pay found for Brazil after 1890 or Argentina after 1904 in this batch, and no Argentine shop prices. See leads-133.csv.

## Tool note
- The build script's list of money words lacks "cruzeiro". The batch was built through a small wrapper that adds that one word, as batches 116 and 118 did for theirs.

## After the check
- 78 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
