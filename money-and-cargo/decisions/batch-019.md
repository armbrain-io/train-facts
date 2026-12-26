# Batch 019 - Britain, 1830-1849

- Every number was read from page images on the Internet Archive. Main sources: Whishaw's railway survey (the scan is the 1842 printing), two railway statistics handbooks by Salt (1848 and 1850), and one page of a wage history of 1900 for farm pay.
- Whishaw often prints fares, wages and coke prices without a date. The year is left empty for these, even where the same page dates some other figure. The check emptied 22 years that had been inferred that way.
- Money keeps the printed form. In tables, "93 12 0" means pounds, shillings and pence. Old decimal points printed mid-height are written as ordinary points (1.961). Dots in a quote show skipped leader dots, columns or repeated headings.
- Legal maximum charges from the 1846 Acts are marked `published`, and the summary says they are legal maximums. They are ceilings, not prices charged. The amount is the "highest maximum"; the summary also gives the "lowest maximum".
- The 1845 page for the Liverpool and Manchester does not name the railroad; the page before it does, and the railroad fact links to that page.
- The Arbroath and Forfar coke price is on the last page of that chapter, whose page heading already names the next railway (Ardrossan and Johnstone). Its railroad fact links to the facing page.
- The Dundee and Newtyle pay list gives totals for groups of men. They are not divided per man.
- Accounts that do not cover one year say so: Grand Junction (eighteen months), Dundee and Arbroath, Liverpool and Manchester line, and York, Newcastle and Berwick (half years).
- The 1846 and 1848 national totals include Ireland.
- The Newcastle and Carlisle page is poorly printed and 8 can look like 5 or S. Its 1838 and 1839 passenger counts were checked against the printed daily averages.
- The Stockton and Darlington yearly coal tonnage is the author's own estimate from trains per day.
- Farm pay comes from a later book that translated wages into pecks of wheat. It gives no wheat price, so none is recorded.

## Totals checked

- These add up exactly: London and Birmingham costs and revenue, Grand Junction expenses, Liverpool and Manchester line 1845, Dundee and Arbroath, the national returns for 1846 and 1848, and the Christmas 1847 parcel tables.
- Dundee and Newtyle pay list: the lines (over two pages) add to £1,951 2s, but the book prints £1,651 2s.
- Newcastle and Carlisle, 1837-1839: receipts less disbursements give £101,674 5s 2d, but the book prints a profit of £108,316 6s 11d. No profit is recorded. The 1839 cost items named on that page add to £598 14s 3d less than the stated total; the book does not say the list is complete.

## Sites skipped and gaps

- No site blocked the work.
- Not opened: Lardner, Tuck, Bradshaw guides, company half-yearly reports and the parliamentary papers themselves. Returns are quoted at second hand from Salt. See `leads-019.csv`.
- Missing: bread and lodging prices, insurance, prices of rails and ties, 1840s wages by job after 1840, company accounts for 1841-1844, the Great Western, and Wales.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

A second recheck is logged as batch 230 (see `batch-230.md`). It removed COST-019-006, which was only an upper limit.
