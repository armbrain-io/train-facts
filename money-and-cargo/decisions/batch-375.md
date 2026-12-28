# Batch 375: Belgium and Switzerland, 1999 to 2025
89 records: 12 fares, 5 costs, 37 accounts, 35 shipments. No freight rates and no wages: no usable page was found in this search. Railway labor agreements on Swiss union sites were not opened, so they are not ruled out.
## Sources used
- SBB Statistics Portal, reporting.sbb.ch: the booklet "SBB Facts and Figures 2024" (PDF pages 2, 5, 7, 9, 11, 32, 34, 35 and 36) and the Finance web page. Terms, booklet page 2: "SBB's information can be used freely if the source “reporting.sbb.ch” is given." Credit reporting.sbb.ch when these rows are reused.
- Belgian Chamber of Representatives (dekamer.be, terms read, see Reuse terms): report DOC 54 2427/001 (pages 1 and 23), report DOC 51 1887/001 (pages 1, 3 and 4), sitting of 11 December 2013 (pages 1 and 17).
## Choices
- Years are printed as plain years; no financial year end is printed, so fiscal_year_end is empty.
- SBB accounts: "revenue" is the booklet's operating income, which includes public funding and own work capitalised. Footnote 1 gives 9,913 million for 2024 without own work capitalised. Operating expenses are printed with a minus sign and stored without it.
- SBB 2024: the booklet and the later web page differ (operating income 11,406 against 11,388; expenses 11,012 against 10,994). Both are kept; the booklet figure is in the row.
- SBB 2011 to 2019: only the consolidated result, read from the text labels of the chart on the Finance web page, not from its picture. The chart's 2020 to 2024 labels match the booklet.
- The booklet prints some older figures in italics, "not directly comparable". This is said in the summary where such a figure is used.
- Freight Services is a part of the SBB group, so its accounts must not be added to the group rows.
- Fares: the ten Swiss rows are average income per passenger-kilometer, not ticket prices. They were checked by dividing traffic revenue by passenger-kilometers; both 2020 figures come out slightly higher than printed (0.221 against 0.220 and 0.211 against 0.209).
- Track charge: checked by dividing income from use of the network by the train-path kilometers sold.
- Trans-alpine freight covers all railway companies on SBB track. The parts differ from the route total by at most 0.1 because of rounding. Lorry shuttles over the Gotthard (0.0 to 0.1) were left out.
- The two cargo companies add up to more than the joint tonnage in 2020 to 2023; the booklet calls the joint figure consolidated.
- Arlon to Luxembourg pass: the minister's 91 and 140 euros are used. The member's 250 euros is kept as a note.
- Belgium 1999 to 2015: read on a line chart with printed labels. 1999 to 2015 growth of 68% printed on the slide matches 134.8 to 226.7.
## Skipped
- gr.ch (Graubünden, Vereina car shuttle prices): its terms forbid commercial reuse without written permission.
- German country report on Switzerland 1991 (statistischebibliothek.de): page 2 forbids copying without permission.
- One lachambre.be page of written questions and two sbb.ch legal pages gave the page fetcher a client error: not tried again.
- entscheidsuche.ch and all admin.ch sites: not opened.
## Gaps
- Pay by job after 1990 (except Thurbo, batch 149), freight rates, and real Swiss ticket prices.
## Reuse terms (read by the checker)
- reporting.sbb.ch, Imprint page: "SBB’s information can be used freely if the source “reporting.sbb.ch” is given."
- dekamer.be, copyright question in its FAQ: official acts, including distributed reports ("rondgedeelde verslagen"), "mogen dus vrij gereproduceerd worden" (may be freely reproduced), and so may speeches in sittings. Brochures, the website itself and works obtained from third parties need permission. The 1999 to 2015 passenger figures sit on a railway slide printed inside distributed report DOC 54 2427/001; only its numbers and short labels are used, and the rows were kept on that reading.
- The Chamber's separate legal information page and the general sbb.ch legal page gave the page fetcher a client error and were not read.

## After the check
- 89 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
- The Belgian passenger figures come from a slide printed inside an official parliamentary report, which the parliament says may be freely reproduced. Kept.
