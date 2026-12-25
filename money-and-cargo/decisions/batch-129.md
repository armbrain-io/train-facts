# Batch 129 - Japan, 1872 to 2026: second round of unused leads

## Sources used (read on the page itself in the browser)
- JR West, Fact Sheets 2009: sheet 7 (company accounts) and sheet 10 (passengers), years ended March 1988 to March 2009.
- Tokyo statistical yearbook, data for 1955: transport chapter, file pages 11 and 12 (printed 174 and 175).
- Tokyo statistical yearbook, data for 1960: prices chapter, file pages 13, 14, 19, 20, 21, 22 (printed 356 to 365).
- Tokyo statistical yearbook, data for 1980: prices chapter, file pages 2, 9, 10, 15, 16, 19, 20 (printed 273 to 291).
- Tokyo statistical yearbook, data for 1984: transport chapter, file pages 2 and 6 (printed 227 and 231).
- Tokyo statistical yearbook, data for 1991: prices chapter, file pages 1, 2, 9, 10 of one file (printed 324, 325, 332, 333) and page 2 of the file before it (printed 313).

## Choices
- The older leads were left alone: the city yearbooks and the JR West sheets fill thinner years (1955, 1960, 1980s, 1990s) for less reading. The city yearbooks were found by searching in Japanese.
- JR West is entered by the year in which the financial year ends, as in batch 110. The sheet prints the end month as "88.3" and its notes speak of "the fiscal year ended March 1999". The city yearbooks print only "financial year 1955" or "1984 Fiscal Year"; that printed year is kept and fiscal_year_end is empty.
- JR West rows are the company alone. Batch 110 has the whole group for 2007 to 2009, so those three years are not entered here.
- The price tables list the item on the left page and the price on the facing right page. Rows were matched by their order and spacing. Item and unit facts link to the left page, amounts to the right page.
- 1960 prints only monthly prices, so the amount is the January price. 1991 prints a column headed as the yearly average; 1980 prints a column headed only "1980", which works out as the average of the months. Those are used. No average was worked out here.
- Household coal, charcoal, kerosene and electricity are entered as everyday prices, not railway fuel. A carpenter's day charge is also an everyday price, not a wage.
- The 1980 streetcar and private railway fares name no operator, so railroad is empty.
- The 1955 and 1984 pages do not name the country. The country quotes there are the source lines naming the Ministry of Transport and the city transport bureau. For 1960 the country quote is the table title, which names Tokyo.
- 1955 company names are printed in Japanese only; the English names follow those printed in the 1960 yearbook, or common English forms.
- "_words" is set on the JR West and 1955 rows because the years are printed as "88.3" or "Showa 30", and on the 1990-1991 fares and the city subway because the names are in Japanese.

## Totals checked
- JR West: revenue less operating cost equals the printed operating income in all 19 years used, within 0.1 for rounding.
- 1955 passengers (1,166,732 thousand) and passenger income (10,980,428 thousand yen) add up exactly. Freight income (268,007) and ton-kilometers also add up.
- 1955 freight tons do not add up: the companies give 1,672 thousand tons against a printed total of 3,146. The company figures fit their own ton-kilometers. The rows with tons say so.
- City subway 1984: income of the three lines adds up to the printed total. Trams: income divided by cars used matches the printed average in all three years.

## Sources skipped
- An archive.org search page refused the page fetcher; it was not opened another way.
- Private railway tables in the 1960 and 1984 yearbooks have passenger-kilometers but no money, so they were not used.
- No site asked for a sign-in or showed a human check.

## Gaps
- No railway wages, freight rates or cargo by kind were found in these sources. The 1985 yearbook's pay tables have no line for railway workers (page summary only).
- The 1900s and 1930s are still thin.

## After the check
- 78 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
