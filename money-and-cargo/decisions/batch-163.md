# Batch 163: unusual cargo, worldwide

Read on December 25, 2026. All cited pages were opened in the browser. The page fetcher also opened the Tasmanian paper and the UK Parliament pages.

## Sources used
- Parliament of Tasmania, 1896 Session II, No. 36: package, horse and parcel rates (pages 16, 21, 24, 25). Batch 150 used other pages of the same paper.
- Canada, Express Statistics for 1933 and 1958 (publications.gc.ca). The site first shows an "archived" notice with a "Continue to publication" button, and the page number in the link is lost on the way. For the page fetcher only that notice came back, so all figures come from the scans.
- UK Parliament debates (Hansard), official site: short questions and answers from 1893 to 1973.

## Choices
- The 1896 tables carry no date. They are dated by the covering letter of July 2, 1896. Page 7 says they were compiled "from the latest available sources", so a rate in another colony could be a little older. rate_kind is empty because the page does not call the rates published or paid.
- "_words" is set on the 1896 table rows only because shillings and pence are printed in separate columns ("1 6" for 1s 6d), and on the Canadian National 1933 row because the loss is printed "Dr." without a sign.
- Horse and parcel rates in Tasmania for 200 miles and more were left out, as in batch 150.
- The other colonies' railways are named only by colony in the table.
- In Hansard, a rate named by a member of Parliament and not confirmed by the minister is marked as such in the summary (Dingle 1901, milk 1893).
- The 1893 milk question gives two figures for the new churn rate, 1s 7⅛d and 1s 7⅝d. The first is used and the second is kept as its own fact.
- 1889 and 1892 fish "brought inland" from Milford was left out: the answer does not say it went by rail.
- Butter from Ennis to Cork, 1893 (16s 5d a ton) was left out: the page body does not name the country. It is in the leads.
- Canadian amounts: "$ (as printed)" for 1933 and "dollars (as printed)" for 1958. Operating cost is the printed "Operating expenses"; the share paid to railways ("express privileges") is a separate line and is in the summary.
- 1933 net result is "Net corporate income". The Railway Express Agency has none printed for 1933 or 1958, so the field is empty.
- Country quotes for Hansard pages use words of the debate that name a place. For the two milk rows the place is the constituency of the member asking, "(Wilts, Devizes)", which is the weakest of them.

## Totals checked
- 1933 gross receipts and operating expenses: the four companies add up to the printed totals. The income lines were recomputed for each company and agree.
- 1933 text page gives net corporate income of $122,338; the table total is 122,496.12. Not used.
- 1958 gross receipts: the five companies add up to 86,558,161. Net income lines agree.
- Parcel post 1896-97 and 1897-98: railway share plus Post Office share equals the total in both years.

## Skipped
- paperspast and other natlib.govt.nz hosts, gazette.howison.co.nz, victorianrailways.net, irishstatutebook.ie, core.ac.uk, abs.gov.au, HathiTrust: not used, following earlier batches. irishstatutebook.ie (1930 No. 5) was fetched once by the page fetcher before this was noticed. Nothing from it was used.
- Central American port study (CEPAL) and the 1931 milk tank bulletin: page fetcher summaries show no railway rates or railway tons.
- Express Statistics 1919: page 2 of the report is missing from the file and the scan is faint.

## Gaps
No new figures for ice, circus or theatre trains, bees, corpses, flowers or silk. Nothing before 1893.

## Independent check, December 25, 2026
All 64 records were compared again with the cited pages. No amount was wrong and no record was removed. Quotes, page links, summaries and game notes were corrected; see batch-163-check.csv.

## After the check
- 64 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
