# Batch 683 - Spain, Baedeker's handbook of 1913

## Source used
- Spain and Portugal, Handbook for Travellers, fourth edition, Karl Baedeker, Leipsic 1913 (archive.org item spainportugalhan00karl, University of California Libraries). Title page opened (scan page n8). The details page gives "NOT_IN_COPYRIGHT", names no licence and does not mention HathiTrust.
- Scan pages used: n5 (money table), n8 (title page), n25, n26 (railway notes), n118, n121, n132, n170, n171, n302, n324, n360, n382, n411, n471.
- Earlier batches used the 1898 edition (255, 350) and the 1908 edition (602) for Spain, and this 1913 edition for Portugal only (295).

## Choices
- No price on the pages used carries a date, so year is empty on every row.
- Route lines do not name the classes. The build tool refuses two rows with the same route and an empty class, so the class field holds only the printed position ("first of the three fares printed"), as in batches 350 and 602. It is not a claim about the class.
- Seven routes are also in batch 350 or 602 from older editions with other figures: Bilbao to Miranda de Ebro, Monforte to Vigo, to Valença do Minho and to Santiago, Valencia to Utiel and to La Encina, Barcelona to Monistrol. Their class field ends with "1913 edition" to keep them apart.
- Money is kept as printed (p. and c.). The money table on n5 gives Spanish money in pesetas and centimes, and its note uses "107 p. 85 c. in Spanish money". "225 p. 5" is written 225.05. Printed fractions such as 2½ are written as decimals.
- Cab, tram, omnibus, hotel and restaurant prices are in costs as everyday prices. Where a range is printed, each end is its own row, or the item says which end it is.
- The fares for Meliana, Burjasot and Bétera have no starting place printed beside them, so from_place is empty.
- "La Encina" as the end of the 70-mile route is taken from the route heading, which also names Carcagente.
- Solares and Ontaneda: the starting place is taken from the page heading (Santander).
- Castejón to Pampeluna: the page prints 1¾ hours, then says the Rápido takes 3¾ hours "only" without saying whether that is for the whole route to Alsasua. The summary gives only the 1¾ hours.

## Left out
- Smudged figures: the second Bilbao to Santander fare; the kilometre tickets for 2000, 2600, 3800, 6000 and 12,000 kilometres; the second price of both half-circle tours.
- Already in batch 602 with the same figures: circular tours Serie A, Serie C and Serie D no. 1, the Montserrat return ticket, the lead seals for trunks, and the deposit and fee for a kilometre ticket.
- Steamers and road diligences.
- No freight, pay or accounts were read.
- No site refused the browser.

## After the check
- 115 records kept, none removed; 36 fixes. `tools/build.py` must not be rerun for this batch from the old data file.
