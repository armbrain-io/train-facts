# Batch 245 - Vietnam 1949 to 1953 and Thailand 1967 to 1973 (nothing found time for on Cambodia or on years before 1949)
- Main sources: the Statistical Yearbook of Viet-Nam 1952-1953 (open PDF scan on seadelt.net) and the World Bank's Fourth Railway Project report on Thailand, April 1973 (stamped for public disclosure, already used in batch 123).
- Where the scans come from: seadelt.net does not say who scanned the yearbook. No Google or HathiTrust mark is on any page used.
- Money: the yearbook prints "$", "piastres" and "Piastres I. C."; railway receipts are in thousands ("1.000 $"). Thai amounts are in baht and satangs as printed.
- Years: the yearbook says only "Année 1952" and "Année 1953", so fiscal_year_end is empty. The Thai cargo table prints plain years. The Thai fares and rates have no year on the page, so year is empty and the summary gives the report's date.
- Receipts 1952: parts add up for every line except Hanoi-Haiphong (80,997 added, 80,993 printed). The printed grand total does not match the lines and is hard to read, so no all-lines row is made.
- Receipts 1953: every line adds up. The printed grand total leaves out the two Hanoi lines, so it is not used.
- The kilometer receipts row is labelled piastres but only fits if read as thousands of piastres. It is not used as a record.
- Cargo 1953: every line's own column adds up to its printed total. The all-lines totals for food (110,758 printed, 110,704 added), forest products (143,857 printed, 141,434 added) and everything together (1,060,971 printed, 1,063,448 added) do not, so only line figures are used.
- The slow-goods tons by line in table 155 (Saigon-Ninhhoa 149 thousand, Hanoi-Haiphong 706 thousand, up direction) differ from the cargo table 157 (153,621 and 667,971). The yearbook pages read do not explain it.
- Only one direction (montée) of the 1953 cargo is recorded; the other is on PDF page 78.
- Wholesale prices: the yearbook's errata page swaps the units of two lines (iron rounds and cotton yarn), so neither is used. The printed average was checked against the twelve months for each item used.
- Pay in the yearbook is for town workers in general, not railway staff, so it is in costs as "everyday price".
- Thailand 1967: petroleum is hard to read and the column only adds up if gypsum is left out of it, so petroleum and gypsum 1967 are not used. The 1971 column adds up to its total. Years 1972 to 1977 are forecasts and are left out.
- Sites skipped: none refused. The World Bank file gives a server error when anything is added after ".pdf", so links use only "#page=".
- The Siam yearbooks on seadelt.net (ID=344) were not opened: where those scans come from was not checked.
- The build script does not know the word "satang", so it was run through a small wrapper that adds it.
- Check: the World Bank report's page 2 gives metric weights and a fiscal year of October 1 to September 30; the cargo table's own footnote says bunker oil and cement products are included in other items in 1967. Both are now in the summaries.
- Gaps: no railway pay, nothing on Cambodia, nothing on Siam before 1967. See the leads file.

## After the check
- 90 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
