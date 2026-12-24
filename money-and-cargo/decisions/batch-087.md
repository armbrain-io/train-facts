# Batch 087 - Uruguay, Paraguay, Central America and Jamaica, 1855 to 1980

- Main sources: the UN economic commission's report "El transporte en el Istmo Centroamericano" (CEPAL, September 1953; scan on the commission's own archive), "The Railways of South and Central America" (1914 manual, University of Illinois scan on archive.org) and a 1961 UN report on Latin American railway equipment (Paraguay).
- PDF page is printed page plus 16 in the 1953 report and plus 2 in the 1961 report. Scan page is printed page plus 13 in the 1914 manual.
- Year is left empty where a table prints no date (Guatemala and Honduras tariffs, all wages, all fares, Panama charges). The report came out in 1953 and mostly uses 1951 data; the summaries say so.
- El Salvador tariffs: a footnote says the figures include increases from November 1952 (coffee) and February 1953 (other cargo). Those years are used. Only the railway part, without port charges, is in the amount.
- Tariff rows leave rate_kind empty, because the pages do not use the words published, paid or average.
- Money: the 1953 report prints US dollars or US cents for most lines, córdobas for Nicaragua's accounts, colones for the Costa Rican Pacific line, gold colones for Northern Railway fares, pounds for the Salvador Railway, and quetzales (with a dollar sign) for the 1951 Guatemala accounts. In the 1914 manual pounds were taken where both are printed; the North Western and East Coast lines of Uruguay show only dollars.
- Which ton: "short ton" is used only where the page prints 2,000 pounds, "tonne" only where it prints metric tons. Otherwise the unit reads "as printed".
- Split financial years are kept as printed.
- "Thousand" is written in the currency or quantity where the table is in thousands.

## Oddities in the sources
- Guatemala coffee table (page 13): freight equals total less port charges in every row, but several printed cents-per-ton-km figures do not match freight divided by distance (for example San José 9.00 over 120 km is 7.5, printed 6.6). The dollar amounts are used.
- Running cost table (page 15) heads its first two columns both 1947. The title says 1946 to 1951, so the first is probably 1946; only 1948 to 1951 are used. Those columns add up.
- Banana exports of 206.6 thousand: metric tons for 1950/51 on page 9, short tons for 1951 on page 11.
- Guatemala 1951 loss: 6.8 thousand in the table, 6,865 quetzales in the text. Income, cost and freight columns add up.
- El Salvador division: the table prints 2,244,064 passengers and 401,031 tons under 1950, but the text gives 2,244,000 and 401,000 for 1951 and calls them increases on 1950. The text is followed. The 1946/47 Salvador Railway row is left out because income, ratio and profit do not fit together.
- Nicaragua 1950-51: income parts add to 13,478 against a printed 13,480, and the surplus is one lower than the subtraction gives. Other columns used add up.
- Standard Fruit bananas are left out: bunch counts on page 56 do not match the tons on page 55 for 1951.
- Costa Rica Pacific line, farm and industrial machinery: 9.2 colones a tonne does not match its 2.8 cents per ton-km, so the row is left out.
- Guatemala passenger fares are given only as staying within the legal ceiling, so there is no fare row.
- The Jamaica figures carry no year of their own, so year is empty.

## Sources skipped or not used
- No site refused the browser. The page fetcher returned an error for a page image of the 1914 manual, though it could read the same book's record and word search; batches 057 and 086 cite the same images.
- HathiTrust only, so not opened: the 1925 and 1927 US government railway surveys of Central America and South America.
- The Handbook of Jamaica scan on archive.org is a Google scan and was not used.
- Uruguay's official law site has yearly tariff decisions of the state railway (AFE), but the pages give only percentage rises, not prices.
- World Bank reports opened for Uruguay, Paraguay and Jamaica had no railway tables.

## Gaps
- Nothing before 1907 and nothing after 1958. No Uruguay or Paraguay freight rates, fares or wages, no Uruguay after 1913, only one Jamaica row, no quebracho, wool, sugar or bauxite rows, and no everyday prices such as bread or lodging.

## Added by the checker
- Northern Railway of Costa Rica fares (page 92): 0.028 and 0.018 gold colones a mile, at the printed 2 to the dollar, do not give the 1.7 and 1.1 US cents per kilometer printed beside them. The printed fares are kept and the clash is noted in the rows.
- Pacific line of Costa Rica: the tariff table prints 116 km, the text 115 km.

## After the check
- 110 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
