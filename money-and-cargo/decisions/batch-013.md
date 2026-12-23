# Batch 013: United States, 1970 to today, outside Texas

98 records: 25 rates, 16 fares, 11 wages, 12 costs, 21 accounts, 13 shipments. Six game-notes rows, one per decade.

## Sources

- Statistical Abstract of the United States, 1995, 1996 and 2012 editions, PDFs on census.gov.
- US General Accounting Office reports CED-78-86 (Amtrak) and CED-80-61 (Conrail), scans on gao.gov.
- Upper Great Plains Transportation Institute, Staff Paper 23 (1982), for wheat rates, from the institute's own site.
- US Department of Agriculture, Grain Transportation Report of November 19, 2026, for posted grain rates, diesel and grain carloads.
- Amtrak Monthly Performance Report, September FY26.
- Genesee & Wyoming Inc., Form 10-K for 2001, on sec.gov. The site opened without asking for contact details.
- California Public Utilities Commission decision of April 21, 1982, for commuter fares, and Caltrain's own fare history.
- Presidential Emergency Board 253 report (2025), for Long Island Rail Road pay.
- Congressional Research Service report R43390, for crude oil. The copy read is hosted by the National Agricultural Law Center.

## Choices

- National figures cover the whole country and so include Texas. No Texas place or company is used on its own.
- Rates per ton-mile or per carload, and Amtrak's income per passenger-mile, are averages, not posted prices.
- Financial years use the ending year. Amtrak's 1971 row is a part year. Amtrak's 2026 "adjusted operating earnings" are not a net result, so net_result is empty; the figure is in the summary and in a fact called adjusted_operating_earnings.
- Losses are printed as "Deficits", in brackets or with a minus sign; the value uses a minus sign.
- The wheat tables and the commuter fare chart print short dates such as 10/1/79. The full year is written out, and the quote keeps the printed form.
- The wheat tables leave out several fuel surcharges charged before June 1981. The summaries say so.
- The commuter fare chart lists other cities' railroads by distance only, so the place fields are empty for them.
- Conrail pay examples have no date in the 1980 report, so the year is empty.
- The crude oil cost of $14 a barrel is not called a posted rate or an average, so rate_kind is empty.
- November 2026 grain rates are the tariff alone. The fuel surcharge and total are in the summary.
- Genesee & Wyoming figures by cargo cover North America, Canada and Mexico included. Its company accounts include lines abroad; the Australian lines leave income and costs in December 2000.
- Long Island Rail Road earnings are the railroad's own figures in a pay dispute.
- Money quotes for the 1995 cargo table cite the facing page, which uses the same "Mil. dol." short form.
- Government rate studies in 1996 dollars (GAO-02-524) are not used, because those rates are adjusted for inflation.

## Checks and mismatches

- Class I freight income for 1990 is printed as 24,471 million dollars in both the 1995 and 2012 editions. It does not fit the printed averages (2.7 cents on 1,034 billion ton-miles, $19.3 on 1,425 million tons both give about 27,500). The field is left empty.
- Amtrak income 1971 to 1977 adds up to the printed total, transition quarter included. Income less costs matches every loss.
- In Amtrak's 1977 cost table the common expenses, as read, add up to $80 less than the printed total: one digit of the scan is unclear. No figure from that group is used.
- Class I income less costs matches within 1 million dollars. Empire Builder is 0.1 million off, from rounding.
- Averages in the wheat tables, the Genesee & Wyoming carload averages and the grain totals (rate plus surcharge) all match.

## Skipped and missing

- gao.gov, reports B-175155 (passenger service) and RCED-99-93 (freight rates): the page finder hit its own limit on visits, so they were not read. They are in the leads.
- jec.senate.gov, a report of the 96th Congress on coal rates: the page finder got an error. Not tried another way.
- alaskarailroad.com: the 2025 annual report gave "page not found" in the browser. Nothing from it is used.
- bls.gov: the page on locomotive engineers' pay is gone. Nothing from it is used.
- rosap.ntl.bts.gov sends its PDFs as downloads that cannot be read in the browser. The same wheat paper was read at its publisher, the institute.
- stb.gov, openknowledge.worldbank.org, HathiTrust, publications.iowa.gov and search.library.wisc.edu were not opened.
- Gaps: no point-to-point Amtrak fares, no 1970s shop prices, no waste-by-rail rates, no 1970s posted rate before October 1979.

## After the check
- All 98 records kept; 38 changed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.
