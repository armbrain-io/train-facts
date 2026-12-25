# Batch 162: Netherlands, railway pay by job, fares and everyday prices

## Used
- Dutch government gazette, 7 December 1998: pay agreement for railway track and signal firms (Railinfrastructuur), pages 3, 7, 12, 13, 30, 31, 38, 39.
- Dutch government gazette supplement, 2001: pay agreement for rail freight (Goederenvervoer over het spoor), pages 3, 5, 10, 32, 34, 36, 37, 38.
- Baedeker, Belgium and Holland, 5th edition printed 1878 (University of California scan) and 14th edition printed 1905 (University of Toronto scan), both on archive.org with no Google mark.

## Choices
- The 2001 pay table is one year past the end of the brief. It is kept because it prints pay in guilders for freight train drivers, shunters and wagon inspectors, which the dataset did not have.
- The 1998 agreement never prints the word gulden, only the sign f, so its currency is "f (as printed)". The shared build script does not know that sign in the form "van f 27". The batch was built with a private copy of the script that has this one extra money mark; the shared script was not changed.
- 1998 pay table: footnote 1 says the government order has no retroactive force. The agreement's own scale date is 1 April 1998. Page 39 announces later rises without amounts; not used.
- 1998 jobs are linked to pay by the pay group printed on pages 30 and 31. Several jobs share a group and so share a rate.
- 2001 monthly table (page 32) does not print "per month" or the money. Page 34 prints the same table per contract hour in guldens, and page 5 says monthly pay is the rate per contract hour times the contract hours. The two tables agree for the steps used (for example 88.13 times 36 is 3,172.68 against 3,172.81 printed; the hourly table is rounded).
- Step 7 is used because the table puts ages 15 to 20 beside steps 1 to 6. Step E needs 5 years at the maximum and a good review.
- "Machinist BB" is translated as limited-duty train driver: page 37 says the job covers shunting and limited train movements. Track jobs named "Machinist" in the 1998 list were left out because the page does not say if they drive trains or machines.
- Both guides are undated for each price, so year is empty and the source type gives the printing year. The 1878 guide does not name classes. Three 1878 routes already in batch 038 were not repeated.
- Hotel prices are printed as ranges and kept as two rows, lower and upper end.

## Sites skipped or not used
- objects.library.uu.nl document 1874-307915: the page fetcher got a client error; not opened in the browser. Document 1874-234979: fetcher could read it, the browser only downloads it; left as a lead, nothing taken.
- A page-search request on archive.org for the 1905 guide failed on one server with a client error; the same public search on the item's own server worked. The 1878 search was once rate limited.
- dbnl.org results were not opened, as instructed.
- Dutch parliamentary papers 1901-1904, 1913-14 and 1916-17 (ten found by search, checked with the page fetcher only): no pay by railway job.
- L. M. Hermans, 1903 strike pamphlet (marxists.org): only a general day wage example with no job; not used.

## Gaps
- No railway pay by job before 1998, no freight rates, nothing for the 1850s, 1860s, 1930s, 1940s or 1970s to 1980s.

## After the check
- 71 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
