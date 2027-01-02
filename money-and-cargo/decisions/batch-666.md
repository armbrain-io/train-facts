# Batch 666 - Spain, 1990 to 2001, from INE yearbooks

- Result: 97 records (8 Renfe tonne-kilometer rows 1991-1998, 70 freight flows between regions in 2001, 8 narrow-gauge years 1991-1998, 8 years of city metros 1990-1997, 3 metros by province). Read in the browser on 2 January 2027.
- Sources: INE yearbook 1999, services chapter, tables 1.1, 1.2.8 and 1.2.9 (PDF pages 1, 5 and 6); INE yearbook 2002-2003, services chapter, table 14.3.3 (PDF pages 31 and 32).
- Licence: the INE legal notice (https://ine.es/dyngs/AYU/index.htm?cid=125) names CC BY 4.0, commercial use included, with the source cited and no hint that INE endorses the use. It was read through the page fetcher (stored copy of 25 October 2026), not in the browser. The page footer label says "CC BY-SA 4.0"; the licence section says CC BY 4.0 and was followed, as in batches 342 and 350. Credit: "Fuente: Sitio web del INE: www.ine.es".
- The quote for the country on the 1999 rows comes from the INE page that presents the yearbooks, also read through the page fetcher, in its English version.
- Renfe income, passengers and tonnes for 1991-1998 are already in batch 153, so only tonne-kilometers and passenger-kilometers were added.
- Freight flows: every pair of regions, inside one region included, with 100 thousand tonnes or more. Smaller flows were left out. The table names no railway and no kind of goods.
- All money is in pesetas as printed. Nothing was converted.
- Metro rows 1990-1997: the table prints no totals of income or cost, so those fields are empty and the parts are extra facts. Depreciation is kept as the source prints it, but it is not a cash payment.
- The 1997 metro passenger count is printed as 708 under a heading of thousands. It was left out and explained in the row.
- Table 1.2.9 names no year. The year is empty; the row says that the totals match the 1997 column of table 1.2.8.

## Checks
- Table 14.3.3: the regions were added up to the group totals, and the groups to the Spain total, for every row and column. They fit within 0.02 once the "unknown" line is counted. The Spain column covers destinations inside Spain and unknown ones, not foreign ones.
- Table 1.2.9: income and cost parts add up to the printed totals for Madrid, Barcelona and Bilbao.

## Gaps
- Not found in these tables: freight by kind of goods, fares, pay, and anything from 2002 on.
- The CNMC rail reports and the transport ministry's annual report were found or named but not opened, and their reuse terms were not read. See leads-666.csv.
- No site refused access.

## After the check
- 97 records kept, none removed or changed. INE's legal notice licenses its information CC BY 4.0 (the page footer label says CC BY-SA 4.0 but links to CC BY 4.0), and says the licence covers only information whose original source is INE. 86 rows here credit Renfe, FEVE, regional bodies or the transport ministry; they and earlier ine.es rows are listed in reuse-terms.csv for a check before commercial use. `tools/build.py` must not be rerun for this batch from the old data file.
