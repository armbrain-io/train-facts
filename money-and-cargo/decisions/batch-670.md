# Batch 670: West Germany, Deutsche Bundesbahn 1948-1983

## Sources and reuse
- Three parliament papers from dserver.bundestag.de: IV/840 (pages 58, 59, 61, 62), 281 of the 3rd Bundestag (pages 15, 16) and 10/2695 (page 16). Every figure was read on the scanned page.
- Reuse terms: https://dip.bundestag.de/documents/nutzungsbedingungen_dip.pdf, section 4a (read through a page summary on 2 January 2027, not on the page itself). Parliament papers are "amtliche Werke" (official works) under section 5 paragraph 2 of the German Copyright Act. They may not be altered; recognisable excerpts are allowed when the source is named ("Bundestags-Drucksache"). Section 4d: commercial users of the data are to add a note that the data are free of charge in DIP. The ban on altering covers the papers themselves, so quotes here are kept as printed and translations sit in their own column.
- The country quote for IV/840 rows is on page 121. That page and page 1 were read in an earlier batch and not reopened here.

## Choices
- Money is Deutsche Mark as printed, in millions or billions. Nothing was converted.
- 1952, 1954, 1955 and 1956 already had Bundesbahn rows from a yearbook. The commission's figures for those years are new (whole yearly result, other totals), so they carry a longer railroad name.
- Operating results are recorded only for years with no such row yet: 1948-1951, 1953, 1957 and 1958. The 1952 and 1954 figures (-27.8 and -373.2) match rows already in batch 032. 1955 and 1956 (-64.6 and -353.8) were left out as repeats of batch 182 (-65 and -354).
- Full-year tonnes for 1954-1956 (252.3, 282.8 and 299.4 million) were left out because batches 032 and 182 already hold those tonnes; the tonne-kilometres and revenue are kept. The 1960 loss (0.014 billion) was left out because a 1960 row exists.
- Pay rows are whole yearly bills for a group, not pay per person, and say so. Social benefits, interest and depreciation have no fitting kind and were left out.

## Sums
- Page 58: income less expenditure, and the income parts, match for all eleven years.
- Page 59: the seven columns add to the printed total for 1950-1958.
- Page 61: goods income parts match the totals. Page 62: staff lines 1 to 15 match the printed staff totals in all six columns.
- Pages 58 and 61 differ by 0.1 million for 1958 (passengers 2,049.4 against 2,049.3; goods 4,136.6 against 4,136.7). Page 58 is used.
- Page 59 pensions for 1957 and 1958 (812.8 and 783.8) differ from page 62 (878.1 and 842.5); the page 59 footnote says it leaves part out. Page 59 is used.
- Paper 281 prints goods revenue of 3,259, 3,646 and 3,858 million for 1954-1956; IV/840 prints 3,331.1, 3,733.1 and 3,956.5. Both are kept.

## Gaps
- Nothing found for the Deutsche Reichsbahn (East Germany), fares, tariffs, passenger numbers or tonnes by kind of goods. The 1970s have one row (1970) and the 1980s three.
- Looked at by page summary only and not used: 7/4839, 7/1045, 10/1899, 10/3745.

## After the check
- 104 records kept, none removed; pages 1 and 121 of IV/840 were reopened and confirmed; 4 summaries lost an unsupported sentence. DIP terms allow commercial reuse with the Drucksache number named, changes marked and a note that the data are free at https://dip.bundestag.de. They also say machine-controlled access must use the DIP API, so dserver.bundestag.de is not used again in this job. `tools/build.py` must not be rerun for this batch from the old data file.
