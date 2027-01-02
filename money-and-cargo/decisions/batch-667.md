# Batch 667 decisions: Canada, year ended June 30, 1891 (government railway statistics)

104 records: 21 accounts and 83 shipments. All numbers were read on page images on January 2, 2027.

## Source

- Railway Statistics of Canada, 1891, Sessional Paper No. 9B, printed 1892 (archive.org item sessional9a10as1892cana, contributed by the University of Ottawa law library). The details page names no licence, HathiTrust or "Original from".
- Title page is scan n200, report letter n202 and n203. Tables used: n227 and n228 (operations), n231 and n232 (freight by kind), n235 (earnings), n238 (operating expenses).

## Choices

- Year is the year the accounts ended: 1891, year to June 30.
- The right-hand page of the freight table (n232) is headed "Year ended 30th June, 1889". It is dated 1891 here because the report covers the year to June 30, 1891 (n202) and its total tons match the 1891 operations table on n228 for every line except two. Each shipment has a facts row with the 1889 heading.
- Names are as on the earnings table (n235). Other tables print small variants, and the quotes keep them.
- Lines bracketed with the Canadian Pacific and the Grand Trunk are one row, as printed.
- Net result is the printed net earnings, with the printed minus sign for a loss.
- Freight by kind is in "Tons" as printed. Only the operations table says tons of 2,000 lbs.
- Extra facts rows are added by a second script after build.py. Do not rerun build.py alone.
- No row for all Canada in 1891, because batch 613 has one.

## Checks

- For all 21 lines the earnings parts add up to the printed gross, and gross less expenses gives the printed net, to the cent.
- Freight by kind adds up to the printed total for all 22 lines read, and every column adds up to the "Carried forward" figure on n231 and n232.
- Two lines differ between tables: Brantford, Waterloo and Lake Erie 5,250 and 5,220 tons; Drummond County 55,000 and 55,045 tons. Both figures are kept.

## Left out

- Cargo entries under 720 tons, and "all other articles" except where a remark names coal or coal oil.
- Flour barrels of the Central Ontario (last digit unclear) and firewood cords of the Brantford line (printed "1.600").
- Grand Trunk barrels, bushels and head count, which were not read close up. Its tons were checked by adding up.
- Grand Trunk accounts: its earnings are on n236, which was not opened.

## Gaps

- Lines 22 to 56 of the tables (n229, n230, n233, n234, n236, n237, n239) are not recorded; see leads-667.csv.
- No freight rates, fares, pay or everyday prices on the pages opened. The years 1892 to 1900 are still thin.
- No site refused access. One full-text search address for the 1901 volume failed once; its other server worked.

## After the check
- 104 records kept, none removed; 1 quote fix. `tools/build.py` must not be rerun for this batch from the old data file.
