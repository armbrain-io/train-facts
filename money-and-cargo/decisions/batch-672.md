# Batch 672: Germany, Rhine guide of 1864 (second part)

## Source and reuse
- Same book as batch 671: K. Baedeker, A Handbook for Travellers on the Rhine, second edition, Coblenz 1864 (archive.org item handbookfortrave00karl). Its rights line was read in batch 671 (see decisions/batch-671.md).
- Fares and prices were read on enlarged views of the scanned pages. Key to hotel letters and to "M. = English mile": leaf n35.

## Choices
- The guide does not date its prices, so year is empty in every row.
- Class is empty because the pages do not name it beside the fares; per_unit says which of the printed fares each row is. Where express and ordinary fares are printed apart, per_unit says so.
- Railway names are filled only where the page names one line, or one heading, for the whole trip. Bingerbrück to Saarbrücken and Mayence to Cologne used two lines each, so the field is empty and the summary names them.
- The 94 miles printed for Bingen to Saarbrücken are in the summary only, because the fares start from Bingerbrück station, about 2 miles from Bingen.
- The Mannheim to Saarbrücken fares stand right after the times to four stations; they are read as fares to Saarbrücken, the end of the route in the heading.
- Aix-la-Chapelle to Ruhrort: the middle fare is printed as 2 Thlr. 4, close to the dearest (2 Thlr. 25), and is kept as printed.

## Left out
- Strasburg to Weissenburg: fares in francs, outside Germany for this batch. The page's last line also gives junction-line fares to Kehl in francs, cut off at the edge.
- The carriage price from Achern for the longer tour and the small-boat price at Speyer: not enlarged, or not railway.

## Gaps
- Research stopped at the token limit with 70 records, below the 80 to 130 asked for. Leaves n341, n349, n370 and n372 are unread (see leads-672.csv).
- No site refused access.

## After the check
- 70 records kept, none removed; 3 summaries fixed. `tools/build.py` must not be rerun for this batch from the old data file.
