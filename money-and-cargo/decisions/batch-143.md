# Batch 143 - Barbados 1911 to 1932, Martinique (undated, book cataloged 1880); nothing found for the Dominican Republic or Haiti

## Choices
- Barbados rows come from the British Colonial Office annual reports scanned on archive.org. These are Google scans; the pages opened carry only a "Digitized by Google" or "Hosted by Google" mark, with no "Original from" line, so they were used.
- Two sets of years are printed. Passengers and goods are printed by calendar-style year (1927, 1928, ...), money by report year (1929-30, 1930-31, 1931-32). They are kept as separate account rows and never mixed. fiscal_year_end is empty: the railway pages print no closing date.
- Railway spending includes "extraordinary outlay", so no profit or loss was worked out. The yearly "provision" sums are budgets and were left out.
- Goods are printed as T. C. Q. (tons, hundredweights, quarters) up to 1930 and whole tons for 1931. The printed form is kept.
- The reports print pounds, shillings and pence for some pay and $ for other pay. Page 29 of the 1931-32 report says the banks issue a paper dollar fixed at $4.80 to the pound sterling; the pay lines print only "$", so the currency stays "$ (as printed)" and the rate is kept as a summary_note fact.
- Harbour, farm and craft pay and the bus fare are everyday prices, not railway wages or fares.
- The name "Barbados Government Railway" is cited from the 1919-20 report; the later reports only say "the railway".
- Martinique: the 1880 book argues for a railway that did not yet exist. Only the boat freight and loading charges it describes as in force were used. Its proposed rail rates, cost estimates and traffic forecasts were left out, and so were its figures for lines in France.

## Checks
- Goods totals for 1927, 1928, 1929, 1930 and 1931 add up.
- Sugar for 1930: 15,675 tons in the 1930-31 report, 15,679 in the 1931-32 report. The totals only work with 15,675, which is used. 15,679 is kept as a quantity_conflicting fact.
- Live stock in the 1931-32 report (109 for 1930, 171 for 1929) equals the sum of the animals in the earlier tables, dogs included.
- Receipts of 9,904 pounds are printed for "1912" in one report and "1911-12" in the next. One row, year 1912, says so.
- The 1914-15 report says receipts rose "again to the figure for 1912-13" but prints 8,890 against 7,984. Both noted.
- Line length: 28 miles in 1919-20, 24 miles from 1929-30.
- The page fetcher cannot read page pictures (server error); it did read the item records and word-search results of the same items. Word search was used only to find pages. Some page loads from archive.org broke off and worked on a second try.

## Skipped
- digital.csic.es (statistics of Dominican railways): the site's bot check denied the page fetcher. Not opened, no copy used.
- hathitrust.org: not opened ("Railways of Central America and the West Indies", 1925, is there). No copy used.
- westindiacommittee.org (Circular 1886-1897) and the file haitien188_0.pdf on manioc.org: client error, skipped.
- core.ac.uk: not opened.
- italianlegacyrden.academiadominicanahistoria.org.do: did not answer in the browser on three tries (connection timeout, not a refusal). See leads.
- Legier 1905 on Martinique and Guadeloupe: the PDF did not load in the browser on two tries. See leads.

## Gaps
- Dominican Republic and Haiti: no page with railway rates, fares, pay, accounts or tonnage could be opened and read. "Santo Domingo: a country with a future" (1918) was word-searched and one railway page read: no charges found. The Haiti receiver's report for 1926-27 was word-searched; its railway pages deal with subsidy and did not load. The World Bank and US State Department pages looked at hold no railway figures.
- No railway fares or freight rates for any of the four. Fares for Barbados appear only in undated local-history articles.

## After the check
- 88 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
