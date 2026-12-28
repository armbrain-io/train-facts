# Batch 385 decisions: South Africa, thin decades

- 75 records after checking: 2 rates, 13 fares, 0 wages, 20 costs, 28 accounts, 12 shipments. Do not rerun tools/build.py from the old data file. No railway pay was found that is not already in the dataset. Rates and pay before 1900 and in the 1980s are still thin.
- Cape railways 1873 to 1879 (Statistical Register for 1888, pages 182 and 183): the table runs over two facing pages, so money fields cite the right-hand page. Earnings columns add up for all 20 rows. System rows add up to the totals for passengers, tons, earnings and costs in 1875 to 1879. Years after 1879 are already in batch 199.
- Every Cape footnote is carried in the summaries: unpaid mail (a), telegraph income (b), Midland part-year 1875 (c), Wynberg rent (d). 1879 Eastern passengers are printed "68 582" with the comma missing.
- Cape Central Railways 1887: the zero in "2,022 tons" is badly printed.
- Natal Railway Company: the handbook prints half-years only. One row per year is kept, for the half ending December 31, labeled as a half-year; the June half is in the summary. Revenue less spending equals the printed profit in all five rows. The 1869 and 1874 full-year sums are already in batch 058. The table heading ends at June 1874 although the table goes on to December 1874.
- Town pay in Cape Town and Kimberley, 1886 and 1888, is in costs as everyday price because it is not railway pay.
- Transnet Freight Rail 2006 to 2009: read from line-chart labels on the slide itself. The page reader gave the GFB years in the wrong order. "GFB" is not spelled out on the slide, so the cargo name keeps the letters.
- Spoornet 1997 to 2001 (5 rows and the 1990s game note) removed by the checker: the source site gcis.gov.za allows use "only for non-commercial informational or reference purposes".
- Metrorail July 2014 and Gautrain 2011 fares: announced by the operators, from government news reports. Weekly and monthly Metrorail prices are given only as multiples, so they were not entered. SAnews allows free use with credit.
- 1911 debate: the galvanised iron rates and cement prices have no date, railway name, or (cement) quantity in the speech, so those fields are empty. The "4d. per ton" comparison in the same debate was left out because its unit is unclear.
- 1980 and 1984 railway budget speeches were read through the page reader only: they give mostly percentage rises and forecasts, so nothing was entered.

## Skipped
- archive.org search inside books was failing on the day, so books had to be paged by hand.
- libdspace.ufh.ac.za (Emigrants' Guide, 1893): timed out.
- seat61.com and justmoney.co.za: terms not checked, not used.
- Not opened, as instructed: worldbank.org, HathiTrust, documents.drisa.co.za, archive.gazettes.africa, core.ac.uk.

## After the check
- 75 records kept, 5 removed (the government information site gcis.gov.za is non-commercial). `tools/build.py` must not be rerun for this batch from the old data file.
