# Batch 265 decisions: Ceylon and Malaya fares and pay (French Indochina, Vietnam, Siam and Burma searched, nothing taken)

## Choices
- Ceylon 1868: fare table on the scanned page of the Ceylon Directory for 1866-68, in force from 1 January 1868. The page prints shillings and pence only, so the money is kept as "s d". The table gives the same Colombo-Kandy fares in both directions. Kaduganawa is spelled as in the table. The Colombo-Kandy distance is printed with a fraction too worn to read (74 and a bit), so no distance is stored. The scan's title page (image n9) prints "The Ceylon Directory ... for 1866-68".
- Ceylon fares and goods rates in the handbook of 1906-7: undated in the book, so the year is empty. Values already in batch 088 from another book (five fares and most goods classes) were left out.
- Ceylon pay 1906: the staff list says "Corrected up to June 30, 1906" and "The figures denote salaries in rupees". It leaves out most people under Rs. 1,000 a year, so it leans to the better paid. Names are left out of the quotes. 1905 head-office pay was left out because the 1906 list repeats it.
- Ceylon pay 1884: the table names no pay period, so per_unit is empty.
- Malaya: fares in Jennings' Guide (Singapore, 1900) are undated, so the year is empty. The 1904 report gives the old and the new fare per mile; both are stored under 1904, with the change date in the class field.
- Two Perak estate pay rows for 1904 are farm pay and sit in costs.
- rate_kind is empty for every rate: the pages do not say published or paid.

## Totals checked
- Ceylon head-office pay: the seven 1884 salaries add to the printed R45,500. (The nine 1905 salaries add to the printed R84,531.)
- Perak fares: every single fare equals miles times 8, 5 and 3 cents, and every return is one and a half singles, which settled faint digits. The 1904 report gives the same 8, 5 and 3 cents.

## Skipped or not reached
- No site refused the browser. Some archive.org search addresses were too long for the page fetcher; they were shortened or dropped.
- Cornell's catalogue page for the 1923 guide to the Federated Malay States shows no link to a scan.
- hkintexts.histsyn.com is typed machine text and was not used. HathiTrust results were not opened.
- The FMS labour report for 1904 says railway pay is in its appendices M, N and O; the scan has M (public works, folded sheet) but no N or O on the pages opened.
- The Bangkok guide of 1927 on archive.org: its text search shows no railway fares.
- The text search inside "The Kingdom of Siam" (1904) failed with a server error.

## Gaps
- Nothing for French Indochina, Vietnam, Siam or Burma, and nothing after 1906.

## Independent check
- All 110 records compared with the page images; no amount changed and nothing removed. Fixes are in batch-265-check.csv.

## After the check
- 110 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
