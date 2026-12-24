# Batch 034 - Italy, 1906 to today

- 98 records: 4 rates, 14 fares, 10 wages, 24 costs, 14 accounts, 32 shipments. Six game-notes rows (1900s, 1910s, 1920s, 1940s, 1970s, 2020s).
- Main sources: annual reports of the state railways (Ferrovie dello Stato) for 1910-11, 1921-22, 1940-41 and 1945-49, read on the scanned page. Others: the Gazzetta Ufficiale of 27 September 1921, the newspaper l'Unita of 6 February 1974, the FS Group press release on 2025 (2 April 2026), the rail unions' pay table of 22 May 2025 and the track charge list of Rete Ferroviaria Italiana (RFI).
- Where the scans come from: the reports are on trenidicarta.it, a digital railway library. Its information page says it gathers public domain documents and names the owner and the scanner of each one. The record pages opened (1945-49 and 1959-60) name the University of Michigan Library and Google Books, and every scan read carries the mark "Digitized by Google" and no HathiTrust mark. The source type now says it is a Google-scanned copy on that site. No blocked site was reached this way.
- Years: state railway years ran from 1 July to 30 June and are written as printed (1910-11). fiscal_year_end is filled only for 2025, where the source prints the date.
- Money: lire until 1974, euros for 2024-2026. Several tables print millions of lire; the word "million" is kept in the field.
- Accounts: for 1906-11 and 1939-41 the cost is operating cost and the result is the surplus after interest and other extra costs, so income less cost is not the result. For 1938-39 and 1944-49 the table gives total income, total costs and the deficit.
- Fares per passenger-kilometre are average receipts, not ticket prices. The report warns that passenger-kilometres of 1938-39 and the later years are not exactly comparable.
- 1921 season tickets: "_words" is set on these six rows so that the class can be written in English; the price was still checked against the printed row. It is also set on RATE-034-004 (printed "7 mila"), and on the rows with a loss written as a minus: ACCT-034-004, ACCT-034-008 to 012 and ACCT-034-014. That is 13 rows in all. The fourth figure of the 1st class row is blurred; 1330 follows from the even steps of 266 and is not used as a value.
- 1910-11 grapes: the last digit of 246.596 is faint; it is confirmed by the two parts printed beside it.
- The 1921-22 tonnage is printed "41,677.670" and read as 41,677,670.
- 1910-11 oil prices (p. 128) print no unit for the price, so they were left out.
- 1974 everyday prices are wholesale quotations given as ranges; the end used is named in the item.
- RFI track charges come from the list for 2025-2029. RFI's tariff page shows later lists (December 2025, June and December 2026) as spreadsheets that were not opened, so the 2026 values may have been revised.
- Pay table: minimum pay by level from 1 June 2026, from the unions' own text, not from the signed agreement. The table does not say which level a driver or conductor has.
- Checked in December 2026: the present-day documents above were online on 23 December 2026.

## Total checks
- Match: 1940-41 goods, receipts on p. 333 and tonnes on p. 332; accounts for 1906-11, 1939-41 and 1944-49; solid fuel spending 1945-49; 1910-11 citrus, wine and grapes.
- 1940-41 goods: tonnes on p. 333 as read add up to 600 more than the printed total, even after a close second look. Receipts on p. 332 add up to 400 lire more, and p. 330 differs by 10,000 tonnes and 229,990 lire, most likely blurred digits in rows not used here (aluminium, beer, boilers).
- Harvest wagons, September 1940: the districts as read add up to 8,217 against a printed 8,227. The Turin row looks like 223, but its own total (1,798 less 1,225 and 340) needs 233, which closes the gap.
- Sicilian citrus 1940-41: the months add up to 35,315, as printed.
- Pay per employee 1938-39 and 1948-49 equals total pay divided by staff.

## Gaps
- 1950s, 1960s, 1980s to 2010s: no rows. 1970s: only one charge and three wholesale prices. 1910s after 1911 and the First World War: no rows. 1930s: only 1938-39 and 1939-40.
- No published freight rate per tonne-kilometre, no ticket price between two stations, no high speed ticket price, no mail, no private or local company accounts. Local lines appear only as the narrow gauge coal price and the Naples metro line.
- No pay by job before 2025, no water, taxes or insurance.

## Sites
- ebiblio.istat.it (Annuario statistico italiano) refused batch 033 with a 403 error, so it was not tried.
- trenidicarta.it: the page fetcher got a client error for the reports of 1912-13, 1930-31, 1935-36 and 1959-60, while others opened. The cause is not shown, so those four files were left alone.
- parlamento.it: the 1956 Senate report on the transport budget answered twice in the browser with "service momentarily not available". senato.it: the 1969 report did not finish loading in about 50 seconds. Nothing is cited from either.
- The World Bank repository and HathiTrust were not opened.

## Independent check
- All 98 records were checked against the source pages on 23 December 2026. No number was wrong and no record was removed. Quotes, summaries and source types were corrected; see batch-034-check.csv.

## After the check
- All 98 records kept; wording and source-type fixes. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.

## About archivio.unita.news
- The l'Unità page scans come from a site that names no publisher, library or licence, so it looks like an unofficial copy of the newspaper's archive. It showed no block. Rows are kept because they use only figures and short quotes from the printed page, and each fact's source_type says the copy is unofficial. Drop the rows citing that site if unofficial copies should not be used.
