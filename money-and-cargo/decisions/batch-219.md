# Batch 219 - France 1970 to 1995

- Sources used, all read as page scans on www.senat.fr (it loads now; it timed out for earlier batches): Senate committee reports on the transport budget of November 1975, 1976, 1977, 1978 and 1979, and the Senate inquiry report on the SNCF's finances of June 1993. Every cited page was opened. In the budget reports the PDF page equals the printed page; in the 1993 report it is the printed page plus 2.
- Only columns headed "Résultats" (results) were used. The columns headed "budget révisé", "budget initial" and "estimation" were left out, and so were state grants voted for coming years.
- Money: francs as printed. The pages do not say old or new francs. Decimal commas are written as points. Years are calendar years as printed; no financial year end is printed, so that field is empty.
- The country is taken from the railway's full name on the report covers ("chemins de fer français"). The November 1978 report's cover was not opened; it is only cited for traffic and line length of 1976 and 1977.
- 1974 costs: the printed lines add up to 23,557 million francs, the printed total is 23,577. The receipts total agrees with its subtotals, but passengers plus goods make 16,011 against a printed 16,010, and receipts less costs make a deficit of 80.5 against a printed 79.5. Printed figures kept.
- 1975: receipts and costs add up exactly. Goods tonnage is printed as 219 million against 265 million in 1974, but the same line prints the fall as 15.8%, which does not fit. Printed figure kept, doubt stated.
- 1976: receipts add up; the cost lines add up to 27,520 against 27,460 printed. The table prints no unit; the franc unit is quoted from the next page.
- 1977: no results account was found, only traffic. Passengers are 673 million in the 1979 report and 694 million in the 1978 report (whose own two parts add up to 704). The later figure is in the row; the other is in the summary.
- 1978: receipts, costs and result add up. The revenue field holds commercial receipts (19,760) because the table prints no grand total of receipts; operating cost is total B, the one the printed result uses.
- 1977 freight in the 1979 report is printed "662" thousand million tonne-kilometres, a missing comma (the 1978 report prints 66.2); not used.
- Freight in tonne-kilometres 1970 to 1973 comes from a table comparing road, rail, waterways and pipelines; 1970, 1971 and 1972 add up. The 1973 lines add up to 195.6 against 196.3 printed, and the printed 37.7% does not fit 73.2; doubt stated in the row.
- Pay bill rows are company totals for all staff, entered as wages per year and labelled so. No average pay was worked out.
- "Frais de traction" (1974 to 1976) is not explained on the page; it is filed under fuel with that warning. In 1978 the line is "Energie de traction".
- Base fares 1985 to 1993: the amount is the price per kilometre (b); the fixed amount (a) is in the summary. Two sets of 1989 fares have different start dates, given in the class field. The table prints years with two digits ("15.4.85"), so "_words" is set on the 30 fare rows and each has its own year quote. The bands of 1987 to 1993 join up when checked; those of 1986 do not, and this is said in the three rows. The class of travel is not named.
- Check: the report says the base fare rose by less than 7% for 800 km from 1986 to 1993. That fits the printed 26.10 only if it belongs to the band of 450 km and over, but the rows keep the page's own layout.
- Line passengers 1976 to 1978 carry note marks (1) and (2), but the notes are not printed on that page or the next. Stated in each row.
- Skipped: temis.documentation.developpement-durable.gouv.fr. The server answers again, but 992_1975_1, 992_1979_1 and 4011_1980_1 are "404 Not Found". Its other files were not tried.
- Skipped: bnsp.insee.fr transport accounts for 1989 (opened, page 32): mostly yearly percentages, with 1989 levels only; no page naming the country was opened. In the leads file.
- Left out: figures for eight months, and a 1978 figure for private wagons (115 million tonnes) whose year is not printed beside it.
- Gaps: no freight tonnage by goods type for the 1970s, no staff numbers, no pay by job, no freight rates and no new everyday prices (batch 078 holds 1970 to 1995 shop prices).

## After the check
- 70 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
