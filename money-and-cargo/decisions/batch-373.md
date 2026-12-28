# Batch 373 - Korea and Indonesia (Dutch East Indies)

## Sources used
- Koloniaal Verslag van 1881 (Leiden University scan on archive.org, marked public domain): Java and Sumatra railways 1876 to 1880, tariffs, cargo. The scan has no machine text; everything was read on the page pictures.
- German federal statistical office country reports: Indonesia 1970, South Korea 1973, South Korea 1985. The first two allow reprint with the source named (page 2). The 1985 one also asks for a voucher copy; it was kept because it is still an attribution rule, not a ban. The checker read all three notices on the page pictures: 1970 and 1973 on page 2, 1985 on PDF page 3 ("Nachdruck - auch auszugsweise - nur mit Quellenangabe unter Einsendung eines Belegexemplares gestattet.").

## Choices
- The Java tariff table has no date of its own, so the year is empty for its fares and rates; the summary says it is printed in the 1881 report.
- "f" is entered as Dutch East Indies guilders. Half cents and thousandths printed as small raised figures are written as ordinary decimals (775 848,16⁵ is 775848.165).
- Average receipts per passenger or ton are marked as averages and are not tariff fares. Distances there are in kilometers.
- Goods receipts and tons for 1880 include baggage, parcels and the railways' own service goods, as in the printed totals. The summaries give the parts.
- "Afvoer" is entered as carried down the line and "opvoer" as carried up the line; the report gives no stations, so from and to are empty.
- German reports give rail freight in ton-km and passenger-km only for 1964 to 1972. These went in shipments with the ton-km unit. The tables name no railway, so that field is empty. The 1975 Korean table says only railway; the page before names the Korean National Railroad.
- 1965 South Korean traffic, and 1980 to 1983 traffic, were left out: batches 123 and 181 have those years.
- The Indonesian 1968 prices are in new rupiahs and were left out.
- The 1881 report was read for images n141 to n146, n370 and n373 to n375 only, not whole.

## Totals checked
- 1880 receipts, passengers and weights add up for the state, Samarang and Batavia lines. State expenses add up for 1878, 1879 and 1880.
- The 1878 and 1879 cargo table adds up in every column, both halves and in total.
- The twelve Atjeh months add up to the printed total.
- No mismatch was found.
- Ton-km averages were checked by dividing the printed averages.

## Skipped
- Dutch colonial yearbook for 1891 on seadelt.net: its pages carry a "Digitized by Google" mark, so nothing was used.
- South Korea country report 1992: bars reproduction without permission.
- Indonesian government rules 28/1950, 31/1953, 33/1955, 57/1990 and ministry rule 536/2012: no railway fare amounts in the text.
- worldbank.org, koreascience.kr and dl.ndl.go.jp: not opened, as told.

## Gaps
- Nothing for Korea 1917 to 1961, Indonesia 1881 to 1963 or after 1967, or either country after 1983. No railway pay rows.

## Build
- The build script does not know "f" or "Rp./" as money, nor English cargo names beside Dutch and German quotes. It was run through a small wrapper outside the repo that adds those and checks every number, and every English name against the translation.

## After the check
- 110 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
