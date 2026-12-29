# Batch 116 - Namibia, Cameroon, Togo, German East Africa and Sierra Leone, 1905 to 1970

## Sources used (read on the scanned page in the browser)
- Statistisches Jahrbuch für das Deutsche Reich, Mannheim University Library, one PDF per page: 1911 (page 482), 1912 (page 452), 1914 (pages 451 and 452), 1915 (page 460), 1936 (pages 283*, 284* and 285*).
- Statistisches Bundesamt country reports, statistischebibliothek.de: Cameroon 1970 (pages 17, 20, 21), Togo 1968 (pages 17, 21, 22), Sierra Leone 1973 (pages 23, 26, 27).

## Choices
- The batch has no freight rates or fares. No open source with a printed tariff was found. No average was worked out from receipts and traffic.
- German colonial accounts keep the year label as printed. Two Southern Railway rows and the Cameroon Northern Railway row for 1911 cover other or shorter periods; the summary says so.
- Years printed in more than one volume are entered once. Overlapping figures seen in two volumes agree.
- Usambara length is 174 km in the 1911 volume (1905 to 1909) and 352 km in the 1914 volume (1907 to 1912). It is entered for 1912 only.
- net_result is empty for all accounts, because the pages print none.
- The 1936 yearbook gives railway receipts for French Togo from 1925. A footnote says 1925 to 1927 are estimates (Voranschlag), so those years are left out. For 1928 to 1933 it prints the same figure for receipts and expenditure and gives no reason; each summary says so.
- The 1912 totals for Togo and South West Africa in the 1936 volume are left out, since the line figures are entered.
- The "fr" of the 1936 tables stays "francs (fr, as printed)". Money in the Sierra Leone wage table is printed only as "c", so the currency is "c (as printed)"; its shop prices are left out.
- The 1969 Sierra Leone railway wages are left out: the note does not say clearly what kind of rate that year is.
- The 1911 volume spells the branch "Otavi-Grotfontein"; the railway name shows both spellings.
- Exports of cocoa, palm kernels, diamonds and copper ore are trade or output figures, not rail loads, so they are not shipments.

## Checks
- The three South West Africa lines in 1912 add up to 250,066 tonnes; the 1936 volume prints 250 thousand.
- No table used prints a total of the rows used, apart from that.
- The build ran through a small script outside the repo that adds the money marks "ℳ" and "000 fr" to the currency check. The shared tool was not changed.

## Sites and sources skipped
- brema.suub.uni-bremen.de (colonial annual reports): the page fetcher got a "Verifying your browser" page. Not opened in the browser; one report file that the fetcher had returned earlier was not used.
- publikationen.ub.uni-frankfurt.de (Baltzer, Die Kolonialbahnen): the page fetcher got an access-denied bot gate. Not opened in the browser.
- digitallibrary.un.org (French Cameroon trusteeship reports): opens in the page fetcher, but the browser only downloads the file, so the scan could not be read. No figure used.
- Yearbook 1913, page 445: did not finish loading in the browser. Not used.

## Gaps
- Nothing before 1905. No rows for Gambia, Somaliland or Eritrea. No fuel, rail or tie prices for the colonial years.

## Check
- All 96 records were read again on the scan. No figure changed and no record was removed. Quotes, one series name and three game notes were corrected; see batch-116-check.csv.

## After the check
- 96 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.

## Moved to batch 401 (28 December 2026)
- 2 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
