# Batch 111 - Argentina, thin decades (1880s, 1930s to 1950s, 1970s to 1999)

- Main sources: three World Bank reports (August 30, 1957; March 14, 1979; April 11, 1997), a UN study by CEPAL (November 4, 1983), a working paper by the institute FIEL (December 2002), the fare annex of the 1999 Belgrano Norte contract. A magazine note of 1931 was removed in the check.
- The World Bank covers carry old "restricted" or "official use" stamps and also the stamp "Public Disclosure Authorized". The CEPAL cover says "Distr. RESTRINGIDA" and has no release stamp, but CEPAL itself publishes it in its open library. Kept after the check; the cover marking is now written in source_type.
- Money: "$ (as printed)" where the FIEL tables print only the $ sign; "pesos" for the 1974 to 1977 accounts, headed "Millions of Pesos" with no law named; US cents or dollars where the report prints them. The 1998 fare table prints no money sign, so currency is empty.
- FA means Ferrocarriles Argentinos, the state railway. The quote for the full name comes from the CEPAL study, because the 1979 pages used print only "FA".
- Net losses are printed without a sign; they are entered with a minus. "_words" was used only for those rows, the 1957 estimate and the 1998 fares (whose date is printed "16/01/98").
- FARE-111-013 to 015: the build script does not know the sign ¢, so the table's context line was changed to one it accepts. The currency quotes themselves print US¢.
- Removed in the check: ACCT-111-037 (Buenos Aires Great Southern, 1931) and the 1930s game note. The magazine archive shows a "subscribers only" wall over the scan, so the figures could only be seen as typed machine text.

## Totals checked
- 1999: six freight railways add up to 17,487,356 tons and 200,588,663 $. Every average rate was checked by division. The same ton-km figure (1,220,121,225) is printed for two railways; both fit.
- 1992 to 1999 grain rates: every truck and rail pair gives the printed gap in percent. The table's -5.3% change from 1992 to 1999 works out as -5.4%.
- 1974 to 1977 accounts: revenue lines and expense lines add up in all four years.
- 1977 cargo: the 29 lines add up to 19,782 thousand tons and 11,460 million ton-km. 14 lines were used.
- 1980 cargo: lines add up to 16,178 thousand tonnes and 9,459 million tonne-km; another page prints 16,177.
- 1996 suburban lines add up to 413.2 million; the report's text says 413 million.

## Conflicts
- Freight tons for 1976 and 1977 differ between the World Bank (17,188 and 19,782 thousand) and CEPAL (17,800 and 20,170 thousand). Both are kept.
- CEPAL's cargo table heads its first two column pairs 1979 and 1980, but their totals are the totals for 1978 and 1979 on page 5. Those columns were not used; only the last pair, which matches 1980, was.
- The 1998 contract annex also holds a second fare list (the operator's share, from June 1998) and planned fares for 1999, 2001, 2003 and 2006. They depended on works being finished, so they were not used.

## Sites skipped
- core.ac.uk (cost of family budgets in Buenos Aires, 1933 to 1945): the browser got a "verify you are human" check. Left alone, not used.
- ojs.econ.uba.ar (accounts of four British railways, 1929 to 1939): connection timeout twice in the browser. Not used.
- sociohistorica.fahce.unlp.edu.ar (wages, fares and prices from 1886): the browser downloads the file, and the journal's own viewer failed. Not used.
- historyofeconomicthought.mcmaster.ca (1920 book with railway wages from 1886): connection failed. Not used.
- repozytorium.biblos.pk.edu.pl: client error in the page fetcher. Not used.
- paperspast.natlib.govt.nz: bot-check page in the page fetcher. Not used.
- archive.org advanced search with a long query: client error; no item was opened there.

## Gaps
- Nothing for the 1880s, no wages by job and no everyday prices. The two sources that hold them would not open. The 1930s have no row after the check.

## After the check
- 104 records kept, 1 removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
