# Batch 127: Britain, second round of unused leads

## What was used
- Annual Abstract of Statistics, 1977, 1988 and 1997 volumes, page scans on archive.org: British Rail receipts and traffic, London Transport and London Underground receipts, and average weekly railway earnings.
- One Hansard written answer of 1 April 1976 for food prices.

## Choices
- Money is written "£ (as printed)" because the tables print only the pound sign. Food prices are printed in "p".
- Amounts keep the size word the table prints: the 1977 volume gives total receipts in £ million and the parts in £ thousand.
- Years are as printed. The 1977 and 1988 volumes print single years; the 1997 volume prints split years such as 1985/86, and these are kept that way. No year-end date is printed in the tables used, so fiscal_year_end is empty. The introduction to the 1977 volume says figures are for calendar years ended 31 December unless stated otherwise.
- British Rail 1967 accounts were left out because batch 024 has that year. British Rail 1984/85, 1990/91, 1992/93 and 1994/95 were left out because the year overlaps this batch or batch 077 already has the passenger income.
- The 1977 volume is used for 1976. The 1988 volume prints different 1976 passenger journeys (701.5 million against 708.5 million) and slightly different steel tonnage (29.6 against 29.5).
- British Rail's 1972 route length was left out: electrified plus non-electrified does not match the printed total.
- Weekly earnings for 1976 use the October column, not April. The London Transport note says its figures are for April and October, although the 1966 to 1968 columns are headed September and November, so only later years are used.
- Freight tonnage: the "Other" row of the 1977 table includes estimates for National Carriers and Freightliners, so it was not used as a shipment row.
- Hansard prices given as a range were left out. Canned salmon was left out because the text gives two different units. The "before entry" prices were left out because the text gives no date for them. All but the butter price were quoted by the member asking, not by the minister.
- The build check does not know "p" as a money mark. The price quotes do show it.

## Sums checked
Every column used was added up. Mismatches, printed figures kept:
- British Rail 1974 tonnage: parts 178.1, printed 178.3 million tonnes.
- British Rail 1984 passenger income (1988 volume): parts 1,195.1, printed 1,195.6 million.
- British Rail 1990/91 tonnage: parts 138.0, printed 138.2 (year not used).
- British Rail 1968, 1970 and 1972 route length: parts differ from the total by 1, 1 and 5 kilometres.

## Skipped
- LSE Digital Library (Employment Gazette scans): the old PDF address led to the new site's front page and the page fetcher got a client error on the new site, so it was not used.
- Hansard, 4 July 1983 and 27 June 1978: only percentage changes and index numbers, no prices.
- The page fetcher read the archive.org item records and word searches. It gave a server error (not a refusal) on the one page image tried; the images open in the browser.

## Gaps
- No freight rates or fares were found in the sources used. Nothing before 1966.

## Independent check
- Every source page and the three title pages were reopened. All amounts matched the print.
- Added missing table notes: breaks in the series (1969, 1970, 1973, 1975, 1980), tonnage exclusions, adult pay ages.
- British Rail tonnage for 1991/92 and 1993/94 was cleared from the accounts because batch 077 already has it.
- The different 1976 journeys and tonnage in the 1988 volume are now kept as conflicting facts.

## After the check
- 96 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
