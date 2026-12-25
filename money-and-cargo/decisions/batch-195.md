# Batch 195: Canada, 2010 to 2026

## Sources used
- VIA Rail annual reports for 2018 (PDF pages 10 and 11) and 2023 (PDF pages 21, 22 and 44), on corpo.viarail.ca.
- Statistics Canada, The Daily: "Rail transportation, 2022" (April 12, 2024) and "Rail transportation, 2023" (April 11, 2025).
- Canadian Transportation Agency news releases on canada.ca about the Western grain revenue cap: crop years 2017-2018 and 2024-2025.
- TransLink's West Coast Express fare page, checked December 25, 2026.

## Choices
- VIA prints losses without a minus sign ("Operating Loss", "Shortfall"). They are stored as negative numbers in net_result, and `_words` is set on those rows. The data file checks that expenses minus revenues equal the printed loss for all ten years and all 22 service rows.
- VIA's yearly sums are adjusted by the company to show funded activities; every summary says so. They are not the formal accounts.
- `_words` is also set on the four VIA cost rows, because the table prints the figure and "in millions" in different places.
- Yield (cents per passenger-mile) is printed by VIA. It is a company average, not a ticket price. It is not computed here.
- Service rows left out: Montréal-Gaspé (no trains, all zeros), The Pas and Pukatawagan (run by Keewatin Railway Company) and the subtotals.
- VIA's 2023 cost line joins train operations and fuel. It is filed under fuel with its full name, and the summary says it is not fuel alone.
- For VIA's 2023 report the country quote is from PDF page 33 and the full company name from PDF page 32.
- The West Coast Express page prints no year and no country. Both fields are empty; the summary gives the date checked.
- All-railway rows for 2024 are in batch 051 and were not repeated.
- Wages and benefits of all railways ($3.4 billion in 2022) are a total, not pay by job, so there is no wage row.

## Totals and conflicts
- VIA 2018 and 2023 service tables: revenues, costs (with The Pas and Pukatawagan) and passengers add up to the printed totals.
- Printed subsidy per passenger differs slightly from shortfall divided by passengers for Sudbury-White River and Jasper-Prince Rupert in 2018 and Montréal-Senneterre in 2023. The shortfall is printed only in thousands. The printed figures are kept.
- All railways, 2022: $19.7 billion in the 2024 release. The 2025 release gives $20.9 billion for 2023, up 2.5%, which does not fit $19.7 billion. The 2025 release says survey data were revised back to 2018. The older figure is kept as printed and the summary says so.

## Sites skipped
- tdih-cdit.tc.canada.ca (Transport Canada's tables): a browser check page appeared. Left alone, nothing used.
- cn.ca (CN fact book): a browser check page appeared. Left alone. Copies of CN's reports on other sites were not opened.
- otc-cta.gc.ca (25 crop years of grain revenue): the browser got a connection timeout, not a refusal. The two canada.ca news releases are separate publications by the same agency.
- publications.gc.ca: TN1-2-2024 is VIA's report on the Access to Information Act, not its accounts. TN1-1-2014 gave error 502.

## Gaps
- 2010 to 2013 for VIA, CN and CPKC accounts, freight revenue by commodity, pay by job, GO Transit and exo fares. See leads-195.csv.

## After the check
- 90 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
