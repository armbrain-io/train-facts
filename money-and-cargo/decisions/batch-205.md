# Batch 205: Australia, 2000 to 2025

All pages were read in the browser on December 25, 2026. 90 records.

## Sources used
- Aurizon annual report 2023-24, from Aurizon's own site (PDF pages 12, 17, 18, 19): coal and bulk tonnes, revenue, access and energy bills, coal track business.
- TasRail annual report 2023-24 (PDF pages 22, 44, 49, 52): freight work by cargo, income statement, fuel and maintenance.
- Public Transport Authority of Western Australia annual reports 2006/07, 2007/08 and 2013-14 (web pages): Perth suburban trains and the 2013-14 fare table.
- Rail Operations Enterprise Agreement 2024, Keolis Downer Adelaide (PDF pages 59 and 61), on the South Australian government site.

## Choices
- Years are kept as each source prints them: 2023-24 for TasRail freight, 2024 for TasRail accounts, 2006/07 for Perth. Aurizon's "FY2024" is entered as 2024.
- TasRail freight is in net tonne-kilometres (weight times distance). The table of cargoes prints no tonnes.
- Currency is "$ (as printed)" unless the page names Australian dollars. TasRail does, on PDF page 49.
- Aurizon group running costs are printed only item by item, so operating_cost is empty. Net result is underlying profit after tax. The unaudited underlying measures are explained on PDF page 12.
- TasRail's total expense includes large asset write-downs. "_words" is set on its two accounts rows only because losses are printed in brackets, without a minus sign.
- Aurizon Bulk also runs road transport and ports, so its revenue is not rail alone.
- Coal revenue per 1,000 net tonne-kilometres is printed by the company. rate_kind is empty because the page does not say "average".
- Perth fares cover trains, buses and ferries. per_unit is empty for zone fares because the table names no unit. Only five of the eleven concession fares were entered.
- Adelaide pay: only the 2024 column was used. A separate 2025 agreement exists for the same work, so the 2025 to 2027 columns may have been replaced. The page does not explain the date 13/5/90.
- Perth trains 2012-13 were left out: the page gives no operating cost for that year.

## Checks
- TasRail cargo rows add up to the printed total in 2022-23. In 2023-24 they add up to 516,362,742, which is 90,000 less than the printed 516,452,742.
- TasRail 2024 expenses add up. For 2023 the parts miss the printed total and the loss by 1, and "other expenses" is 28,089 in the statement but 28,124 in note A2 (whose parts add up to 28,124).
- Aurizon coal by region adds up to the total in both years; revenue and cost lines agree with the printed earnings.
- Perth line lengths for June 2007 add up to 102.4 km against the printed 101.7 km.

## Skipped
- bitre.gov.au: the browser was refused ("Your request has been blocked", 403). The page fetcher returned a stored copy, used only to list what is in the report. No figure from it was used.
- announcements.asx.com.au: the Aurizon report there is stamped "For personal use only", so it was not used. The company's own copy was used instead. Batch 048 cites this site for its Aurizon rows for 2025 and 2026.
- TasRail annual report 2017-18: the fetch failed with a client error; not opened any other way.
- Aurizon Bulk Queensland agreement 2019 on rtbu.com.au: came back empty; not read further.
- abs.gov.au, victorianrailways.net and HathiTrust: not opened.

## Gaps
- 2000 to 2005, 2009 to 2012 and 2015 to 2021 have no rows. Queensland Rail, New South Wales, Victoria and the national track company are not covered. See the leads file.

## Note from the coordinator of this batch
- After bitre.gov.au refused the browser (403), a stored copy was read in the page fetcher to list the report contents. No figures were taken. The site is not to be opened again.

## After the check
- 90 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
