# Batch 020 - Britain, 1850-1869

- Every number was read from page images: seven books or articles, six on the Internet Archive and one on Dickens Journals Online (University of Buckingham, which publishes its own scans).
- Main sources: a railway reform book of 1865, a stockbroker's comparison of company accounts for 1854 and 1855, a book on railways of 1868 that quotes the Board of Trade returns, an essay of 1854 on London's food supply (read in an 1860 collection), and a magazine article of June 1857 on railway pay.
- Machine text was used only to find pages.
- The year is left empty when the page does not date the figure. That covers the average fares, excursion fares and goods classes (book of 1865), the workman's tickets (book of 1868), and the yearly fish and meat tonnages (essay of 1854). Those rows say so in the summary.
- The four goods classes are the author's average of the charges Parliament allowed. They are ceilings, not prices charged. The list has `published` as the nearest kind, and the summary explains it.
- Accounts: the year is the source's own label for all companies. For the South Eastern and the Caledonian and Dumbartonshire, the source's "1854" or "1855" ends on 31 January of the next year; the closing date is in its own field.
- In accounts, revenue is traffic receipts only. Sundry receipts and balances brought forward are left out. Route length is given only where the source shows the same mileage for both half-years.
- National figures cover the United Kingdom, so they include Ireland.
- The magazine article gives its railway a made-up name, so the railroad is empty in the pay rows.
- The sources print railway names with and without a hyphen. "London and North-Western Railway" follows batch 019; the others ("South Eastern", "South Western") are written without one.
- Raised decimal points are written as ordinary points in values and kept as printed in quotes.
- Farm wages for 1850 come from a table of counties. The same table gives bread, meat and butter prices but prints no weight, so they are not recorded. The per-week cottage rent is printed beside the yearly figure.

## Totals checked

- All the 1854 and 1855 company accounts used here add up: halves to years, and passenger plus goods to total traffic.
- The table of country-killed meat adds up to 36,487 tons.
- Live animals sent to London in 1853: the pigs column adds to 127,882, but 127,852 is printed. The fault is in the "driven in by road" row, which adds to 30 more than its printed total. No row used here is affected.
- United Kingdom, 1860: the two receipts add to £100 more than the printed total.
- United Kingdom, 1863: they add to £29,000 more. The 1865 book gives goods receipts of £16,634,689, which brings the sum within £180 of the total. Both figures are noted.
- United Kingdom, 1865: they add to £547 less than the printed total.
- United Kingdom, 1859: merchandise is 22,005,737 tons on one page and 27,005,737 on another page of the same book. The second fits the book's later sums. The row keeps the first, and the second is a separate fact (amount_conflicting).
- Imported cattle, 1866: the value per animal times the number does not give the printed total; the row says so.
- Edinburgh and Glasgow fare war: the table heads the fares as return tickets, but the distance is one way and the text only says "regular fare".

## Sites skipped and gaps

- No site refused the browser and no human check appeared. HathiTrust was not opened, as instructed; it holds the Royal Commission on Railways evidence.
- The Internet Archive's search inside a book failed with a server error, so later parts of long books were found by turning pages.
- One page image on Dickens Journals Online (an 1851 piece on the excursion train tax) was not found at the address tried.
- Missing: beer, prices of rails and sleepers, coke prices, insurance, lodging, company accounts between 1856 and 1865 and after 1866, parcels rates, and rates between named places.

## After the check
- All 99 records kept; 53 had quote, name or summary fixes. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.

## Book date (added later)
- The railway reform book cited here as 1865 prints 1864 on its title page. Summaries and source labels were corrected.

## Second recheck
- Logged as batch 270 (see `batch-270.md`). All 99 records kept, no amount changed; 91 records and one game note had quote, summary or field fixes.
- Two notes above are out of date: the "1865 book" is dated 1864, and the page after the farm table does give bread, meat and butter per pound (they are recorded in batch 092).
