# Batch 276: second recheck of batch 030 (Germany, 1835 to 1870)

No new records. The batch-276 data files hold only header lines; the changes are in the batch-030 files and are listed in `batch-276-check.csv` and at the end of `batch-030-check.csv`.

## What was compared
- All 85 records, the four game notes and every fact, against page images of every cited page of the four sources on archive.org, plus the pages before and after tables and rules (Berlin-Frankfurt book scan pages n1, n3, n267, n279, n285 and n289; 1869 report n8, n75 and n89; 1843 guide n18 and n19).
- Totals: Berlin-Frankfurt income and spending, the 1869 income less spending, and the 1869 averages worked out again from the printed totals.
- Duplicates against all other batches: none. Batch 164 also has Leipzig-Dresden fares and 1841 and 1842 accounts, but for the whole line, other years or other railways.
- Terms: no page opened showed words that forbid reuse. The site-wide terms of archive.org and Google were not read. The scans of two books carry only a "Digitized by Google" mark, with no library line. None is from a site already refused.

## What changed
- No amount, year or money unit was wrong. No record was removed.
- RATE-030-015: `rate_kind` is now empty and its fact row is removed. The travellers' guide does not say the luggage charge is published, paid or average.
- `rate_kind` quotes for the Berlin-Frankfurt tariff and the 1869 averages now show the words "Tarif" and "Durchschnittsergebnisse" (average results).
- Country and railway quotes were mostly headings or unrelated lines. They now name Germany and the railway.
- Quotes that filled in words where the page prints ditto marks now keep the ditto marks.
- Conditions added to summaries: cartage of 6 Pfennig a Zentner, a full Zentner as the least charge, bulk discounts, express freight rules, loading of boards, limits on insurance for carriages and dogs, five tickets at a time in 1837, cleaning materials inside upkeep, and allowances to forwarding agents.
- New `summary_note` rows give the page behind claims in summaries.
- SHIP-030-012: the cargo now says it includes slabs and rubble.
- The 1869 averages of the two small Palatinate lines also differ a little from the report's own totals; the summaries now say so.
- Game notes: rows that supported nothing were taken out of `ids_used`; the 1850s and 1860s wording was toned down to what the rows show.

## Left as they are
- The pages read in the 1869 report do not name Germany. The country quote for its rows is the title page, which names the Palatinate and Ludwigshafen on the Rhine.
- The period quote for the Berlin-Frankfurt costs is the line above the income table; the page after says the expenses cover the same period, and that line is now cited too.
- The year of the Berlin-Frankfurt tariff and fares (1844) rests on the line that dates the newest operating rules to 1 May 1844. The fare table itself has no date.
- archive.org's search inside the 1869 report failed again with a server error. No site refused or showed a human check.
