# Batch 370 - Nigeria, Gold Coast, Kenya and the Uganda Railway, 1906 to 1978

## Sources used (page images read in the browser)
- Nine colonial annual reports, plus the 1950 Gold Coast report for the railway name, on archive.org, Wellcome Collection scans marked public domain: Gold Coast 1931-32 and 1933-34 to 1936-37 (five reports; 1932-33 not looked for) and Nigeria 1933 to 1936. No Google or HathiTrust mark was seen on any page used.
- German Federal Statistical Office country report on Kenya, 1982, page 150. Page 5 says reprint is allowed with the source named.
- House of Lords debate of 11 June 1913 on the Uganda Railway (official web text).

## Choices
- Nigerian years carry the ending year (1933 means the year to 31 March 1933). Gold Coast years are labeled as printed, 1933-34 and so on.
- The name Gold Coast Railway is quoted from the 1950 report, as in batch 225; the 1930s reports say only "Railway".
- Net result: Gold Coast and Nigeria before interest and other charges, with the final shortage or surplus in the summary. Kenya 1978 is the net total loss after depreciation and debt service.
- Uganda Railway rows use "East Africa" as country, as in batch 224. Tons come from the government speaker, passengers from another speaker in the same debate; each field has its own quote.
- Money is printed as pounds without saying whose, so the currency says "as printed". The two rail fares, some Lagos wages and rents and one sleeper price are printed in words and written here as numerals.
- Pay in public works, farms, mines and houses is under costs as everyday prices. Road upkeep per mile is a road cost and says so.
- Only some cargo lines were taken from the longer Gold Coast tables and from the Kenya table; the rest are in leads-370.csv.
- Kenya 1979 is left out of the rows because it covers only January to September (passengers to August).

## Checks
- Nigeria, four years, and Gold Coast, four years: revenue less working cost equals the printed net figure. Year-to-year changes printed in the Nigerian reports all fit.
- Gold Coast goods lines fit the next year's printed changes. The listed lines add up to less than the printed total each year; the reports list only the principal goods.
- Gold Coast passengers 1935-36: printed 3,105,425, but the printed increases of 1935-36 and of 1936-37 both give 3,101,425. Kept as printed and said in the summary.
- Kenya 1978: revenue items add up to the total. Cost items add up to 384,031,199 against a printed 484,031,199, exactly 100 million less. The total fits the printed surplus, so one item has probably lost a digit. No single running-cost item is used.
- Kenya cargo: the row for crop protection chemicals is misprinted ("226 204" under 1977 and 73 under 1978). The totals fit only if 226, 204 and 73 belong to 1977, 1978 and 1979. The row is left out. With it read that way, all other cargo lines add up to the printed totals in all three years.
- Nigeria 1934-35: working ratio is 52.01 percent in the 1935 report and 51.84 percent in the 1936 report. Not used. The printed ratios for 1933-34 (57.59) and 1934-35 also do not equal the printed cost divided by the printed earnings (57.32 and 51.74).

## Sites and sources skipped
- No site refused a page. The archive.org word search hit the fetch tool's own rate cap twice; one search was repeated once and one was dropped.
- House of Lords debates of 1922 (West African trade) and 1925 (Uganda Railway) were seen only through the page reader, so nothing from them is used.

## Gaps
- No freight rates. Nothing for 1914 to 1930, 1939 to 1976 or after 1978, and nothing new for Tanganyika or Uganda after 1912. The 1937-38 Gold Coast report has no goods table that a word search could find.

## Tool note
- Built with a small wrapper outside the repo that adds 27 background facts after the build; the check added 3 more. Do not rerun `tools/build.py` alone for this batch.

## After the check
- 101 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
