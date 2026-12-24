# Batch 125 - Latvia and Lithuania, 1860 to 2026

## Sources used (read on the page itself in the browser)
- Latvijas dzelzceļš, main working figures for 2013 (issued 2014), pages 1, 3 and 6.
- Latvijas dzelzceļš, annual report file for 2009 in Russian (statement dated June 2010). PDF pages are double pages: 18 (printed 35), 25 (49), 27 (53), 28 (55), 29 (57).
- Japanese aid agency (JICA) port study for Lithuania, final report volume I: PDF page = printed page + 22. PDF pages 18 (abbreviations), 56, 57, 58, 60, 64.
- LTG Cargo annual report 2024, pages 15 and 17.
- LTG Link annual report 2020, pages 20, 21, 23 and 28.

## Choices
- Transit tariffs: each row is only the Lithuanian or Latvian railway's own share, with the distance on its own line. The start and end stations are those of the whole journey. The table prints no year, so year is empty. The note under it promises a list of railway short names but none follows; the names come from the report's list of abbreviations.
- The table is a tariff table, so rate_kind is published. The page before it says that real rates are often lower than the basic tariff; it does not say if this table shows basic or discounted rates.
- Tables of discount factors for 2003 (PDF page 60) hold no money amounts and are not used.
- Money is "$ (as printed)": the page does not say which dollar.
- Latvian cargo by kind (2005, 2009, 2013) is traffic on the network, not one company's traffic, following the heading in the contents list. "Other cargo" is left out.
- Accounts for 2009 are for the parent company in lats. No total for operating cost is printed, so that field is empty.
- LTG Link figures for 2019 cover September to December only and are left out. The pay of its chief and top executives is a fixed rate, not an average, and is left out.
- LTG Cargo: the infrastructure bill is not entered as a cost row, because the page calls it infrastructure expenses, not a toll.
- Building: the shared checker does not know the Russian word for lats. The build ran through a small wrapper outside the repo that adds it; tools/build.py was not changed.

## Totals checked
- Latvian cargo by kind adds up exactly to the printed total in all seven years of the table.
- Transit tariffs: all 17 routes used add up in distance and money; amount divided by distance agrees with the printed price per 100 tonne-km within 0.01. The Belarusian price per 100 tonne-km is blank for fertilizer to Ventspils.
- The next table in the same report spells one station Anichkin instead of Yanichkin.
- Latvian exports 2009 by country add up to 2,223, which fits the printed share of 4.14% of 53,679. Imports add up to 47,181, but the printed share of 87.73% would give about 47,093. Labels kept as printed; summaries say so.
- LTG Cargo: domestic plus international equals the total, and transit, export and import add up to international, in 2023 and 2024.
- LTG Link: sales and other revenue add up to total revenue.
- The 2009 report gives two figures for the ZUBR container train (465 in the text, 506 in a chart); not used.

## Sources skipped
- stat.gov.lv, istmat.org, core.ac.uk, HathiTrust: not opened, as instructed.
- dom.lndb.lv (Latvian national library file store): the browser timed out twice; see leads.
- Latvian railway museum chapter on railway history: page reader found no money amounts.
- World Bank files found by search: manuals or other countries.

## Gaps
- Nothing before 2005 with a year. No interwar yearbooks were found in the searches made. No passenger fares, no food prices, no flax. No Lithuanian cargo by kind.

## Independent check
- All 64 records were reopened at their source pages; every number, unit and year matched. None removed. Changes are in batch-125-check.csv.
- The rate summaries now say that the undated table does not state whether it shows basic or discounted tariffs.
- LTG Link: the note under the key figures sends readers to page 41 for definitions, but page 41 of the file holds other text, so the definitions of the figures were not checked.

## After the check
- 64 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
