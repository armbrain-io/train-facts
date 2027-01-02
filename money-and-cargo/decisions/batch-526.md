# Batch 526 decisions: Canada, year ended June 30, 1887 (government railway statistics)

150 records: 49 accounts and 101 shipments. All numbers were read on page images on January 1, 2027.

## Source

- Railway Statistics of Canada, 1887, Sessional Paper No. 8B, printed 1888 (archive.org item sessional78bs1888cana). Title page is scan n946, errata n948, report letter n950 and n951.
- Tables used: scans 973 to 984 (scan number = printed page + 947).

## Choices

- Year is the year the accounts ended: 1887 for 1886-87.
- The report warns on n950 that many companies left out or misplaced important items, and says this does not apply to the two leading companies or the government lines. Every summary says so, and facts rows named source_note carry the quotes.
- The Canada row uses the report's own corrections on the errata page: total earnings $38,842,010 (table: $38,841,609.12) and passenger earnings $11,867,677.35 (table: $11,867,597.45). The table figures are facts rows ending in _conflicting.
- Net earnings are left empty. Page n951 prints $11,216,926, which was worked out from the uncorrected earnings.
- Lines bracketed together are one row, as printed, with a facts row that names them.
- Train miles are in the summaries and in facts rows named train_miles.
- Those facts rows, the warnings and the barrels, bushels, head, feet and cords are added by a second script after build.py. Do not rerun build.py alone.
- Freight by kind is in "Tons" as printed. Only the operations table (n974, n976) says tons of 2,000 lbs.
- Operations table numbers 33 and 34 are swapped against the other tables. Rows were matched by name.

## Checks

- Passenger money adds up to within 10 cents of the corrected total, freight money to the cent, passengers and tons exactly.
- Total earnings fit the corrected total only if the New Brunswick total is $737,199.91, the sum of its parts. The page seems to print 7?7,919.91 with one digit unclear.
- Expenses add up to 10 cents less than printed. Mails add up to 13 cents less.
- Cargo parts against printed tons: Kingston and Pembroke 100,236 and 100,136; Montreal and Sorel 2,773 and 2,774. All other lines match.
- The flour column adds up to 1,126,917 tons against 1,127,478 printed, so there is no Canada flour row. Canada's cargo total by kind adds up to 16,356,596 against 16,356,335 printed.
- Northern and North-Western train miles: parts add up to 1,229,896, printed 1,229,796. Line train miles add up to 100 less than the printed total. The subtotal 25,598,442 on n973 and n975 is 4,000,000 less than its lines.
- Thousand Islands freight is 9,335 tons on n976 and 9,435 on n980. The summary gives both.

## Left out

- Figures with a digit that is hard to read: running cost of Canadian Pacific, Eastern Extension, Montreal and Vermont Junction, North-Western Coal and Windsor and Annapolis; passenger money of Intercolonial, Montreal and Vermont Junction and Prince Edward Island; freight money of Massawippi Valley, North-Western Coal and Quebec Central; total of New Brunswick; a few cargo cells.
- Esquimault and Nanaimo running cost: the expense table repeats the earnings line exactly.
- Bay of Quinté lumber: 770,000 feet against 9,140 tons looks wrong by about ten times.
- Cargo entries under 3,610 tons, to stay within 150 rows. "All other articles" is a row only where a remark names coal or ore.
- Nosbonsing and Nipissing saw logs: the count is hard to read.

## Gaps

- No pay, fuel, rates or fares on the pages opened. Only the year to June 1887 is covered; 1883, 1884, 1886, 1888 and 1889 are still open.
- The 1885 volume was not opened (see leads-526.csv). No site refused access.

## After the check
- 150 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
