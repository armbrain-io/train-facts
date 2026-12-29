# Batch 100 - France, 1830 to 1950, from unused leads

- Sources, all read from page scans on archive.org: Annuaire statistique de la France, volume 1934 (title page n2, printed 1935) and volume 1911 (title page n4, printed 1912), and the second volume of a railway operating course given in 1867 and printed in 1868 (title page n10). The page fetcher opened the archive.org records of all three books without a refusal. The 1911 yearbook was already used by batches 027, 028 and 092.
- Money: French francs and centimes as printed. The books do not say old or new francs, so neither do the rows. Nothing was converted.
- Numbers: "1.933" is written 1,933, "34,17" is 34.17, "0 fr. 50" is 0.50. Quotes keep the printed form. "..." in a quote joins the heading, the row name and the figure of one table cell.
- Years are calendar years as printed. No financial year end is printed for a single company, so that field is empty.
- 1932 accounts use the results table (millions of francs). Freight and passenger receipts by network are printed in another table in thousands; they do not add up to the total there (parcels and extras are separate), so they were left out.
- Milk, beer and ore tariffs and the beer taxes have no printed date, so year is empty. The page calls them tariffs but does not say published or paid, so rate_kind is empty.
- Milk receipts for 1865 have no money name in the table, so currency is empty. The tariffs beside it are in francs.
- Rail contract prices: the table prints "price per tonne" without a money name; the text about the table (n244) gives its 1828 and 1846 prices in francs.
- "_words" is set by the data file only on rows where the money sign splits the number ("0 fr. 50"); the data file checks those amounts itself.
- Pay rows are for coal mines and town trades, plus tram drivers and conductors. No main-line railway pay by job was found.

## Total checks
- Milk 1865: litres and receipts of every company add up exactly. The Nord total is 37,377,085 in its table and 37,377,086 in the summary.
- 1932 results: length adds up; receipts, expenses and net add up within 1 million. The expense table (n200) gives 12,797 million against 12,768 million: the Nord is 21 and the Midi 7 million higher there. No reason is printed on the pages read.
- 1932 passengers and passenger-kilometres add up. Tonnes by network add up to more than the total because goods crossing two networks count twice (note 2).
- 1932 average fares match receipts divided by passenger-kilometres (within 0.01). Average goods receipts do not match receipts divided by tonne-kilometres (State network 34.17 printed, about 27.33 by division). Every row says so.
- 1929 trams: printed net differs by 1 franc from receipts less costs.
- 1841 to 1910 table: receipts less expenses equal net for every year used, and net per kilometre times length was used to settle blurred lengths (743 km for 1843).

## Left out on purpose
- 1852: printed net 99,890 does not fit receipts less expenses (79,890).
- Orléans milk tariff "0 fr. 17" and "0 fr. 25" a litre: receipts divided by litres give about 0.018, so the decimals look misprinted.
- Mantes milk receipts: first digit badly printed (the total less the other stations gives 80,322.50).
- Underground miners 1934, whole of France: 35.37 does not fit the four quarters (35.55 to 35.58).
- Rail contracts dated 1863 or 1865 and the Est contracts of 1846: the 3 and the 5 look alike there.

## Sources skipped
- No site refused, blocked or showed a CAPTCHA. Gallica, HathiTrust and the other barred sites were not tried.
- The 1833-34 course, the 1837 Lyon-Marseille study and the 1839 book by the Saint-Étienne-Lyon builder are Google scans on archive.org; not opened, to stay clear of the ban on such copies.
- Transports et tarifs (1908): one page of chapter VII opened, no prices on it.

## Gaps
- Nothing for the 1880s to 1900s except yearly totals, no railway pay by job, nothing for the 1940s, and no company accounts between 1906 and 1932.

## After the check
- 99 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 9 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
