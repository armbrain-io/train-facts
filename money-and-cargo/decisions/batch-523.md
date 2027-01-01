# Batch 523 decisions: Canada, years ended June 30, 1881 and 1882 (government railway statistics)

150 records: 56 accounts and 94 shipments. All numbers were read on page images on January 1, 2027.

## Source

- Railway Statistics of Canada, 1881-82, printed 1883, in the Sessional Papers 8 to 10 volume for 1883 (archive.org item sessional810s1883cana; the item record names the University of Ottawa, Brian Dickson Law Library). Title page is scan n216.
- Pages used: scans 216, 218, 220, 222 and 241 to 246 (scan number = printed page + 215).

## Choices

- Year is the year the accounts ended: 1882 for 1881-82, 1881 for 1880-81. Page 218 dates the report "for the year ended the 30th June, 1882". The 1881 rows have no fiscal_year_end because the page prints only "1880-81".
- Page 218 says the returns were "in many cases very incomplete". Every 1882 summary says so, and a facts row named source_note carries the quote. Those rows are added by a second script after build.py.
- Net result is empty because these tables print none.
- Lines grouped under the Great Western and the Midland have their own rows, with their own lengths. South-Eastern and Waterloo and Magog are printed as one sum with the lines they include.
- Cargo is given in tons as printed. Barrels, bushels, head, feet and cords are in the summaries where printed.

## Checks

- Columns add up to the printed totals to the cent for passenger money, freight money, all four expense groups and total expenses.
- The printed mails column is 10 cents below the sum of its lines, and the printed "other sources" column is $4.00 above it.
- Earnings parts do not match the printed line total for Chatham Branch ($9,639.89 against $7,639.89 printed) and Quebec Central ($136,616.69 against $136,619.69 printed). The printed totals were kept and the summaries say so. The column total fits the Chatham sum, not its printed line.
- Cargo parts against printed tons: Albert 38,291 and 38,293; Toronto and Nipissing 120,572 and 120,573; Petitcodiac and Elgin 11,400 and 11,300; Quebec Central 57,296 and 57,297; Toronto, Grey and Bruce 124,550 and 124,560; Waterloo and Magog 13,040 and 14,140; Victoria 28,003 and 281,003.
- Intercolonial freight is 838,956 tons on scan n242 (its parts add up) and 838,596 on n222. Fredericton and Montreal and Vermont Junction have two printed lengths. Second figures are facts rows ending in _conflicting.

## Left out

- Victoria freight tons and cargo, because the printed total is about ten times the sum of its parts.
- Northern and North-Western flour and Toronto, Grey and Bruce lumber: a digit is broken or faint.
- Cargo entries under 760 tons, and the cargo of Bay of Quinté, Fredericton, St. Martin's, Waterloo and Magog and Western Counties, to stay within 150 rows. "All other articles" is not a shipment row.
- Grand Southern, Kent Northern, Manitoba and South-Western, Portage, Westbourne and North-Western, Galt and Guelph, Toronto and Ottawa: no earnings printed.

## Gaps

- No freight rates, fares, pay or fuel prices. Page 218 says most companies did not furnish their rates.
- Only 1881 and 1882 are covered. Other volumes are in leads-523.csv. The 1879 volume in the lead lists the railway statistics only as paper No. 188, outside that volume.
- One search of the 1885 volume was stopped by the fetch service's own limit; not retried. No site refused access.

## After the check
- 150 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
