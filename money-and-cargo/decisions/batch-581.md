# Batch 581 - Brazil, Venezuela, Ecuador and Bolivia, 1870 to 1920 (Brazil, with two Ecuador fares)

## Sources used (page images read in the browser on archive.org)
- Brazilian federal railway statistics for 1910, printed 1913 (item estatisticaferro1910uniao): title page, index, and printed pages 94 to 97, 118, 119, 132, 133 and 139. Scan page is the printed page plus 47.
- Ecuador, Bulletin No. 64 of the Bureau of the American Republics (item cu31924021200054): printed page 38, which quotes a US consul's report dated March 1, 1884. The title page says 1892, revised to April 1, 1894.
- Neither details page shows a licence line, and neither mentions HathiTrust or "Original from". Both were opened in the browser during the check. The libraries named are the Finance Ministry library in Rio de Janeiro and Cornell University.

## Choices
- Money is entered as "Brazilian réis (printed with $)". The tables used print only the $ sign, but page 139 of the same book heads the same 1910 averages "em réis" and prints 048 where page 119 prints $048.
- Income and spending are the two "Total" columns. Where both were readable, the parts were added up and agree with the totals used.
- No balance is printed in this table, so net result is empty.
- Averages on page 119 were checked by dividing income per tonne by income per tonne-kilometer. This matches the printed average haul on page 95 for the lines used, except Leopoldina e ramal: about 278 kilometers against 293,5 printed. Its tonne-kilometers divided by tonnes give about 277.
- Row 27 is named "ramal de Campina Grande" on pages 94 and 132 and "ramal do Bonito" on page 118. The rates and fares use the shared part, Recife a Limoeiro.
- Row 20 is "Goyaz" on page 118 and "Goyaz - Formiga a Bambuhy" elsewhere. Each row keeps its own page's name.

## Left out
- Spending of Sul de Pernambuco: the print looks like 755:661$010, but its parts add up to 755:661$090.
- Goods totals of Central do Rio Grande do Norte and Central do Brazil, and several small cargo figures: smudged digits. This includes rubber on the Central da Bahia and manganese and iron ore on the Central do Brazil.
- The cargo row of Sumidouro: the readings miss its printed total by 6 tonnes, so only the total was used.
- The odd printed averages per tonne of "carga" for the Rede Sul Mineira and Recife a Limoeiro were not used.

## Gaps
- No rows for Venezuela or Bolivia: no open handbook with new fares, rates or prices turned up in the searches.
- No railway pay or everyday prices. A machine summary of the Ecuador handbook's text showed no railway fares, freight rates, pay or food prices.
- No cacao cargo is listed as a column in the Brazilian table.

## After the check
- 150 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.

## Recheck of Brazilian money signs (January 1, 2027)
- 434 rows from batches 133, 156, 177, 198, 302, 399, 464 and 483 print amounts in the Brazilian réis form (for example 1:200$000). Their currency field now says so, so the sign is not read as US dollars. Amounts are unchanged. Changes are logged in each batch check file.
