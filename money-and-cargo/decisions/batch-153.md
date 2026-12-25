# Batch 153 - Spain, 1850 to 2000 (thin decades)

- All rows come from scans or PDFs of the Spanish statistical yearbooks on ine.es, read on the page and first checked with the page fetcher.
- 1918: every normal-gauge company with figures of that year. For all 25 rows the four income columns add up to the printed total, to the cent. Passengers and tonnes add up to the printed totals once the three companies left out are counted. Those three (Puerto de Santa María, Puebla de Híjar, Mazarrón) carry letters for older years.
- 1918, left out: the costs of Medina a Zamora and Monforte a Vigo (printed 9 878,39 and 25 849,82, which equal receipts per kilometer, so not yearly costs) and the cost of Soria a Navarra (dated 1915 by its letter). For Andaluces the printed cost per km (5 347) does not match cost divided by km (23 347), for Alcantarilla 1 082 does not match 10 826, and for Betanzos 14 953 does not match 14 535; the yearly totals were kept.
- 1918, Norte, M. Z. A. and Andaluces: batch 106 has lower totals because its table runs only from 1 January to 20 November 1918. Both are kept.
- R. E. N. F. E. 1962-1971 and Renfe 1991-1998: passengers plus goods equal the total in every year. Goods of 1965-1970 are in tonne-kilometers because the tonnes are printed as "..".
- Pay 1955-1959: the amount is the full pay per hour worked (remuneración íntegra), not the base wage. The daily figure is 8 times the hourly one in every row used. 1957 is not in these tables, so there is no row. In the 1960 yearbook the 1959 column is on the facing page, which has no row names; rows were matched by order. The checker confirmed it: the rows line up one for one, and the printed percentages on the facing page equal the pay divided by the base wage on the named page.
- Bus driver, lorry driver, cotton spinner and garage mechanic are in costs as "everyday price".
- Grain 1865 and 1867: money printed as escudos, decimals printed with a raised comma. Those rows have "_words" set because the script does not know that mark; the amount, year and unit quotes were checked by eye. Only clearly legible digits were used.
- The table pages do not print the word Spain, so the country quote is from the statistics office page that presents the yearbooks, with the same Spanish wording as batch 106. The checker opened the page in the browser and the Spanish sentence is there word for word.

## Skipped

- boe.es: the page fetcher could not read the site's access rules for the law text pages, the 1962 tariff page and the 1993 Renfe agreement, so nothing on boe.es was opened in the browser and no figure from it is used.
- 1963 yearbook, base wages of 1954 and 1962 (td=21069): the page prints no currency, so no rows. In leads.
- National library and newspaper library: not tried.

## Gaps

- No freight rates, fares, railway fuel prices or shipments, and nothing for the 1890s, 1900s, 1970s or 1980s. Railway pay covers two jobs only.

## After the check
- 80 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
