# Batch 093 - Hungary, Romania, Bulgaria and Serbia before 1919

106 records: 11 rates, 25 fares, 22 wages, 11 costs, 35 accounts, 2 shipments, plus 6 game notes. All figures were read on page images on archive.org.

## Sources used
- Statistical handbook of Hungary, 1885 (scan from the University of Toronto): results of 17 Hungarian railways in 1883 (p. 427), horse tramways 1880 (p. 430), farm day wages 1881 and 1882 (p. 137-140).
- Baedeker's Austria-Hungary, 11th edition, 1911 (University of Toronto): Hungarian zone tariff and luggage tariff (p. 438-439), fares from Kronstadt to Predeal and Bucharest (p. 562), two lodging prices.
- La Roumanie économique, 1876 (University of Toronto): Bucharest-Giurgiu line 1870-1874 (p. 214), traffic of the conceded lines in 1874 (p. 216), grain prices and farm pay (p. 101), salt haulage (p. 201).
- La richesse de la Roumanie, 1916 (Boston College): goods and passengers 1886-1914 (p. 83).
- Servia by the Servians, 1909 (Cornell University Library, funded by MSN, no Google mark): railway results 1890-1908 (p. 297-298). The scan has no separate title page; the date is from the copyright page.
- La Bulgarie sous le prince Ferdinand, 1909 (University of Toronto): receipts 1903-1907 (p. 239), grain rates of the Oriental Railways (p. 341).

## Money
- Hungary: Gulden and Kreuzer of Austrian currency in the 1880s, crowns and heller in the 1911 guide.
- Romania: francs; the 1876 book says the franc is called leu. Serbia and Bulgaria: the books print francs, not dinars or leva. Nothing was converted.

## Choices
- Railway names stay as printed, with the English name in the summary. "ung. Th." means the Hungarian part of a shared railway.
- The guide of 1911, the farm pay and salt haulage in the 1876 book, and the Bulgarian grain rates are not dated by their sources: year is empty.
- rate_kind is empty everywhere, because no page says published, paid or average.
- Only 5 of the 19 fare zones are rows. The other zones are on the same page.
- The Bucharest fares name no class; the class field says first, second or third of the fares printed. The Sinaia fares were left out, because the page does not say where they start.
- Ranges (salt 2.20 to 2.80, harvest pay 2.50 to 3.50) are entered at the lower end; the summary gives both ends.
- Farm wages are not railway pay and say so.
- "_words" is set only on rows whose amount is printed split by a money sign (13 fr. 75), without a leading zero (.60), or in words (10 millions et demi).
- To rebuild: tools/build.py, then the translation step. Do not rebuild after the checker has made fixes.

## Sums that do not match
- All 17 Hungarian railways of 1883: income less expenses equals the printed surplus.
- Bucharest-Giurgiu 1874: receipts less expenses make 387,206; printed profit 287,206. The other four years match.
- Conceded Romanian lines 1874: goods are printed as hundreds of millions of "tonnes", which cannot be right (probably kilograms). Not used.
- Serbia 1903: passenger receipts plus "nearly 4,700,000" from goods is more than the printed total.
- Serbia: the page says receipts grow every year, but 1908 is below 1907. Both kept.
- Romania 1914 passengers: "more than double" 1904, but the figures are a little under double.
- Bulgarian grain to Dedeagach: 130.40 francs over 290 km is 0.045 per tonne-kilometer; 0.046 is printed. The memorandum also says the Burgas direction is 70 per cent dearer per unit; its own figures make about 54.
- Kronstadt-Predeal (29.8 km): 1.20, 0.80 and 0.50 crowns on p. 562, but the zone table on p. 438 gives 2.40, 1.60 and 1.00 for 28-40 km. Both kept.

## Sites and sources skipped
- nsi.bg, pretraziva.rs, restitutio.bcub.ro: client error in an earlier batch; not opened. The archive.org copy of the book "Rumania in 1900" was left alone for the same reason.
- real.mtak.hu: "The Millennium of Hungary and its People" carries a "Digitized by Google" mark; not used. The German version (also on archive.org) stops before its transport chapter in both scans.
- The page fetcher sometimes reached its own limit on archive.org; the pages were then opened in the browser. Two page images (Serbia p. 298, Hungary p. 427) were tried in the page fetcher at the end and gave a server error, not a refusal; they open in the browser.
- The full-text search of the Serbian book fails on archive.org; pages were found from the contents list.

## Gaps
- No railway staff pay, no fuel, tie or rail prices, no goods by kind, no Serbian or Bulgarian fares. Nothing before 1870 or for 1915-1918. No consular report with rates was found.


## Check
- All 106 records were reopened on the page images; see batch-093-check.csv. None removed. No amount changed.
- The money of the Bulgarian receipts (francs) is taken from the page before, not from the sentence itself.
- Lodging prices: the guide prints no time unit, so per_unit is empty.

## After the check
- 106 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 22 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
