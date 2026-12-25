# Batch 137 - China outside Manchuria, 1911 to 1937

## Sources
- China, a Commercial and Industrial Handbook, US Department of Commerce, 1926 (University of Illinois scan on archive.org). New pages used: 318, 499, 500, 530, 531, 533, 534, 713, 714.
- The China Year Book 1935, printed in Shanghai (archive.org). Pages used: 50, 224, 235, 236, 239. The upload names no library. The title page, preface, contents and all pages used were seen and carry no Google or HathiTrust mark.
- The page fetcher opened both archive.org records and their text searches. All numbers were read on the page images in the browser.
- Page images sometimes came cut off from one of archive.org's own servers and loaded whole on the next try or from its other server. This was a transfer fault, not a refusal. Links in the files use the normal archive.org address.

## Choices
- Money as printed: "Chinese currency ($)", "Mexican dollars", "silver dollars", "tael cents", and "dollars ($)" where only the sign is printed. Nothing converted.
- The 1926 handbook gives no date for its rates, fares and road costs, so year is empty.
- The freight table by class does not say "published" or "paid", so rate_kind is empty. Only 100 and 500 miles were taken, all four classes for two lines and classes 1 and 4 for two others.
- Cheng-Tai classes 3 and 4 were left out: class 4 is printed above class 3 (9.975 and 9.713), which looks like a misprint.
- Shanghai to Nanking in three classes and Shanghai to Hangchow third class were left out: same amounts as the 1921 timetable fares in batch 041. The Ningpo-Paikuan row was left out because the table heads it "Shanghai to".
- The table of passenger fares does not say which railway serves Soochow, so the railroad is empty there.
- 1932 net_result is the printed final balance for the year, after income debits and credits. 1922 net_result is revenue less operating expenses, as printed. The two are not comparable.
- "_words" is used only for 1932 losses, printed as "(—)", and for amounts printed without a leading zero (four fares and one mule cost).
- Coal mine pay is under costs as an everyday price. The Fushun mine was left out (Manchuria).
- The Yunnan Railway row on page 239 was not used: its printed total does not fit its parts.

## Totals checked
- 1933 traffic: all five columns add up to the printed totals.
- 1932 accounts: all lines and all columns add up, except Peiping-Hankow net operating revenue, printed 10,402,385.98 where revenue less expenses gives 10,402,835.98 (two digits swapped).
- 1934 traffic: the lines do not add up to the printed totals. Lines less total: passengers +283,292, freight -532,587, passenger revenue -398,790, freight revenue +1,000, total revenue +2,035,901. Digits were checked on an enlarged image. Only six lines were taken and no 1934 total.
- 1922: revenue less expenses matches the printed net to within one dollar, except Shanghai-Hangchow-Ningpo (printed 479,396, works out at 419,396; net left empty). Chuchow-Pingsiang was not used: its printed ratio of 136 does not fit its figures.

## Gaps
- No railway pay by job, no rail tie price and no locomotive coal price were found in the pages read.
- Nothing new for 1911 to 1921 or for 1935 to 1937.

## Skipped
- No site refused the browser or the fetcher, and no CAPTCHA was met. A web search listed copies of Chinese library scans on other sites; none was opened.

## After the check
- 103 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
