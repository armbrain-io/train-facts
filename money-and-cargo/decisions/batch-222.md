# Batch 222 - Serbia, Yugoslavia, Bulgaria and Romania, 1860 to 1980

78 records: 16 accounts, 24 shipments, 14 wages, 24 costs, plus 6 game notes. No rates and no fares. All figures were read on page images.

## Sources used
- West German Federal Statistical Office country reports on Bulgaria (1976), Yugoslavia (1985) and Romania (1986), from the German statistical offices' shared library: railway traffic, tons by kind of goods (Romania), pay and shop prices.
- Statistical Yearbook of the German Reich 1937, international section (Mannheim University Library's own scans): state railway accounts for Bulgaria 1933/34, Yugoslavia 1934 and Romania 1934. Batch 066 used the years beside these.

## Money
- Leva, dinars and lei are kept as printed ("Lw", "Din", "Lei"). Nothing was converted. Amounts in the 1930s accounts are in millions.
- Yugoslav prices for 1955 and 1960 in batch 066 are far higher numbers for the same goods. These pages do not explain that, so do not compare the two sets.

## Choices
- PDF page numbers are one higher than the printed page in the Yugoslav and Romanian reports, and the same in the Bulgarian one.
- Romania 1970 is not an accounts row, because batch 066 has it. The two reports differ on length for 1970: 11,006 km at the start of the year there, 11,012 km at the end of the year here.
- Route length in the 1970s and 1980: Bulgarian at the start of the year, Romanian at the end; the Yugoslav table does not say. In the 1930s: Bulgaria and Yugoslavia at the end of the business year, Romania the yearly average.
- Pay is for all transport, not railways alone, and each row says so. Farm pay is in costs as an everyday price.
- Coal, lignite and firewood prices are shop prices for households, so their kind is everyday price, not fuel.
- Yugoslav bread for 1970 is from another flour type (footnote a); the row says so.
- Romanian goods were taken for 1970 and 1980 only. 1975 and 1981 to 1983 are on the same page.
- The shared build tool does not know "Lw" and "Din" as money. A small script outside the repo adds them to its currency check; the tool was not changed.

## Sums
- 1933/34 and 1934 accounts: income minus cost equals the printed surplus in all three.
- Passenger and freight income do not add up to total income there; the table does not list other income.
- Romanian goods groups add up to 147,560 of 171,312 thousand tons in 1970 and 227,917 of 274,606 in 1980. The table says it shows selected groups.
- Yugoslavia: the text's fall in passengers of 28 percent and rise in goods of 17 percent from 1970 to 1983 match the table.

## Sources opened and not used
- Handbook of Roumania (archive.org): searched for railway, tons and wages. The hits showed no railway traffic, fares or receipts; its tonnage is oil output, ports and the Danube. No page was opened.
- Bulgarien, Weiss-Bartenstein, 1913 (archive.org, University of Michigan scan, no Google or HathiTrust mark on the pages seen): mostly travel chapters and no transport chapter. The text search fails there. Only the title, contents and first page were read.
- Servia by the Servians, trade chapter (archive.org): the page opened (312) is about customs treaties, not cargo.

## Sites skipped
- nsi.bg, pretraziva.rs, publikacije.stat.gov.rs, restitutio.bcub.ro: client errors in earlier batches; not opened.
- "Rumania in 1900" on archive.org was left alone, as in batch 093, because another site holding the book refused.
- HathiTrust: not opened.
- digi.bib.uni-mannheim.de timed out twice (a server fault, not a refusal). The 1937 pages opened on a second try. The 1941 page was seen only small and then timed out, so nothing from it was used.

## Gaps
- Nothing before 1933. No Serbian rows. No freight rates, fares, railway-only pay, or money accounts after 1934.

## After the check
- 78 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
