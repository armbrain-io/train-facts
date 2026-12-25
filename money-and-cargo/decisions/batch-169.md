# Batch 169: Japan and India, thin decades (India since 2000, Japan since 2010)

## Sources used
- Economic Survey of India 2009-10, tables 1.26 and 1.27, and Economic Survey 2023-24, tables 1.26 and 1.27A.
- Government of India Expenditure Profile 2018-2019 (statement I) and 2020-2021 (statement III): only the "Actuals" columns, never budget or revised columns.
- Report of the Seventh Central Pay Commission, chapter 8.11: allowances of train crews (printed pages 306 to 310).
- Japanese transport ministry: railway statistics yearbook for financial year 2018, data file 23, and a table of rail freight by year.

## Choices
- Pay rows are allowances on top of basic pay, and say so. The report calls them present rates without a date, so year is empty.
- Shipment tons and earnings for 2018-19 come from two government tables; each fact names its own link.
- Average rate per tonne-kilometer is kept as printed. For 2018-19 to 2022-23 it is 2 to 7 paise lower than the same table's earnings divided by its tonne-kilometers; each row says so.
- The 2023-24 average goods rate (108.25 paise) was left out: the same table's earnings and tonne-kilometers give about 185, so the printed figure looks wrong.
- 2005-06 average goods rate: this table prints 80.8 paise; RATE-045-015 has 80.9 from an older provisional table. No new row was made.
- The 2016-17 statement does not name Indian Railways itself, so that row's railway name is "Ministry of Railways" as its footnote prints it, and its country is empty.
- Central Japan Railway 2018 accounts are already in batch 040, so only its power and tax costs were added.
- The Japanese data file does not print its year. The year comes from the yearbook contents page that links to it.
- That contents page says the yearbook had errors and links a list of corrections. The list is a spreadsheet that neither tool could read. Every row from the yearbook says so. Income minus cost equals the printed result for all six companies.

## Totals checked
- 2018-19 earnings by passenger class add up to the printed 51066.65.
- Cargo tons 2018-19, 2020-21 and 2022-23 add up to within 0.3 million tonnes of the printed totals.
- JR Freight wagon and container tons add up to the printed totals within 1 thousand tons.

## Sites skipped
- indianrailways.gov.in: the browser timed out (connection timeout). No other route was tried.
- mospi.gov.in: old statistics files show a notice that they open only from another page; not used.
- e-stat.go.jp: page fetcher error; not opened.
- mlit.go.jp yearbook tables on staff pay, fuel and freight by cargo are spreadsheets that only download; not used.
- archive.org search inside two books on Japan (1880 and 1895) failed with an error; books not opened.

## Gaps
- Nothing was found for Japan 1872 to 1880 beyond what batches 039 and 079 hold.
- No Indian ticket prices by class and no published goods tariff after 2000.
- No Japanese railway pay by job for the 2010s.
- Pay commission links are slow (up to about three minutes to load). The checker loaded page 326 directly and it opens at printed page 308.
- The JR Freight table never names Japan, so country is empty in its eight rows.

## After the check
- 96 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
