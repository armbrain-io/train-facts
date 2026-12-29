# Batch 083 - India and China, 1901 to 1958, mainly pay

## Choices

- Main sources: Prices and Wages in India (25th issue, 1908), the Indian Labour Year Books for 1948-49 and 1958, US Bureau of Labor Statistics bulletin 755 (1943) on India, and the US Commercial Handbook of China (1926).
- Where the scans come from: the handbook is a University of Illinois scan and says public domain. The Labour Year Books are Digital Library of India scans. Bulletin 755 is on FRASER (Federal Reserve Bank of St. Louis). The archive.org record of Prices and Wages names no source library; the title page carries an old library stamp. No page used has a Google or HathiTrust mark.
- The page fetcher opened the archive.org records or text for these books, but got a server error on the two single page images it was tried on. The page images were read in the browser. A checker may need the browser too. The fetcher also read the text of bulletin 755.
- Money: India in rupees (decimals of a rupee in 1908 and 1943, annas and pies for the 1947 running allowance). China in several kinds: cash, cents in "big money", Mexican dollars, Chinese (yuan) dollars, local Mukden dollars, Japanese yen on the South Manchuria Railway, and US dollars in the Canton table. Each row says which.
- The build tool's money check does not know "cash"; it was added in a wrapper outside the repo. The tool itself is unchanged.
- The 1926 handbook dates only some figures. Rows with no printed year have an empty year and say so. That covers Canton, Mukden, Tientsin, the Hankow prices, the transport costs, the South Manchuria rates and the Canton-Kowloon rates and fares.
- Mukden: the table does not say per day, so the unit is empty.
- 1947 pay scales are written as printed, for example 260-15-350: start at Rs 260, steps of Rs 15, stop at Rs 350. EB is printed in some scales with no explanation on the page. The table prints only Rs; that basic pay is counted by the month is shown on page 194 of the same book. The scale accepted by the government is used, not the committee's proposal.
- The three class IV scales are called "the present position" in the 1948-49 book, so their year is empty. The first scale is faint in the scan: 30, steps of a half, 35.
- The subsistence levels found by the court of inquiry have no date in the bulletin, so the year is empty.
- Canton-Kowloon rows are under Hong Kong, because the page describes the British section run by the Hong Kong government.
- A leading zero is left off where the page leaves it off (.72, .055).
- "_words" is set on two rows only, Canton coolies and mechanics, because the dollar signs inside the printed range defeat the check.
- Quotes of table rows leave out the dot leaders. Where the page prints a row label on two lines, the lines are joined.

## Totals checked

- Railway staff 1940-41: the five groups add up to the 666,365 staff. The pay rolls add up to 354,898,209, against 354,968,355 printed; the source says itself that its total is not the exact sum. Yearly averages were checked by division. The monthly figure for staff on Rs 30 to 250 (Rs 94) is not a twelfth of the yearly one (Rs 1,108), so only the yearly figure is used.
- Lahore workshops: monthly pay agrees with daily pay times working days, within rounding.
- South Manchuria Railway: the text beside the table gives $2.60 and $1.05 US for 100 miles at 42 cents a yen, which agrees with 0.0625 and 0.025 yen a mile.

## Left out

- Jharia pay for December 1938 is credited to a book published in 1938, so it was not used.
- Skilled pay at Cawnpore jumps from Rs 15 in 1899 to Rs 36.25 in 1901 and back to 13.46 in 1902 with no explanation; not used.

## Sites skipped

- digi.econbiz.de (Royal Commission on Labour report, 1931): the page fetcher was refused with "Access Denied". One page had been opened in the browser at the same moment, before that answer came back. Nothing from it is used and the site was not opened again.
- fraser.stlouisfed.org, Monthly Labor Review files for November 1930 and May 1932: the fetcher got a client error, so they were not opened. Bulletin 755 on the same site opened normally in both.
- indianrailways.gov.in: the browser timed out. The fetcher gave a summary of the wage table, but no number was taken from it.
- cia.gov reading room: the document addresses returned only the site's general page, so there is nothing on railway pay in the 1950s from there.
- dspace.gipe.ac.in was not opened: earlier batches met a bot check there.
- archive.org China Handbook 1937-1943: the record names no library and no scan source, only a private uploader, so it is not cited.
- Land and Labour in China (1932): the part of the text that the fetcher could read has no pay figures.

## Gaps

- China: no pay by railway job was found, and nothing after 1926. The pay rows for China are town and factory wages.
- India: nothing for the 1960s and 1970s. No railway accounts were added.

## After the check
- 108 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 31 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
