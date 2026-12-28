# Batch 146 decisions: Korea and Taiwan, 1907 to 2025

## Sources used

- Railway Bureau of Chosen report for the 1916 financial year (archive.org, no Google or HathiTrust mark on the pages opened). Batch 082 used the same report for 1907, 1908, 1912 and 1916; the rows here are other years or other items.
- The New Korea, a book of the time (archive.org), printed pages 30 and 31.
- A Korean railway trade journal article, October 2015, printed pages 83 and 84: container charges in Korea and Taiwan as of August 2014, each in its own money.
- KRiC, the Korean government railway statistics site: ton-kilometers by cargo, 2008, 2009 and 2014.
- Taiwan Public Television news report, February 22, 2025: Taiwan Railway fares then in force.

## Choices

- Chosen report years are the report's own labels, as in batch 082. Rows for 1913 and 1914 were not used, because batch 060 labels financial year 1913 as 1914.
- Two column heads in the 1916 cargo table are misprinted (1610 for 1910, 1615 for 1915), so no cargo rows were taken from them.
- Averages per ton-mile and passenger-mile are averages, not tariffs. All seven were checked by division.
- The New Korea also prints 1912 (6,817,263 yen income, 5,012,712 yen costs). No row was made, because batch 082 already has 1912 for this railway.
- The 1925 sentence in The New Korea names no money, so the currency is empty.
- The journal table's converted won figures for Taiwan were not used, only the New Taiwan dollar column.
- KRiC figures are ton-kilometers, not tons. The table names no railway company, so that field is empty.
- KRiC table pages do not name the country. The country quote comes from the yearbook index page of the same site.
- Taiwan 2025: only the fares in force were used. The new fares in the report were still a plan on that date.
- The Taiwan report prints only 元, so the money is given as printed.
- "_words" is set on the Korean and Chinese rows whose labels are in another script. Their numbers were checked by the data file itself.
- The build tool does not know the won sign or 원; they were added in a wrapper outside the repo. The tool is unchanged.

## Totals checked

- Chosen cargo: 1907, 1912 and 1916 add up. 1911 adds up to 1,063,141, printed 1,063,111.
- Chosen stores bought: 1912 and 1915 add up. 1908 comes out 360 yen under the printed total and 1911 9,000 yen under. The figures used were read again enlarged.
- Chosen receipts: all five years add up.
- State railways 1921: the parts add up to 28,109,686, printed 28,109,695.
- KRiC: group totals add up in all three years.

## Sites and documents skipped

- documents1.worldbank.org: the page fetcher reads the 1970 and 1987 Korean railway reports, but the browser got a server error (500) three times. No figure was taken from the fetcher.
- cybsbox.cy.gov.tw (Control Yuan report on Taiwan Railway losses): bot check in the browser. Not worked, and nothing used from the fetcher's text. Do not use.
- Annual Report on Reforms and Progress in Chosen 1916-17 on archive.org: carries "Digitized by Google / Original from Princeton University". Not used.
- core.ac.uk and HathiTrust: not opened.
- Estimates table in the Chosen report (printed page 37): budget figures, not used.

## Gaps

- No railway pay and no everyday prices were found. Korea 1926 to 2007 and Taiwan before 2014 are not covered here.

## Independent check

- All sources reopened; all numbers matched and no rows were removed. Changes are listed in batch-146-check.csv.
- KRiC links now use the shorter 2008 to 2014 view of the same table.
- Lead: the Chosen report's Table No. I (printed page 23, leaf n31) prints a monthly pay roll and a number of officials and employees for 1916. Not used here.

## After the check
- 76 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.

## Reuse terms (28 December 2026)
- The Korean railway statistics site (kric.go.kr) forbids commercial use without prior consent. Its 11 cargo rows of 2008 to 2014 were removed. Do not use the site.
