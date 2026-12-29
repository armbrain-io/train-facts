# Batch 107 - Ireland, best unused leads

- 87 records. Sources: the 1868 commission report on Irish railways (page images), the farm labourers report for 1914 (page images), a 2019 University College Cork thesis that quotes company minutes, pay awards and newspapers for 1922 to 1924, and two papers of the Irish economic research institute (1962 and 1985) that quote CIE reports.
- Split years are filed under the ending year: 1961/62 is 1962.
- Money: British pounds, shillings and pence up to 1924. The 1962 and 1985 papers print only "£" and "pence" and never say Irish pounds, so the currency is written "£ (as printed)" and "pence (as printed)". Both papers are about Ireland.
- Freight income per ton-mile: rate_kind is empty because the tables do not say "average" for it. The cattle table does.
- Distances beside CIE rates are average hauls. Distances in the 1868 rows are bands.
- Yearly CIE tables leave out traffic taken over from the Great Northern Railway in 1958. The 1962 tables 12, 13 and 15 are not marked that way, and their figures are higher, so 1962 rows are not fully comparable with 1960.
- The 1922 and 1924 wage tables often do not say "a week". per_unit is empty there.
- Thesis pay figures are second-hand: the minutes and newspapers themselves were not seen.
- Farm pay for 1914 is printed as a range. The amount field holds the lower end and the summary gives both.

## Totals checked
- Table 13 adds up (1,888). Table 15 adds up on both sides (10,017 and 8,424). Table 12 receipts add up; its tons add to 2,371 against a printed 2,372.
- Merchandise, minerals and coal add up to Table 14 within 1 for every year from 1952 to 1960.
- Income divided by ton-miles gives the printed pence within 0.02 for every freight row used. Cattle and passenger rows used also agree.
- Coal 1961: printed haul of 68.7 miles does not fit its own tons and ton-miles (40.4). Cattle 1959: number times haul does not fit the printed cattle miles. Neither row is used.
- Coal after 1958 is left out: the paper warns those figures are likely to be in error.
- Table 8.4: columns 1968, 1973 and 1980 add up to their totals. 1960 figures are left out because the page before calls the 1960 totals estimated.
- Table A6.1 heads its ton-mile column in thousands, which cannot be right (it fits millions). The column is quoted but not used.
- 1868 Table MM: Irish less Belgian charge gives the printed difference in every row used.

## Left out
- Thesis Table 9.13 (Cork pay 1922): its source is the strike committee's demands. Table 5.3 (Derry) holds proposed rates. Both are in leads-107.csv.

## Sites skipped
- oireachtas.ie, irishstatutebook.ie, HathiTrust and trenidicarta.it: not opened. archive.oireachtas.ie was also left alone, because it belongs to the same site.
- opac.oireachtas.ie: only seen in search results, not opened.
- The page fetcher labelled its thesis text a stored copy. The live thesis opened normally in the browser and all figures were read there.
- No site refused or showed a human check.

## Gaps
- Nothing new for 1834 to 1867, the 1930s or 1940s, or after 1980.

- archive.oireachtas.ie was not opened in this batch and is not to be opened in later ones: it is part of oireachtas.ie, which showed a human check.

## Independent check
- All 87 records kept. All cited pages were reopened and every number matched. Changes were to money labels, 1962 comparability notes, second-hand pay labels and a few quotes: see batch-107-check.csv.
- The 1868 charges include terminal charges (Table LL). Cleaners' pay in 1922 rests partly on a strike committee's demands, though the columns used are headed "award".

## After the check
- 87 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 5 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
