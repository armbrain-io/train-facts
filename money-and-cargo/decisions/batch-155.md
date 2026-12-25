# Batch 155: Argentina and Uruguay, thin decades

## Sources used
- Handbook of the River Plate, sixth edition, printed 1892 (open scan from the University of Toronto on archive.org): railway accounts for 1887, 1890 and 1891, Uruguay's railways, one freight rate, one freight price not said to be by rail, hotel prices.
- Manual de las repúblicas del Plata, printed 1876 (open scan on archive.org): one freight price from before the railway.
- World Bank appraisal PTR-62a, Argentine Railways: Table 12 (income accounts 1964 to 1969) and Table 7 (freight by cargo 1968).

## Choices
- 1890 accounts: railway names are kept as printed ("G. Southern", "B. Ayres & Rosario"). The book says the money is English gold. "Various lines" was left out because it is not a railway.
- Uruguay table: no year is printed, so the year is empty. The book was printed in 1892.
- Prices in running text with no date have no year.
- World Bank Table 12: money is in new pesos ($a), turned by the source from the older money at 100 to 1 (footnote 1). The 1969 column is tentative and includes audit adjustments. Losses are printed without a minus sign; the minus is ours.
- World Bank Table 7: only 1968 is used, because it is marked as the railway's own figures. 1969 is provisional, 1970 is estimated and later years are forecasts.
- Average haul is given in a summary only where the scan was clear. For wheat and citrus fruit the printed haul does not fit the printed ton-km, and the summaries say so.
- A shepherd's pay of $240 a year was skipped because batch 056 already has it.

## Totals checked
- 1890 earnings: the lines add to 3,435,000, the page prints 3.430,000 (with a dot). Miles, passengers, goods and net earnings add up.
- 1890 net earnings per mile for Ensenada (136) does not fit 90,000 over 66 miles; the per-mile figure is not used.
- Uruguay: all rows add up. Page 594 of the same book gives 966 miles in May 1892 against 1,002 here; the book does not explain the gap.
- World Bank Table 12: every column adds up. Table 7: 1968 groups and total add up with livestock 1,158 (printed 1.158) and cement 1,029.

## Skipped or not reached
- World Bank PDF: addresses with a ?p= part gave a server error, so the plain address with #page= is used.
- World Bank Tables 6, 8 and 9 of the same report (traffic by year and by railway) were seen but are too blurred or sideways to read safely at the size shown.
- World Bank report 331461468201563597 came up in a Uruguay search but is about Bolivia.
- No site refused access and no bot check appeared.

## Gaps
- No railway pay by job, no fares, and nothing for the 1900s, 1930s, 1940s or after 1969. Reading stopped at the token limit for the batch.

## Independent check
- RATE-155-002 and RATE-155-003 are not railway rates. They moved to costs as COST-155-016 and COST-155-017. The two old IDs are not reused.
- Every change is in batch-155-check.csv.

## After the check
- 69 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
