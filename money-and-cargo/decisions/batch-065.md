# Batch 065 - Turkey and the Ottoman lands, Persia/Iran and the Middle East, 1856 to today

See the CSV files for the records.

## Sources used
- Austrian trade report on the Ottoman Empire, Vienna 1903, in German (archive.org, scan from the University of Toronto): freight rates, camel rates, line receipts, wheat, farm pay.
- Baedeker's The Mediterranean, 1911: fares. This is typed text on Project Gutenberg, not a scan.
- US handbook on Turkey, 1926 (archive.org, scan from the University of Illinois): pay only. Batch 060 had already used its Smyrna-Aidin accounts for 1924.
- Bulletin of Current Statistics of Palestine, December 1936, and Iraq's Statistical Pocket Book 1960-1970 (University of Exeter scans).
- A Survey of Palestine, volume II, 1946 (scan on bjpa.org of the American Jewish Committee Library copy).
- Bank of Israel annual reports for 1955, 1961, 1965 and 1974 (the bank's own site).
- West German Federal Statistical Office country reports on Iran (1967), Syria (1969), Turkey (1975) and Jordan (1980), from the German statistical offices' shared library.

## Money
- Ottoman rows use francs, Turkish pounds (L. t.), piastres or para, as printed. A piastre was not one fixed value: the Haifa line counted 96 to the Turkish pound and the Jaffa line 108. Some price tables in the 1903 report use 100 and others 110.
- Palestine pounds and mils, Israeli pounds and prutot, Iranian rials, Iraqi dinars, Jordanian fils, Turkish lira and kuruş are kept as printed. Nothing was converted between currencies.

## Choices
- Split financial years stay as printed (such as 1960/61), not turned into the ending year.
- Rates, farm pay and pork price in the 1903 report, the 1911 fares and the 1926 pay are not dated by their pages, so year is empty.
- Where a price is a range, the amount is the low end and the summary gives the range. For farm pay the two ends are separate rows.
- Fares printed with ½ are written as .5.
- Camel and mule carriage is under costs, not rates, because no railway is involved.
- Palestine has two sets of accounts in one survey: working cost only (chapter 20) and all spending (chapter 14). Both are kept, for different years, and must not be mixed.
- The 1935 and 1936 Palestine account rows cover January to October only.
- The text of the 1936 bulletin has a blurred tonnage; the clear total in its cargo table (771,177) was used.
- The operating deficit, not the total loss, is the net result for Israel. Deficits are printed without a minus sign; the minus was added.
- Beirut to Damascus: only the lower fare is a row, because "110 pias. 10" was not explained on the pages read.
- Syria, Jordan and Turkey (1960s and 1970s) account rows hold traffic only; no money was printed on those pages. They name no company.
- The build ran through a small script outside the repo that adds money words (rials, fils, mils, prutot and others) to the currency check. The shared tool was not changed.

## Sums
- Palestine cargo table: all 40 rows add exactly to both printed totals (939,744 and 771,177).
- Israel and the Iraq route lengths: parts add to the printed totals.
- Ottoman receipts by nation for 1901 add to 56,005,679 francs, while the same page gives 41,505,000 for all railways. The page does not explain it. The figures are kept with a warning.
- Smyrna-Kassaba old network 1902: 4,183,704 francs over 266 km is 15,728 a kilometre; the page prints 15,442.

## Left out
- Iran's passenger count for 1962/63: the first digit is too blurred to tell 3 from 5.
- State guarantee payments by line, 1889 to 1901 (1903 report, page 232): company deals, not running costs.

## Sites skipped
- www.qdl.qa (Qatar Digital Library): human check in the browser. Left alone; its page fetcher summaries were not used.
- publikationen.ub.uni-frankfurt.de (Palestine report 1936) and opendata.uni-halle.de: bot check. Left alone.
- amar.org.ir and static.tcdd.gov.tr: connection timeout in the browser.
- cosit.gov.iq: sends the browser to ihsa.gov.iq, which answers 404.
- digi.bib.uni-mannheim.de: the German company handbook pages on the Anatolian Railway answer 404.

## Gaps
- No rows for Lebanon after 1914, Arabia, or for any railway in Persia before 1959. No railway staff pay was found. No cargo rows for figs, raisins, chrome ore or pilgrims by rail.
- Nothing before 1900 and nothing after 1978.

## Independent check
- All 124 records were compared with their source pages. No amount, year or money had to change and no record was removed. Quotes, page links, labels, summaries and game notes were corrected; see batch-065-check.csv.
- The 1911 fares were checked against the typed transcription only, not a scan of the book.
- The 1901 total for all Ottoman railways is headed "Betriebsergebnisse" (operating results). It is kept as revenue because the kilometre receipts on the next page fit it; the page does not say so outright.

## After the check
- `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
