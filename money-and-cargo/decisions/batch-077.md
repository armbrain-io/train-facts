# Batch 077: Britain, 1990 to 2026

Adds to batch 024. No operator, year and item is repeated.

## Sources read

- Transport Committee evidence of 2005 from the rail union RMT: walk-on fares for April 26, 2005 and yearly season tickets for 2005.
- Parliamentary written answers: March 15, 1995 (London fares), November 1, 1995 (freight lifted and moved), November 19, 2001 (London Underground pay).
- House of Commons Library paper SN06384, Table A6: passenger income by year.
- Network Rail: price list assumptions of December 2023 (track charges by cargo) and the electricity tariff letter for 2026/27.
- Government-commissioned study of freight grants, February 2020, Table 12.
- Office of Rail and Road, Rail industry finance (UK), published November 26, 2026. Checked December 23, 2026.

## Choices

- Years are written as the source prints them (1990-91, 2023/24). The regulator's year April 2025 to March 2026 is written 2026, as in batch 024.
- The RMT walk-on fares do not say return in the table itself. The printed price per mile equals the fare over twice the miles, and a later table on the page calls the same fares return fares. The per-mile column was recalculated for every row used.
- Leicester was left out: the table prints 82 miles, which does not fit with 111 miles for Loughborough.
- Rows whose standard fare carries a note about a different full fare (Birmingham, Leeds, Glasgow, Chester) were not used.
- The track charge by cargo is what a freight operator pays to use the track. It is in the rates file because it is set per cargo; the summaries say it is not a price to shippers.
- The driver salary, fuel, track charge and terminal values from the grant study are model inputs, and say so. The table prints no period for the driver salary, so per_unit is empty.
- The 1991-92 Underground pay is printed in footnotes with an @ sign before each amount. Amounts are kept and the sign is mentioned.
- Only every second to fourth year of the passenger income table was used to keep the batch short. The rest is in the leads file.

## Checks

- Table A6: ordinary plus season tickets, and the three operator groups, add up to the printed total within 1 for every row used (rounding).
- Season tickets: cost divided by twice the miles matches the printed figure for every row used.
- Elizabeth line: 731 divided by 257 is 2.84, as printed.

## Skipped

- www.orr.gov.uk: refused the browser (403). Not used. The page fetcher had shown its PR23 access charge paper; no figure was taken from it. The track charges come from Network Rail's own paper, which was opened.
- publications.parliament.uk page 700we03.htm: the page fetcher failed on it (client error). Not opened.
- Network Rail track price lists and the Office for National Statistics rail pay tables are spreadsheets, which the browser cannot show.

## Gaps

- No freight price paid by a shipper was found, and no freight by cargo for the 1990s and 2000s.
- Few wages after 2001. No season ticket prices for other years.

## Changes made by the independent check

- 91 records were compared with their sources again; 90 are kept. SHIP-077-006 was removed because batch 024 already has 2026 freight moved (ACCT-024-021). No printed number was wrong.
- The Library paper heads its total "Total franchised revenue"; the summaries now say so.
- The 2005 return fares are printed amounts, not worked out. The page's later table of return fares lists the same amounts.
- All changes are in batch-077-check.csv.

## After the check
- 90 records kept, 1 removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
