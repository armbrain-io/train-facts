# Batch 198: Brazil, 1859 to 1895

## Sources used
- Companhia Paulista report to the June 1917 meeting, fold-out table for 1872 to 1916 (São Paulo State archive scan, UNESP railway memory site). Years 1880 to 1895 taken here; batch 156 has 1872 to 1879 and 1910 to 1916.
- Estrada de Ferro D. Pedro II, report for 1888, printed 1889 (open scan on archive.org): yearly accounts, coffee carried, traffic and income in 1888, stores bought, and a table comparing the 1888 tariffs of lines in three provinces.

## Choices
- Money is kept as printed: contos : milréis $ réis (1:234$567 is one conto, 234 milréis, 567 réis). The Paulista report prints the word réis. The D. Pedro II pages print only the $ sign, so the currency there is "$ (as printed)". The 1888 tariff table is in réis: its own footnote says "200 rs. por tonelada e por kilometro".
- Tariff amounts are written with a decimal point (130.0); the page prints a decimal comma (130,0), kept in the quotes.
- The tariff table gives average charges over 1 to 300 km. Rates are marked "published" because the heading calls them tariffs. The passenger lines print no unit, so per_unit is empty there.
- The table is a comparison made by the D. Pedro II railway, not the other lines' own rate books. Small lines are named as the table names them.
- Stores: the report gives a total bill and a quantity. The unit names that quantity; no average price was worked out. Lime, tiles and grease are filed under "repairs" because they went to the track and locomotive divisions.
- The D. Pedro II report does not print "Brazil" as the country; the country facts quote the title page (Rio de Janeiro, national press), as in batch 057.
- Notes that apply to many years (Paulista spending to 1897, D. Pedro II accounts before 1877) were added to the facts file after the build by a small script. Do not rerun the build alone.
- The word check is off only for the salt rows, because "sal" has three letters.

## Totals checked
- Paulista: income minus spending equals the balance in all 16 years. Coffee plus other goods equals the total for 1881 to 1895, except 1888: the parts give 219.486 and the sheet prints 212.486. The printed total is kept and the gap is stated.
- D. Pedro II: income minus running cost equals net income in all 19 years used. The 14 income lines of 1888 add up to the printed total.
- Tariff table: each rate used was checked against the printed percent above or below the D. Pedro II rate.
- Coffee: each year used fits the printed percent change from the year before, except 1875 and 1876. The page prints 16,69 for both, but the quantities give a rise of about 17,4 and a fall of about 14,3. Both summaries say so.
- Paulista income is also listed on page 7 of the inspector's report. It matches the fold-out for 1880 to 1895 except 1887 (2.922:222$683) and 1892 (9.227:635$114). The fold-out figures are kept because the balances add up.
- D. Pedro II page 5 prints a second income series, a little lower than page 14 before 1877, so the summaries say it is not clear what the page 14 figures include.

## Left out
- D. Pedro II 1866: page 14 prints an income of 1.044:714$182, but page 5 shows a much higher income for that year.
- D. Pedro II 1868, 1869 and 1882: digits do not fit the balance as read. 1872 and 1874: batch 156 has these years from another book, with different figures (this report gives 5.766:499$782 income for 1872).
- Coffee in 1872, 1873, 1878, 1880, 1884 and 1886: last digits unclear, or the percent does not fit.
- Average income per ton for 1888 (14$834): it does not fit the page 5 income and weight. Other years with unclear digits were also left out.
- Tariffs for Rezende e Arêas foreign tobacco and Juiz de Fóra a Piau coffee: a misprinted percent and a damaged digit. "As outras da provincia de S. Paulo" (the other lines of the province) names no railway.

## Skipped
- No site refused access and no bot check appeared. One page-finder call was held back by a shared limit and was not repeated. HathiTrust was not opened.

## Gaps
- No pay and no everyday food prices for 1855 to 1895 in this batch. No figures for 1855 to 1858. See leads-198.csv.

## After the check
- 106 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
