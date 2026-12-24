# Batch 120 - Brazil, thin decades (1889 to 1909, 1970s, 1990 to 2019)

## Sources
- Companhia Paulista reports of June 1902 and June 1909, and the Sorocabana Railway report for 1908, all scans on the UNESP railway memory site. Title pages were opened to fix the dates.
- World Bank completion report on the Second Railway Project (RFFSA, 1974-1978 columns marked Actual). The title page, opened by the checker, prints audit report no. 6295, June 20, 1986. It is stamped both "For official use only" and "Public Disclosure Authorized", so it is a released document.
- ANTT yearly report for 2008, chapter on the Vitória a Minas railway.
- All five files were also opened with the page fetcher, with no refusal.

## Choices
- Money as printed: réis and milréis (contos:milréis$réis), 1975 Cr$ for RFFSA, R$ thousand for Vitória a Minas. Nothing was converted.
- The RFFSA table is in constant 1975 cruzeiros, worked out by the World Bank. Those rows say so and are not the money of the day. The forecast columns, and 1982, which is marked Estimate, were not used.
- The two Paulista distance scales for coffee have no year, because the pages read give no starting date.
- The covers name São Paulo, not Brazil. The 1902 Paulista report names Brazil on printed page 10, and its country quotes use that line. The Vitória a Minas report names the line, not the country. The country quotes show those names.
- Handwritten corrections in red ink and pencil on the Sorocabana scan were ignored; only printed figures were used.
- The Sorocabana timber rate is printed "per ton". The page does not say whether it is per kilometer, and the summary says so.

## Checks and mismatches
- Paulista: receipts minus expenses equal the printed balance in all eight years. A line on the scan crosses the 1905 row; the subtraction confirms the reading.
- Sorocabana 1908: the expense lines and the balance add up to the printed total.
- Sorocabana passenger averages: receipts divided by kilometers match for 1906-1908 but not for 1903-1905 (for example 73,3 against a printed 70,2 in first class in 1903), so 1903-1905 were left out.
- Sorocabana goods averages: 1903 does not match its own receipts (172,3 against 168,3) and 1906 is printed as 151,7 in one table and 151,0 in the other. Both years were left out of the rates, and the 1903 goods receipts were left out of the accounts.
- Sorocabana goods tons for 1907 are 412.155 in one table and 412.158 in the other. The row says so.
- Sorocabana balances for 1903-1907 are partly hidden by a fold, so net_result is filled only for 1908.
- The average cost of coal in the first half of 1908 fits only when the stock left from 1907 is included.
- RFFSA: revenue and cost lines add up to the printed totals within 0.1 in all five years. The freight average matches receipts divided by ton-km. The 1974 inter-city passenger average (30.4) does not match (50.4), so it was left out.
- Vitória a Minas 2007: the chart slices add up to 136.603 thousand tonnes against a printed 136.604,5.

## Skipped or not reached
- The World Bank server gave error 500 on two loads. This was an error, not a refusal, and the same file opened on other loads.
- No site refused, and no CAPTCHA was met.

## Gaps
- No wages were found. The 1990s, 2010s, 1889-1897 and 1902-1903 accounts are still missing. See leads-120.csv.

## Independent check
- All 94 records were reopened on their sources; all are kept. Changes are in batch-120-check.csv.
- Sorocabana: the income and expense table disagrees with the other two tables on the sheet for 1903 (costs) and 1904 (receipts and costs). Both versions are kept.
- Paulista new coffee scale: a movable surcharge (taxa movel) seems to come on top. The scale gives 47$055 for the 467 km example that the report prices at 54$120.
- RFFSA money now reads "constant 1975 cruzeiros" in the currency field.

## After the check
- 94 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
