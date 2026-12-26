# Batch 287: Japan, railway pay and passenger fares, 1872 to 1970

- Result: 9 fares, 24 freight rates and 38 everyday prices, all from 1952 and 1966. No railway pay record was found on a page that could be read, so the main gap of this batch (pay by job) is still open. Nothing was recorded for 1872-1951 or 1953-1965.
- Site refused: dl.ndl.go.jp (National Diet Library Digital Collections) answered error 429 (too many requests) on 26 December 2026 for two page images of item 1444295. Its search page also came up empty. The site was left alone after that. No number from it was used, and the library's catalogue entries are in the leads file.
- Page not loaded: jahis.law.nagoya-u.ac.jp (1951 fares law) gave a connection timeout. Its page summary describes the bill as submitted, not as passed, so check the passed law first.
- 1966 law: the start clause was read ("in force from the day after it was published", published 4 March 1966). The table runs to 3,000 km; six distances were taken. Goods classes are only numbered on the page.
- The same 1966 law changes the ordinary fare per kilometer (3 yen 65 sen and 1 yen 80 sen, with the break point moved to 400 km). These were not recorded, because the amending words do not print what the amounts are for or the unit. The full article would have to be read first.
- Tokyo prices 1952: table 114, retail prices for financial year 1952 (April 1952 to March 1953). April prices were taken. The title and the year are on the facing page (file page 9). The survey changed the brand of some items in August and December 1952, after the figures used.
- Ditto marks in the unit column: the per-unit quote is the printed line above that the mark repeats.
- The electric car fare of 1952 carries no operator name, so the railroad field is empty. The bus fare is filed as an everyday price.
- Prices that were hard to read (margarine, umbrella) were left out. There are no totals to check in these tables.
- Building: a small wrapper outside the repo accepts Japanese quotes for names and Japanese-era years (Showa 41 = 1966, Showa 27 = 1952). Amounts and distances were still checked by the normal script.
- Second check: all 71 records were compared with the pages again. No amount was wrong. The port 大畠 is now spelled Obatake, as in batch 101. Summaries now say that the ferry fares are not train fares and that the freight rates are legal rates.
- Terms: the House of Representatives site allows quoting and reprinting with the source named. The Tokyo statistics site has no open licence: it allows quoting and other uses that copyright law permits, and bars other copying without permission. Only single figures and short quotes are kept here.

## After the check
- 71 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
