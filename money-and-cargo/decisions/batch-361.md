# Batch 361 - Unusual cargo worldwide, part two

- 60 records: 13 rates and 47 shipments. No fares, wages, costs or accounts were found for this topic, so those files hold only a heading.
- Sources: the Norwegian government railway report for July 1885 to June 1886, the Polish goods tariff for narrow-gauge railways of 1925, one US Fish Commission bulletin of 1886, and four House of Commons questions.
- Norway: "1884-85" means the operating year from 1 July 1884 to 30 June 1885. "Tons" is kept as printed. The goods table on printed page 30 covers a little more track in the second year, so the two years are not fully alike; each summary says so.
- Norway, 1884-85: the report brackets Eidsvold-Hamarbanen and Rørosbanen together for milk, so they are one row. Bergen-Vossbanen has a dash for tons that year.
- Poland: the money is printed only as "gr", so the currency field says "gr (as printed)". The build script does not know "gr" as a sign for money; it was accepted for this run only, without changing the shared script. Corpses, milk and live fish have no price of their own in this tariff: they pay by goods class.
- Poland: the first address (eli.gov.pl) gave a server error 500 in the browser. The same document was read at the Polish parliament's own address (api.sejm.gov.pl), used in earlier batches.
- Fish cars: the bulletin names no railroad. The names of the men in charge of each car are left out of the quotes with "...".
- Milk 1896: the figures come from a member's question. The minister answered that the companies "put in force the rate mentioned". The page does not say published or paid, so rate_kind is empty.
- Shrimps 1893: "company'e" and "Continens" are printed that way on the page.
- PDF links hold a number such as ?n=4 so that the page opens at the right place; each was loaded exactly as stored.

## Totals

- Norway milk income: the lines add to the printed totals in both years (127,116 and 142,893 kroner).
- Norway milk tons: the lines add to 24,634 and 29,080 against printed totals of 20,161 and 22,968. A footnote explains it: milk that used two or more lines is counted once in the total.
- Norway goods table: all kinds of goods add to the printed totals (878,367 and 956,733 tons).
- Fish cars: the three cars add to 74,805 miles, and free plus paid miles add to the same.

## Seen but not used

- Hansard, 13 March 1893, Irish fish at 57s 6d and 30s a ton: already in batch 163.
- Hansard, 13 March 1893, fish "brought inland" from Milford and Neyland: the page does not say by rail.
- Hansard, 29 July 1890, 2d for returning empty milk cans: the minister would not accept the question's figures as accurate or complete.
- Hansard, 25 June 1908, beef rates: the question was asked but no rates were given.
- About 14 other Hansard pages were checked through the page fetcher and showed no usable rate.
- The California railroad commission decision of 1912 (case 295) is about ordinary live stock.

## Sites skipped

- npshistory.com, govinfo.gov (two documents) and ssb.no files nos_iv_075 and nos_v_132: the page fetcher got a client error; not opened in the browser. Another ssb.no file, nos_iii_033, was read by the page fetcher without trouble and was used.
- railway.gov.lk: its rules for automated reading could not be read; not opened.
- library copies on natlib.govt.nz side addresses and gazette.howison.co.nz came up in searches and were not opened.
- archive.org, price of milk book: the page fetcher hit its own limit; not read.

## Gaps

- No price or quantity was found for silk trains, ostriches, elephants, bees, ice, flowers, newspapers, coffins or circus trains beyond what earlier batches hold.
- Nothing after 1925.

## After the check
- 60 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
