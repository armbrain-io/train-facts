# Batch 080 - Italy, 1950 to 2020 (thin decades)

- 73 records: 0 rates, 25 fares, 11 wages, 20 costs, 13 accounts, 4 shipments. Six game-notes rows (1960s to 2010s).
- Sources: four issues of the newspaper l'Unità (17 January 1963, 25 March 1975, 15 January 1987, 1 May 1990), the appendix of the transport ministry's Conto nazionale dei trasporti 2001 (pp. 445-446), and the yearly summaries of the FS Italiane Group for 2014 and 2019. Every page was read on the page itself in the browser, and the page fetcher opened every document too (the front page of 25 March 1975 only as part of the full issue file).
- Money: lire to 2000, euros for 2013-2019. "miliardi" is kept as "billion" and "milioni" as "million".
- 1985 fares per kilometre: the paper prints the date as "1° dicembre '85", so "_words" is set on these four rows (FARE-080-001 to 004). The amounts were checked by hand against the scan. The article names no company; the railway quote is the ministry table for the same network and year.
- 1990 fares: decimal and thousands dots are faint on the scan and are written in the quotes. The old second class Rome-Milan price has a blurred first digit (reads 49.100), so it has no row. The paper gives the Rome-Naples rise as about 22 per cent; its two prices give 28.
- 1975 wages: the table has no money word, so the currency quote is the paper's own price on its front page ("L. 150"). The shared build tool does not know "L." as a money sign. It was run through a small wrapper that adds only that sign; the shared tool was not changed. Railway workers "dell'azienda" is read as the state railways (Ferrovie dello Stato). This is a reading, not a printed fact: the page does not print the full name beside the table.
- Average receipts per passenger-kilometre are not ticket prices. 1995-1998 agree with receipts divided by traffic. 1985, 1990 and 2000 differ slightly, as each summary says. 1999 (88.5) does not fit the table's own receipts and traffic (about 83.5 to 83.8), so it was left out.
- Accounts 1985-2001 hold traffic and receipts only; the ministry table has no total income, cost or result. 2001 has no money at all.
- FS Group 2019 uses a new lease accounting rule that 2018 does not.
- Food prices: the April 1962 and January 1963 prices are the paper's own shopping example for a family of four. Oil for 1963 is "at least 700", a lower limit, so it has no row. Prosciutto has a blurred digit and was left out. Genoa bread and rice have no weight printed, so the unit is empty.

## Total checks
- 1975 pay table: base pay, cost-of-living, extra payments and family allowance add up to the gross in all 11 rows. Gross less deductions equals net in 10 rows; the last row is 5,000 lire off and its net is not used.
- FS Group: revenue less operating costs equals the printed gross margin for 2013, 2018 and 2019; 2014 is 1 million off by rounding.

## Gaps
- No row for the 1950s. No freight rate per tonne-kilometre and no goods by kind: only wagons and tonnes for all goods. No high speed fare, no fuel, rail or sleeper costs. No total income or cost for the state railways between 1949 and 2013. The 1960s have food prices only.

## Sites skipped
- ebiblio.istat.it (statistical yearbooks): the browser got "403 Forbidden", although the page fetcher answered. Skipped; nothing is cited from it.
- www.istat.it (150 years of statistics, chapter 17): the browser got a connection timeout, and the page fetcher could not read the site's robots rules for the index page. Skipped.
- parlamento.it: the 1956 and 1962 Senate reports answered in the page fetcher, but the PDFs did not finish loading in the browser (one failed after about two minutes). Nothing is cited, because the numbers could not be read on the page. senato.it was not opened in the browser.
- trenidicarta.it: the page fetcher got a client error for the 50-year history of the state railways, so it was not opened.
- normattiva.it: the 1982 railway pay law opens, but the pay table is a separate attachment that was not opened.
