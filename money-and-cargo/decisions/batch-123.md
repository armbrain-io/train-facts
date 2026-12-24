# Batch 123 - Vietnam, Cambodia, Thailand and South Korea, 1950 to 2026

## What was used

- World Bank, project report on the State Railway of Thailand, July 1955: freight by cargo, rates, fares and results for 1950 to 1954.
- World Bank, Fourth Railway Project, Thailand, April 1973: accounts for 1967 to 1972.
- World Bank, Second Railway Project, Korea, November 1967: freight by cargo 1955 to 1966, accounts 1962 to 1966, average fares and rates.
- World Bank, Report of Economic Mission to Cambodia, statistical appendix, October 1970: Royal Cambodian Railways traffic, receipts and accounts, 1955 to 1968.
- JICA (Japanese aid agency), VITRANSS 2 railway report, May 2010: Vietnam Railways income, costs and freight by line, 1996 and 2000 to 2006.

## Choices

- Money: Thai figures are in baht (the 1955 report prints "bahts"), Korean ones in won. The 1955 report gives its Thai freight and fare yields only in US cents, so they stay in US cents.
- "Yield" figures and average receipts are not printed tariffs. rate_kind is "average" only where the page says average.
- The 1955 report never says which ton it uses, so the unit is "tons". The Korean report's equivalents page lists a metric ton (2,205 lb), but its tables print only "tons", so the unit is "million tons".
- Forecast and budget columns (Korea "Appraisal Forecast", Thailand 1973 to 1977) are left out. Thailand 1972 is used because the table heads it "Actual". The notes to that table (page image 95) call the 1972 figures provisional; the summary says so.
- The three Korean class fares have no year on the page; the year is left empty.
- Korean figures are printed to one decimal of a million tons, so small cargo is coarse.
- `tools/build.py` was not changed, but its list of money words has no baht, won, riel or dong. The data file adds those words for this run only, so that the check "the quote shows the money" can pass on real quotes. The other checks ran as they are.

## Checks and mismatches

- Thailand 1950, 1952 and 1954: both cargo pages add up to their printed subtotals. The grand totals: 1954 matches; 1950 is printed 810 tons above the sum of its parts (2,070,094 against 2,069,284); 1952 is printed 2,182 tons above (2,430,573 against 2,428,391).
- The last digits of marl for 1954 (340,4?4) are blurred on the scan, so 1953 is used.
- Thailand 1967 to 1972: revenue, expenses and net income add up in every year used.
- Korea: every cargo column except 1958 adds up. The commercial total for 1966 is 20.1 in Table 6 and 20.3 in Table 5, for 1965 it is 18.8 and 18.9, and for 1958 it is 7.9 and 7.3 (the cargo lines add up to 7.4); none of these totals is used as a record on its own. Accounts add up for all five years.
- Cambodia: accounts add up for 1965 to 1968. Freight receipts for 1968 are 56.3 million riels in Table 9.10 and 56.9 in Table 9.5; the accounts row uses 56.3 and the summary names the other. The 1965 average for ordinary freight is printed 0.76; dividing the printed receipts by ton-km gives 0.77.
- Cambodia losses are printed in brackets; the rows carry a minus sign, and those three rows have the quote check switched off ("_words").
- Vietnam: income adds up, except 2005, which is printed 0.1 above its parts. Expenses add up for 2002 to 2006. For 1996 the ten lines add up to 895.8 against 869.2 printed; the gap equals the revenue tax line (26.6). The table mixes commas and dots as decimal marks; quotes keep them. Freight by line for 2000 and 2006 is 1 or 2 thousand tons off its printed subtotal.

## Sources to know about

- The Korean and Cambodian World Bank covers say "prepared for use within the Bank" and "may not be published". Both are stamped "Public Disclosure Authorized", and the Bank itself has them on its open documents site, so they are used here. The checker opened all four World Bank covers: each carries that disclosure stamp, and the dates match. The cover of the Vietnam report was not opened.

## Skipped

- adb.org, file 37269-013-pr-en_1.pdf: the page fetcher got a client error; not opened any other way.
- ir.ide.go.jp, Cambodia study: the page fetcher was sent on to a storage address with a short-lived key; not followed.
- World Bank PDFs answer "500" when ?n=2 is added; plain links with #page= work.

## Gaps

- No wages by job and no everyday prices were found. Nothing after 2006, and nothing for South Korea after 1967; see leads-123.csv.

## After the check
- 92 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
