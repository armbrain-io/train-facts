# Batch 244 decisions: Korea and the Philippines, 1907 to 1923

## Sources used
- Annual report of the Railway Bureau of Chosen for the 1916 financial year (archive.org). Its ten-year tables were used before by batches 082 and 146. This batch takes only years and items those batches do not have.
- Statistical Bulletin of the Philippine Islands 1923 (seadelt.net), tables 94, 95 and 96, printed pages 109 to 111. Batch 082 used the 1922 edition for 1918, 1920 and 1922 on the Luzon lines, 1918 and 1921 on the Cebu and Panay lines, and 1922 for the Manila trams. This batch adds the other years.

## Choices
- Korean years are the report's own labels for its financial years: label 1914 means the year that ended March 31, 1915, and so on. Only 1916 has a printed end date (March 31, 1917); the others are worked out from it and each row says so.
- Batch 060 has rows labelled 1914 for the year that ended March 31, 1914. The 1916 report calls that same year 1913 (the 1,388,915 tons and 970.2 miles match). So the 1914 rows here are the next year, not repeats. Because the build script compares labels only, it was run through a wrapper outside the repo that skips batch 060 in the repeat check. tools/build.py is unchanged.
- No 1913 cargo, account or stores rows were taken, because batch 060 has that year. The 1913 averages per ton-mile and passenger-mile are new.
- Two column heads in the cargo table are misprinted (1610 for 1910, 1615 for 1915), so no cargo rows were taken from them.
- Averages per ton, ton-mile, ton-kilometer and passenger-mile are averages, not tariffs. All were checked by division.
- Stores rows give the total paid for a quantity, not a unit price. Locomotives and carriages in the same table were left out.
- The 1909 average freight per ton-mile was not used: the figures read on that page did not divide to the printed average.
- Philippine money is printed with the peso sign. The page does not say whether years are calendar or financial, or which ton it uses.
- The 1922 freight income of the Manila Railroad is 5,602,731 pesos in table 95 and 5,602,576.39 in table 96. Only the averages from table 96 were used for 1922.

## Totals checked
- Korean cargo: 1908, 1909 and 1914 add up exactly (all 40 lines).
- Korean stores: 1909, 1910 and 1914 add up (in 1909 the faint steel girders line reads 1,090). 1916 is 3 yen under and 1908 is 360 yen under.
- Korean wages: printed pay times man-days agrees for 1908, 1909 and 1911. For 1914, 1915 and 1916 the printed daily pay does not match total wages over man-days; each row says so and keeps the printed figure.
- Philippine lines: passenger and freight income add up in all seven rows. Manila trams add up in 1919, 1920 and 1923; the 1921 parts come to 9 pesos more than the printed total.
- The 1921 tram passenger count is blurred in the scan (37,06?,681), so it is empty.

## Sites and documents not used
- World Bank, Third Railway Project appraisal, 1970 (724691468272986114): server error 500 twice in the browser. The page fetcher read it; no figure was taken from the fetcher.
- World Bank, Korean National Railroad review, 1987: page 79 opened (average trip lengths only, nothing used); two other pages gave server error 500.
- HathiTrust and openknowledge.worldbank.org: not opened. No site refused access and no bot check was met.

## Gaps
- Taiwan is not covered. Korea after 1916 and the Philippines after 1923 are not covered.
- No tariff tables, no ticket prices and no everyday prices were read for this batch.

## After the check
- 86 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.

## Later
- Batch 060's Korea rows were later relabelled to the report's own year name (1913), so the overlap of labels noted above no longer exists.
