# Batch 089 - East Africa, Sudan, Rhodesia, Mozambique, Madagascar and Ethiopia, 1896 to 1980

- Main sources: World Bank appraisal reports of 1958 on the Rhodesia Railways and the Sudan Railways, the West German statistical office's country reports on Madagascar (1973) and Ethiopia (1968), A Manual of Portuguese East Africa (1920), the Beira and Rhodesia time table of February 1939, the Rhodesia Railways time table of November 1959, and British government reports on Tanganyika (1934), Kenya (1954 and 1962) and Northern Rhodesia (1961).
- Where the scans come from: the Manual is a Cornell University Library copy, and the Tanganyika, Kenya and Northern Rhodesia reports are Wellcome Library copies, all on archive.org; none carries a Google or HathiTrust mark. The two time tables were uploaded to archive.org by individuals and name no library or other website as the source (batch 059 used the same two).
- The two World Bank reports were once restricted. The Bank now publishes them on its own documents site.
- Batch 059 already has Beira fares from both time tables, East African Railways accounts for 1948 and 1954-59 and Kenya prices for 1947 and 1959. This batch uses Salisbury fares, Kenya prices for 1954 and other years only.
- Years: Rhodesia Railways years are the ending year (the report prints "Year ending March 31 1957"). The Sudan report prints only split years such as 1956/57, so they are kept as printed.
- Undated rates (Rhodesia chrome, coal and copper, the Sudan average, porters' pay in Portuguese Nyasaland): the year is empty.
- Money: the Rhodesia, Mozambique and Tanganyika sources print a pound sign without naming the pound. FMG is kept as printed. The $ in the Mozambique book is the Portuguese sign; its page 152 gives the escudo as the unit of money. The other lines in that book are printed in pounds.
- Rhodesia Railways tons and receipts for a ton-mile are for the lines north of Bulawayo; the money is for the whole railway without road trucks and catering.
- Rhodesia receipts for a ton-mile, 1950, 1953 and 1955: rate_kind is empty because the table does not say average.
- Madagascar wages: the footnote on each year's column says minimum (1962) or average (1966) and is in the summary.
- Ethiopia: the 1,002 km match the two lines in the footnote (696 + 306 km). The page does not say whether the traffic figures cover both lines.
- Farm, gold mine, bus and building wages are not railway pay and say so or carry no railway name.

## Totals checked
- Rhodesia cargo tons (1946, 1952, 1957), Rhodesia operating results, Sudan cargo tons (1951/52, 1956/57) and railway receipts 1956/57, Madagascar income and spending (all of 1964-68) and line totals for 1970 and 1971 all add up.
- Sudan 1956/57: railway receipts are 8,273 thousand in table 13 and 8.5 million on page 9; table 13 also has 222 thousand of other railway income, which would explain it. All operations come to 10.6 million in table 13, 10.8 on page 9 and 10.9 on page 14.
- Beira-Salisbury: revenue less expenditure is one pound off the printed net in several years (1913 is used here). The Shire Highlands Railway is one pound off in 1913 and in 1915.
- Madagascar: the line-by-line tons add to more than the network total from 1967 on; the report says the difference cannot be explained.
- African pay on the Rhodesia Railways in 1957 is 105.4 pounds in annex 2 and 108 on page 3; the row says so.
- Lourenzo Marques 1915: the text and the table on the same page differ (803,179 and 775,852 tons).

## Not used
- libsysdigi.library.illinois.edu (yearly colonial reports on East Africa and Nyasaland): the library has shut the old server and sends visitors to a notice. No other copy was looked for.
- The Red Book 1909 and the Uganda Blue Book 1915 on archive.org: both scans are marked as digitized by Google.
- openknowledge.worldbank.org, HathiTrust, gallica.bnf.fr and istmat.org were not opened.
- World Bank transport report on the Sudan, 1972: read by the page fetcher only, not cited; now a lead.
- No human check appeared.

## Gaps
- Uganda on its own, Eritrea, Mozambique after 1918, Malawi after 1915 and all railway accounts after 1968 are still missing. No fares for Sudan, Ethiopia or Madagascar were found. Nothing before 1902.

## After the check
- 99 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 10 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
