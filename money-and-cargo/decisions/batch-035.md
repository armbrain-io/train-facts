# Batch 035 - Spain, 1848 to today

90 records: 27 rates, 16 fares, 8 wages, 5 costs, 14 accounts, 20 shipments, plus 7 game notes. All figures were read from page images, none from machine text.

## Sources used
- Official railway guide with 1866 on its cover (goods tariffs p. 46-47, fares p. 5-6).
- "El problema de los ferrocarriles españoles" (the library dates it 1933; its title page was not opened): Norte and M.Z.A. receipts, costs, tonnes and average rates 1913-1931, hourly pay 1914-1930.
- INE statistical yearbook 1960, p. 393-394: broad-gauge railways 1948-1959.
- Spanish Railway Yearbook 2022, p. 190-194: tonnes since 1965, products 2012-2020, average income 2010-2020.
- CNMC annual railway report 2024: income, costs and main routes.

## Choices
- The guide does not date its fares or tariffs, so year is empty on all its rows. Its money is reales de vellón (goods and omnibus tables print "Rvn.", fare tables only "Rs.").
- The average rates of 1913 and 1931 and the hourly pay table print no currency, so currency is empty. The same book's receipts are in pesetas.
- Freight receipts of Norte and M.Z.A. are slow goods only (pequeña velocidad); operating cost is without pensions.
- INE money stays in thousands of pesetas and its tonnes include service traffic. The accounts tables do not say calendar or financial year; fiscal_year_end is empty.
- Grain tariff prices are printed against brackets of stations; only Medina and Vitoria, clearly inside a bracket, were used.
- The third class fare Madrid-San Sebastián was left out because its cents are smudged.
- The CNMC route table does not split tonnes by cargo or say if both directions count.

## Euro cells
The independent check filled in the currency of 11 euro rows that the script had rejected: euro cents on RATE-035-021 to 026, euros on RATE-035-027, COST-035-004 and COST-035-005, million euros on ACCT-035-013 and 014. All changes are in batch-035-check.csv. The script itself was not changed, so rerunning it would empty these cells again.

## Mismatches
- Norte + M.Z.A. add up to the printed totals for receipts, slow goods receipts (1913, 1920, 1930, 1931) and costs (1913, 1931).
- The 1933 book says slow goods tonnes grew 66,30 per cent from 1913 to 1930 in the text, but 63,3 % in the table.
- In the hourly pay table the 1925 index for moulders (282) does not fit its wages; that row was not used.
- Yearbook 2022, tonnes by operator: the parts add to 46.4 for 1975 (printed 46,8) and 30.9 for 1995 (printed 30,0). Renfe's own figures were used. Small rounding gaps elsewhere.

## Gaps
- Nothing for 1848-1865 or 1870-1912, no money figures for 1960-2009, no coal, rail or sleeper prices, no engine or train crew pay by job, no early shipments by commodity.

## Skipped
- docutren.com table of Andaluces traffic 1879-1935: columns unclear.
- INE current tables on tonnes: the page showed no figures without a query.
- "La conferencia ferroviaria de 1905" and the 1895 book: no tables located within the budget.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
