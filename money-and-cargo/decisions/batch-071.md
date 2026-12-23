# Batch 071 - Brazil and the rest of Latin America, 1880 to 1980 (not Mexico or Argentina)

- Main sources: the Central do Brasil report for 1942, the Dourado railway report for 1930 (São Paulo coffee line), the Companhia Paulista report for 1959, the Brazilian transport yearbook of 1970, "Railways of South America, Part III: Chile" (US Commerce Department, 1930) and "Ferrocarriles colombianos", volume 2 (Bogotá, 1923).
- The archive.org scans name a holding library as contributor (Finance Ministry in Rio de Janeiro, Boston, Toronto). The Paulista report is on the São Paulo State University railway memory site and carries the state archive's stamp.
- Money: the 1930 Dourado sums are milréis, printed contos:milréis$réis and kept that way. The 1942 report prints its whole 1920-1942 tables in cruzeiros, and the 1970 yearbook prints its whole 1959-1968 tables in new cruzeiros (NCr$); both are kept as printed and the summaries say so. Colombian sums are printed "$" only, so the currency says so. Antofagasta accounts are pounds, shillings and pence.
- Colombian numbers printed "0-08" are written 0.08. Those rows carry the amount quote themselves and use the "words" switch, as do the deficits printed without a minus sign and the Chilean taxes printed in words.
- Freight charts in the 1942 report (sugar, lard, flour, shoes, fish, eggs) print no date, so year is empty. They print no weight either. The unit is tonne: page 106 sets freight beside the average price per tonne (class C-14 at 400,00), and page 108 gives the lard and sugar chart figures per kilogram, which only fits a tonne.
- Class C-14 rates for 1940 and 1942 are dated by the table's own columns ("Em 1940", "Atual") and by the page on the 1942 increases.
- Colombian tariffs other than Amagá are undated ("tarifa vigente"), so year is empty. The Pacífico freight tariff does not print the weight it applies to, and this is kept in the unit.
- The Santa Marta banana charge (12 gold centavos a bunch, page 601) is a legal maximum, so it is not a rate row.
- Average income per tonne-kilometer or passenger-kilometer is marked "average" or explained; it is not a ticket price.
- The Paulista minimum wage line does not print a pay period, so per_unit is empty.
- Dourado, Paulista: the reports rarely name the country. The country facts quote the title page with São Paulo (Dourado) and the yearbook list under the State of São Paulo (Paulista). Yearbook rows quote page 67, except Vitória a Minas, which quotes the contents page.
- Dourado goods column (page 7): for 1930 the "mercadorias diversas" total already includes coffee (page 23), so the two are not added.
- Sabana: the 40 km length comes from an undated station list, so route_length is empty.
- Tin and cocoa on the Bolivian section of the Antofagasta line are filed under Bolivia.

## Totals checked

- Central do Brasil 1942: income parts, cost parts and profit all add up. The averages used were recomputed from income and traffic; the 1932 suburban fare average does not match its own figures and was left out.
- The same report gives three different goods incomes for 1942: 217.669.497,20 (accounts, coffee apart), 285.688.465,00 (statistics) and 115.720.459,00 (a study without ore). The statistics row says so.
- Dourado: balances match for the years used. The text and the table differ slightly for 1930 (2.514:918$574 against 2.514:724$674). The 1930 goods weights add up to 73.503.360; the income column as read is 18$000 off, so only coffee income is used, which page 30 confirms.
- Paulista: the six income headings add up to the total for 1955, 1957 and 1959, and income less cost equals the balance.
- Yearbook: income less cost equals the printed loss for every row used. Vitória a Minas 1968 tonnes and income add up; the 1966 income column does not as read, so 1966 is not used.
- Chile: State Railways southern section commodity groups and the Antofagasta columns for 1921, 1925 and 1927 (Chile) and 1927 (Bolivia) add up.
- Colombia: left out because they do not add up as read: Pacífico 1919, Sabana 1917 and 1920, Santa Marta 1917.

## Skipped

- archive.org item losferrocr1911guat (Costa Rica, 1911): the site's text search failed with an error, so the book was not read. Kept as a lead.
- archive.org item ferrocarrilesdel00urug (Uruguay, 1895): only the record was read; it is about a cancelled concession, so it was not opened.
- One text search on archive.org was rate limited and not repeated.
- HathiTrust and the World Bank repository were not opened.

## Gaps

- Nothing before 1914 and nothing after 1968. No Peru, Uruguay, Cuba, Central America, Ecuador or Venezuela.
- Only one wage row; no bananas by weight or number; no rubber shipments.

## After the check
- 118 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
