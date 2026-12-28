# Batch 392 decisions

- Asked for: thin decades of Thailand, Vietnam and the Philippines. Found: only the Philippines, 2020 to 2023. Thailand and Vietnam have no new rows here. This falls well short of the target of about 80 records.
- Sources: two sets of notes to the financial statements of the Light Rail Transit Authority, the government company that runs Line 2 in Manila (2021 with 2020, and 2023 with 2022). No terms of use are printed on the pages opened; the checker looked on the website's privacy policy page and in a site search: no terms of use or copyright notice was found. The government-wide footer at the bottom of the page did not load, so its wording was not seen. Philippine law gives government works no copyright, but it is reported to ask for the agency's approval before such works are exploited for profit; the law's own text was not read.
- Money: the pages print "P" and no currency name on the pages read, so the currency is "P (as printed)".
- Years are calendar years. The 2021 notes print the year ends for 2021 and 2020; the 2023 notes were not seen to print one, so it is empty for 2022 and 2023.
- operating_cost and net_result are empty: the pages read give cost groups, not one total for operating cost or the final result.
- Table totals: income, direct costs, taxes and insurance, fuel and supplies, utilities, and repairs for 2020, 2022 and 2023 agree with the printed totals. Repairs for 2021 do not: the lines add to 14,291,463, the page prints 14,291,263.
- The 2023 notes call rail revenue "175 percent higher" than 2022; their own figures show about 75 percent more. The summary says so.
- The notes also say Line 2 carries an estimated 200,000 passengers a day. That does not fit the yearly counts, so it is not used.
- Zero lines (train repairs 2020, railway repairs 2022, water 2023) are not rows.
- Links: page numbers were read in the PDF viewer, where PDF page = printed page minus 10. The checker loaded all 12 exact stored links; each opens on the right page.
- The build script does not know "P229.96" as money, so it was run through a small wrapper.

## Skipped
- nso.go.th (Thai statistics office): an earlier batch met a bot check there, so it was not opened. seadelt.net only links to that site for the Siam 1929-30 yearbook.
- 1971 Philippine Yearbook (seadelt.net, ID 479): page carries a "Digitized by Google" mark; not used, as in batch 244.
- 2019 Philippine Statistical Yearbook: the statistics office "reserves exclusive right to reproduce this publication"; not used.
- 1977 Philippine Statistical Yearbook (ID 498): transport tables on printed pages 355 to 379 that were opened are not about rail. A summary table has first-quarter rail traffic for 1975 and 1976, seen only through the page reader, so not used.
- Note on the trade of Indochina 1897-1901 (ID 255): the pages opened hold foreign trade only.
- Siam trade report for 1901 (ID 277): the page reader found no railway receipts, rates or pay.
- seadelt.net IDs 361 and 599 (file): client error; not opened by any other route.
- jica.go.jp evaluation of the Philippine commuter line: sent the reader to a maintenance page.
- archive.org, The Kingdom of Siam (1904): word search still fails; pages not opened. Directory and Chronicle 1920: its record says the scans come from Google Books via a US university; not used.
- Philstar news article on Philippine National Railways 2022: its copyright notice could not be read, so not used.

## After the check
- 35 records kept, none removed, and listed in reuse-terms.csv (government work: approval needed before use for profit). `tools/build.py` must not be rerun for this batch from the old data file.
