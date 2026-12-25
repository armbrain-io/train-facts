# Batch 128 - France, second round of unused leads

- Sources read as page scans: two yearly books of the French transport ministry (results for 1967 and 1993) on INSEE's public library site bnsp.insee.fr; the Annuaire statistique de la France, volumes 1911 and 1934, and the first volume of a railway course given in 1867, on archive.org. The page fetcher opened the bnsp books and archive.org records without a refusal.
- One page of the 1998 transport book is cited only to show that the SNCF is in France, because the 1993 pages used do not print the country name.
- Money: francs and centimes as printed. The books do not say old or new francs on the pages used, so neither do the rows. Nothing was converted.
- Numbers: "2.410" is written 2,410; "4 00" is 4.00; "17,51" is 17.51. Quotes keep the printed form; "..." joins heading, year or month, row name and figure of one table cell. In the price table the unit is printed once and repeated with dashes: the unit quote shows both.
- Years are calendar years as printed. No financial year end is printed, so that field is empty. October 1934 pay is dated 1934.
- The 1867 lectures print no date for the Est railway pay of station gang men, so year is empty.
- Coal in 1957 is printed "54 30" with the decimal comma missing; it is read as 54.30, which fits the column total. The 1902 net proceeds are printed "667.253" with a point instead of a comma.
- Totals checked: goods by type for 1967 (225.63), 1985 (158.43) and 1993 (116.68) match the printed full-wagon totals. 1957 adds up to 212.93 against 212.90 printed. SNCF costs and income for 1991 to 1993 add up exactly.
- Main lines: receipts less expenses equal the printed net in every year used except 1906 (one thousand francs apart). Passenger classes add up to the printed total in 1886, 1892, 1896 and 1902; they are 571 thousand short in 1888, 10 thousand short in 1898, and 1 thousand short in 1906 and 1908. No classes are printed for 1882.
- Pay by trade: 1934 divided by 1911 agrees with the printed index for all seven trades used.
- Skipped: the study of a Nord railway track layer (1901-1902) on ouvriersdeuxmondes.huma-num.fr. Its text page opened, but the page scans are closed by their host from 22 December to 4 January as a security measure. The typed text warns of errors, so nothing was taken; it is in the leads file.
- Skipped: temis.documentation.developpement-durable.gouv.fr (1970s transport books) did not load in the browser. The page fetcher gave only a stored copy, used for page numbers in the leads file and for no figure.
- Gaps: still nothing for the 1970s accounts and cargo, and little railway pay by job outside the 1860s, 1995 and 2024.
- Check: pay in seven town trades (1911 and October 1934) was moved from wages to costs as everyday prices, COST-128-017 to COST-128-030; WAGE-128-001 to WAGE-128-014 are retired.
- Check: the 1985 and 1991 to 1993 goods tables count some road traffic in the full-wagon total; the summaries now say so.

## After the check
- 85 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
