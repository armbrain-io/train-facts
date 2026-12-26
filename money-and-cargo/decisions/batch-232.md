# Batch 232 decisions: Switzerland 1938 to 1985

## Sources used
- Swiss statistical yearbook 1986 (scan on istmat.org), printed pages 233 and 235 to 238: Federal Railways traffic, balance and accounts; private, general-traffic and mountain railways as groups.
- West German statistics office booklet on retail prices abroad, Series 9, year 1959, no. 2, published September 1959 (statistischebibliothek.de), printed pages 32 and 33: Swiss shop prices, a national average from 34 communes. Year and number are from the title page and contents page.

## Choices
- Money is kept as printed: thousand francs, million francs or francs.
- Federal Railways yearly result comes from the balance sheet page (before the profit was used or the loss covered). It equals the loss printed in the accounts for 1982 to 1985.
- Revenue and cost of the Federal Railways are given for 1982 to 1985 only. The table for 1976 to 1981 is a cost-and-return study, not the company's books, so it was not used for them.
- Private railways 1976 to 1984 come from that same study, and each summary says so.
- Only yearly average prices were used. Prices with a footnote for a single month (June, or August 1939) were left out.
- Household coal and firewood are everyday prices, not railway fuel.

## Sums checked
- Balance sheet 1960 to 1985: assets minus liabilities equals the printed result, except 1985, which is off by 1 (thousand francs).
- Federal Railways accounts 1982 to 1985: parts add to totals, except 1985 total revenue, which is 1 (thousand francs) below its parts.
- Private, general-traffic and mountain groups: revenue minus cost equals the printed result in every row.

## Sites skipped or not usable
- istmat.org: the 1986 yearbook opened in the browser and all its pages were read there. Afterwards the page fetcher got a "client error" for the same file, so nothing more on that site was opened. The 1986 page addresses were therefore not loaded again one by one; page 240 of the file was loaded by its exact link.
- dam-api.bfs.admin.ch, www.bfs.admin.ch/bfsstatic and bern.ch: the files only download, so the browser cannot show the pages. The page fetcher gave text only and saved no file, so no number was taken.
- digi.bib.uni-mannheim.de: connection timed out twice. Not a refusal; worth another try.
- sses.swiss and HathiTrust: not opened, as instructed.

## Gaps
- No fares, freight rates, railway pay or shipments by cargo, and nothing for the 1920s, 1990s and 2000.

## Removed before the check
- ACCT-232-001 to 035 were removed: they came from one yearbook file that the site then refused to the page fetcher (client error). The file is not opened again, so the rows cannot be checked. Those ID numbers are not reused.

## After the check
- 48 records kept; 35 were removed before the check (see above). `tools/build.py` must not be rerun for this batch from the old data file.
