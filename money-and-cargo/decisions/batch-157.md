# Batch 157: China before the Republic, 1876 to 1911

## Sources used
- The Break-up of China (1899), China in Law and Commerce (1905), Railway Enterprise in China (1907) and US Special Consular Reports no. 48 (1911). All are open library scans on archive.org with no "Original from" mark on the pages opened.

## Choices
- The 1905 fare table prints no distance unit and no date. Both fields are empty and each summary says so.
- Fractions (½, ⅕, ¾) are written as decimals in the amount field. The quote keeps the printed form.
- Native ways of moving goods (junk, cart, camel, coolie) are in costs as "everyday price", because no railway charged them.
- The 1898 locomotive department list prints no period. The page before heads the same statistics "Average per month", and the list divided by its engine miles comes close to the monthly per-mile table on the next page, so per_unit is month. The list does not say it is a six-month average. The totals add up (£1,422 + £529 = £1,951).
- The printed coal use on that page (3,681,683 cwts., 54 cwts. per engine mile) cannot be hundredweights for these engines and looks like pounds. No record was made from it.
- Pay rows for 1898 are group totals, not pay per person. Each summary says so.
- Stores, oil and all-in costs fit none of the allowed kinds, so kind is empty.
- The 1911 consular report does not name the year of its figures ("the previous year", "the last year"), so year and fiscal year are empty. Losses are written with a minus sign; the page prints them as losses.
- That report gives two figures for the Shanghai-Nanking shortfall on one page: 1,000,000 and 1,080,000 taels. The second is the record, the first is in the summary.
- Shantung Railway Company 1905 (marks) sits beside ACCT-041-030, which has 1905 revenue in other money. That row converts marks at $0.238: its spending matches, its revenue is one million marks lower. Both are kept.
- The iron ore and coal price at Hanyang (1899 book, page 154) was left out: the page calls the same cargo ore and then coal, and its "one tael (50 cents)" does not make sense.
- No 1910s game note: the 1911 figures carry no year.

## Sites skipped
- brema.suub.uni-bremen.de (German Kiautschou memoranda): a page on the site gave the page fetcher a browser check, so the whole site was left.
- digital.soas.ac.uk (British consular reports): the item page refused the page fetcher (client error), so it was left.
- archive.org item northernchinaval00madr (1912 guide): its search address refused the page fetcher (client error), so the item was left.

## Gaps
- Nothing for the Yunnan line, the first Woosung line or the Chinese Eastern Railway. No rates by cargo and no pay per person.
- Page fetcher check: archive.org item records and text searches for all four sources loaded in it. Two page-image links tried in it (n405 of the 1905 book, n58 of the 1899 book) gave a general server error, not a refusal. All cited page images loaded in the browser.

## After the check
- 85 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
