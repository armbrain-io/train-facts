# Batch 119 - China, 1911 to 1949 (thin decades)

## Sources
- Fifth Report on Progress in Manchuria to 1936, South Manchuria Railway Company, Dairen, July 1936 (archive.org). The title page has a Brooklyn College Library stamp and no Google or HathiTrust mark on the pages opened. Each scan image shows two book pages.
- Statistical yearbook of the Chinese Ministry of Communications for year 34 of the Republic (1945), in Chinese. The scan names the National Library of China as its source and is hosted openly on Wikimedia Commons.
- The page fetcher opened the archive.org record and text search. It answered "url not found" for every Wikimedia Commons address, with no refusal; the browser opened the same file normally, and all numbers were read there.

## Choices
- Money as printed: yen (¥) for the South Manchuria Railway, Manchoukuo yuan and fen for the State Railways, yuan (元) for 1945. Nothing converted.
- Manchuria is entered as "China (Manchuria)", because the cover names only Manchuria.
- South Manchuria Railway years carry the printed fiscal year. The text on page 68 shows that "1933" ends on 31 March 1934. Batch 103 names the same years by the year they end in, so its 1913 is this report's 1912.
- Fiscal 1912, 1913, 1916, 1917 and 1919 were left out: batches 041 and 103 already hold them or a row with the same year label. The 1919 figures here agree with batch 041.
- The two freight rate tables print no date. Year is empty and the summary gives the handover date of the line, 23 March 1935.
- "Kilo-ton" is kept as printed. The report does not explain it; it may mean one ton carried one kilometer.
- The State Railways freight column is headed "Kgs." and cannot be kilograms, so no unit is given.
- 1945 rates and fares are income divided by traffic. The yearbook itself calls them average charges, so rates are marked "average".
- Rate fields for the 1945 kinds of goods come from page 34, where the numbers are in Chinese numerals. The digits were checked against the tables on pages 52 and 53 for animal products, manufactures, government goods and the lines' own materials.
- A wrapper outside the repo adds a small dictionary (English names and Chinese numerals to the Chinese words on the page) to the build check. "_words" is not used. The tool is unchanged.

## Totals checked
- South Manchuria Railway: receipts minus expenditures equal the balance, except 1920 (90 yen off), 1934 (1,000 yen off; the text on page 68 suggests a misprint in the receipts) and one yen in 1921, 1928 and 1931.
- Cargo of fiscal 1935 adds up to the printed total and grand total.
- 1945: passengers by month and by line, tons by line for 1945 and 1944, and kilometers all add up. Coal, salt and wheat by line add up. Income divided by traffic gives the printed 30.43 and 5.73.
- Iron products in the Hsinking-Harbin table: the printed difference does not match the two rates, so the row was not used.

## Skipped or not reached
- Yearbook of the Tientsin-Pukow Railway (1930s): only two pages of portraits were seen before the page budget ran out. No data taken.
- China Year Book 1935 on archive.org: not opened.
- A mirror of Wikimedia Commons came up in search and was used only to learn the file's catalogue entry.
- No site refused the browser and no CAPTCHA was met. One archive.org list search was refused by the fetcher for being too long.

## Gaps
- No wages, costs or everyday prices in this batch.
- China proper in the 1920s and 1930s is still thin; see leads-119.csv.

## Check (second reader)
- All 87 records were compared with the scans: 87 kept, none removed. No amount already in the files was wrong. Changes are in batch-119-check.csv.
- Passenger receipts for each of the three lines in 1945 and 1944 were added from page 32 of the yearbook (PDF page 47). The columns add up to the printed totals.
- The yearbook's 1944 average fare of 1.04 yuan does not match its own totals (967,992,849.16 yuan and 880,455,157 passenger-kilometers give about 1.10). The printed figure is kept and the summaries say so.
- The note under the monthly freight table on page 39 (October to December) is now in the summaries.
- Only fiscal 1933 has a printed closing date (31 March 1934). The other year ends are worked out from it and worded that way.
- The 1945 goods, line and month tables print no year on their own pages; the year comes from the title page.
- The South Manchuria report does not say which kind of ton it uses.

## After the check
- 87 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
