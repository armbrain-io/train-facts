# Batch 444 - American Civil War railroads, third search, 1861 to 1865

## Sources used

- Reports of the several railroad companies of Pennsylvania, printed 1862 (archive.org, item reportsofseveral00penn_11): seven railroads batch 014 did not use - Catawissa, Delaware and Hudson, East Pennsylvania, Elmira and Williamsport, Erie and North-East, Hanover Branch, Hempfield.
- Ninth annual report of the Savannah, Albany and Gulf Rail Road, May 1863 (archive.org, scanned by Emory University, marked public domain): a Confederate road.
- Lehigh Valley Railroad report for 1865 (archive.org). Batch 014 used the 1864 report.

## Money

- None of the sources says coin or paper. The Savannah report prints only a dollar sign, so its currency is "dollars as printed", not Confederate dollars.

## Choices

- The Pennsylvania returns are dated 1861 by the oath or note at their end. They print no year-end date, so `fiscal_year_end` is empty.
- Expense lines are whole-year bills, unit "year". Crew pay totals have an empty `kind` and sit in costs, because the number of men is not given and they are not a wage rate.
- "Other articles" cargo lines were left out.
- The Savannah 1863 report's freight income for calendar 1861 ($58,301.02) was left out: the report calls it "nearly $35,000 less" than $97,491.80, which does not fit.
- The seven roads have no wage rates and no freight rates, so those two files are empty.

## Mismatches

- Savannah: the president's page prints motive power as 63,211.84 and its list adds up to 252,680.56. The superintendent's list prints 66,211.84, 33,178.39 and 35,274.50 and does not add up to the same total. The first set is used and the others are kept as facts.
- East Pennsylvania: cargo lines add to 108,518.8 tons, printed total 108,518.5. Net and gross tons are mixed.
- Erie and North-East: 387,178 tons on one page, 220,725 in the cargo list. The cents of passenger earnings cannot be read, so that field is empty.
- Delaware and Hudson: the last digit of total earnings is faint; the two lines add to 13,863.32.
- Hempfield: one digit of the passenger count is damaged, so it is empty. The surplus fund repeats the expense figure and is not used.
- All other totals used were added and agree.
- Lehigh Valley 1865: "Chains" is printed in the expense list and corrected by hand on the scan to "Chairs"; the quote keeps the print.

## Skipped

- returnsofrailroa00mass (1862): batch 326 had already read the pay pages named in the brief.
- ehistory.osu.edu (Official Records): showed a request-verification page in the browser. Left alone, nothing used.
- docsouth.unc.edu: not opened; its terms were not checked.
- Mine Hill and Schuylkill Haven report for 1863: a machine-text summary showed tonnage and no rates or pay; scan not opened.

## Gaps

- No pay by job and no freight rates were found for these railroads.

## After the check
- 105 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
