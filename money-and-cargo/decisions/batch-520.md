# Batch 520 decisions: Canada, about 1875 (government railway statistics)

133 records: 25 accounts, 72 shipments, 36 fares. All numbers were read on page images on January 1, 2027.

## Source

- Returns: Railway Statistics of Canada, printed 1876 (archive.org item returnsrailwayst00cana; the item record names Queen's University Library as contributor and gives the full title and the 1876 date). The title page (scan n6) was read in the check: Returns. Railway Statistics of Canada, Ottawa, printed by Maclean, Roger & Co., 1876. Country is quoted from the opening table (n8).
- Pages used: 8, 10, 11, 23, 24, 25, 26, 27 and 30 (scan number = printed page + 15).

## Choices

- Year is 1875. Page 8 says the statements were asked for the year ending June 30, 1875, and that two or three companies used other dates without naming them. So fiscal_year_end is empty and the summaries say why.
- Net result is empty because the tables print none.
- Page 23 heads freight as tons of 2,000 lbs. The cargo table on pages 24 and 25 says only "Tons", so its unit is "tons (as printed)".
- Fares printed as fractions are given as decimals (2 53/100 is 2.53); thirds stay as printed. The quote keeps the printed form.
- The page 10 warnings about the passenger and freight counts, the cargo table and the fare table are in the summaries and in facts rows named source_note. Those rows are added by a second script after build.py.
- "All other articles" and total weights are not shipment rows.

## Checks

- Every line of the earnings table adds up, and its four columns and the total match the printed totals to the cent.
- The expense lines add up. The columns match the printed totals, apart from the total column without Midland.
- Cargo lines with full detail add up, except Whitby and Port Perry: the parts make 42,525½, the page prints 42,525¼.
- Two lines have different freight totals on pages 23 and 25: Cobourg, Peterboro' and Marmora (42,184 and 51,176½) and Toronto, Grey and Bruce (128,000 and 127,913). Both are kept as facts.

## Left out

- Smudged figures: Midland total expenses; live stock tons on the Great Western and both parts of the Intercolonial (the head count is used instead); Whitby and Port Perry first class way fare.
- South Eastern (leased, one sum of $5,000), Massawippi Valley (leased), Montreal, Portland and Boston (opened July 1, 1875) and Quebec and Lake St. John (not working).

## Gaps

- No freight rates, pay or fuel costs were found on the pages read. Second class, way and immigrant way fares were seen but not used; see leads-520.csv.
- No site refused access. Other years of the 1870s were not read.

## After the check
- 133 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
