# Batch 238 - Argentina and Brazil, 1930 to 2025
## Sources used
- 1932 Railway Year Book, South American section, on Grace's Guide: nine Argentine lines for the year to 30 June 1931, and Chubut for the year to 30 June 1930. The page is a typed copy with small page photos beside it. The site warns that parts are missing in the typed text. Every Argentine entry used was checked against its page photo in the second check; all figures agree.
- Brazilian transport yearbook 1970 (archive.org), printed page 88: goods traffic of four railways, 1966 to 1968.
- German government country report on Argentina, 1992: railway traffic 1984 to 1987, line length, shop prices 1987 to 1991, diesel prices 1986 to 1990.
- Brazilian land transport regulator (ANTT), report on rates and prices charged in 2022.
## Choices
- Split financial years carry the ending year: July 1930 to June 1931 is 1931.
- In the 1931 accounts net result is the printed net receipts, before interest and dividends. Chubut is the exception: its expenses include loan interest and debt repayment.
- Entre Rios Railways left out: the typed copy has lost the gross receipts and garbled the traffic. The photo of page 292 does show them, so it is a lead.
- Yearbook: every column on page 88 was added up, with the "Outras" (other) rows, and all 36 totals match. "Outras" rows were not made into records. The goods totals are goods income only, so they sit in freight_revenue, not revenue.
- Currency is written as printed: NCr$, ₳, R$ and £. The German report prints only the ₳ sign in the tables.
- German price table: the columns are June 1987, June 1988, June 1989, October 1990 and March 1991 (footnotes on the next page), not yearly averages. Each summary says so.
- 1988 passenger and freight totals in the German report cover January to September only, so 1988 was left out.
- Regulator rates: no railway is named in the report, so railroad is empty. The report never names Brazil; the country quote comes from the regulator's own page about itself. Batch 057 has the 2024 report per ton-kilometer; these rows are 2022 per ton or cubic meter.
## Skipped
- magyp.gob.ar freight table 1997-2023: the page fetcher got a client error, so it was not tried another way.
- fraser.stlouisfed.org, Monthly Labor Review September 1943: client error in the page fetcher, not tried another way.
- web.bndes.gov.br and ojs.econ.uba.ar: connection timed out in the browser. Leads kept. No numbers taken from the page fetcher's summaries.
- Argentine regulator's 2019 freight report: the 1994 to 2019 history is in line charts without printed values, so nothing was taken.
- fcbap.ca article of 1955: seen in the page fetcher only; not used. Its footnotes are a later hand's.
## Gaps
- Argentina in the 1940s and 2000s, and Brazil in the 1990s and 2010s, are still thin. No railway pay or passenger fares were found in this batch.

## After the check
- 101 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.

## Later: reuse notice of the German statistics office
- 1992 Argentina country report (LB-Argentinien-1992.pdf), page 2, read 2026-12-26: "Alle Rechte vorbehalten. Es ist insbesondere nicht gestattet, ohne ausdrückliche Genehmigung des Statistischen Bundesamtes diese Veröffentlichung oder Teile daraus zu übersetzen, zu vervielfältigen, auf Mikrofilm/-fiche zu verfilmen oder in elektronische Systeme einzuspeichern." Do not use this edition.
- Removed: 34 records and their facts (232 fact rows in all), 2 game notes, 1 lead. Now 67 records kept. Lines above that describe these editions are history. `tools/build.py` must not be rerun for this batch from the old data file.
