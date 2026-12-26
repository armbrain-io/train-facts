# Batch 050 - Canada, 1836 to 1899

- Main sources, all read from page images: New Brunswick Railway Commissioners' report for the year ended 31 October 1862; Midland Railway of Canada tariff book in force from 1 January 1882; Statistical Year-book of Canada for 1890 and 1897; Canada Company emigrant guide dated 2 May 1855; a government settlers' guide with wage tables for November 1882; Grand Trunk excursion fares for 1880; American Railroad Journal of 6 March 1845.
- The archive.org scans with ids starting cihm_ are contributed by Canadiana.org (checked on the item record of the Midland book; the others carry the same id style and were not checked one by one).
- Money: the 1862 report prints a $ sign for New Brunswick money, so the currency says "dollars", not "Canadian dollars". The 1855 guide says its travel prices are Halifax currency (5s. to the dollar, or 4s. sterling). Its wage and food pages do not name the money, so those rows say only "shillings and pence" and the summary explains. The 1880 excursion list does not say whose dollars.
- The 1845 journal prints no money sign, so the Champlain and St. Lawrence row has no currency.
- Railway years: the 1862 report year ends 31 October. The yearbooks do not print a year end on the pages used, so fiscal_year_end is empty for them.
- The 1862 staff list has no date of its own; it is filed under the report year. Employees' names were left out of the quotes.
- Local freight per ton-mile for 1862 is not used: 27,891 tons at $1.1462 over 812,466 ton-miles gives 3.93 cents, but the report prints 3.9227.
- Intercolonial money per ton: only years where revenue divided by tons matches the printed average were used (1878, 1882, 1897). In 1887 and 1890 the printed average does not match its own row.
- In the 1882 wage tables a ditto mark stands for "to". Amounts are written "2.00 to 3.00" and marked so the quote check skips them.
- The demurrage amount is printed in words ("two dollars").
- Minden is a flag station; lumber, grain, flour and live stock rates are for car loads the owner loads and unloads.
- "Tons" is left as printed. No source says which ton.
- The builder ran with one extra money mark ("s 6d") for shillings and pence.

## Totals checked

- 1862 report: revenue, locomotive, track and general charge columns and the station tonnage all add up to the printed totals.
- 1890 yearbook: receipts, expenses, freight and miles add up. Passengers add to 11,469,040; it prints 11,469,030. The 1889 receipts add to 39,010,346; it prints 39,010,446 (1889 not used).
- Intercolonial cargo columns for 1877, 1890 and 1897 add up. The 1890 total here is 1,353,417 tons; another page of the same book prints 1,368,819.
- Government railways 1876 parts add to 996,139; it prints 996,138. Eastern Extension 1888 spending parts add to 90,954; it prints 90,955.

## Skipped or unused

- The Midland tariff's Toronto page is printed blank, so there are no Toronto rates.
- The food price list in the 1882-wage settlers' guide has no date, so it was not used.
- Quebec, Montreal, Ottawa and Occidental report of 1878: text shows building costs only.
- A 1937 Canadian Railroad Historical Association bulletin on the Champlain and St. Lawrence has no fares or traffic.
- No site refused the browser and no human check came up. publications.gc.ca puts an "archived" notice before each PDF that must be clicked each time.

## Gaps

- Nothing before 1844. No British Columbia line, no Prince Edward Island line, no furs, no fish.
- No Canadian Pacific freight rate or fare, and no Great Western or Northern accounts of their own.
- No sterling company accounts. No immigrant rail fare; the 1852 steamer deck fare is there for comparison.
- No French-language source was used; time went to the sources above.

## Independent check

- All 100 records were reopened on the page scans. No amount or total was wrong and none was removed; changes are in batch-050-check.csv.
- The metric facts for rates per 100 pounds were 100 times too big (cents labelled as US dollars) and are now in Canadian dollars per tonne.
- The key to the 1882 classes is on printed pages 37 to 39 of the Midland book. "Smalls" is a minimum charge for a small consignment.

## After the check
- All 100 records kept; 41 changed, including seven metric conversions that were 100 times too big. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.

## Second check (recorded as batch 257)
- All 100 records were compared again with the page scans. No amount, year or total was wrong and none was removed.
- WAGE-050-012, 013 and 020 are town and farm pay, so they moved to COST-050-018, 019 and 020. The old IDs are not reused.
- The two 1890 Intercolonial totals are explained: 1,353,417 tons plus the 15,402 tons listed apart for the Eastern Extension line make 1,368,819. After 1890 the Intercolonial figures include that line.
