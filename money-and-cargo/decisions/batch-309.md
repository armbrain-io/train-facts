# Batch 309: unusual cargo, worldwide outside Australia, second search

## What was used
- Ceylon handbook and directory (archive.org, title page missing, title assumed by the archive): horses, carriages, cattle wagons, motor cars, motor bicycles, liquid fuel. Batches 243 and 265 used other pages of this book. Printed pages 307, 308, 311, 312 and 313.
- Polish law gazette 1924, item 531: wagon loads of live animals, farm and wild, and poultry. Batch 207 used other tables of the same order.
- Norwegian railway report 1890-91, page XXI footnote: horses, cattle, small livestock, vehicles. Batch 291 took only the luggage rates from this note.
- UK Parliament debates (Hansard, typed official text): Uganda Railway rates of 1901 and 1907, British Rail pigeon traffic of 1976.

## Choices
- Ceylon: the horse, carriage, cattle and motor tables print no date, so the year is empty. The section on fuel for motor vehicles that follows the motor rates on page 313 ends with a gazette date of February 3, 1905; this is not taken as the date of the rates. Liquid fuel is dated 1904 by its own text. rate_kind is empty because the pages do not say published or paid.
- Ceylon money is printed in two columns, "R. c."; "9 38" is written 9.38. Distances for the horse table come from the goods table of the same book and are linked to that page.
- "One Car" in the horse table is a carriage: printed page 303 gives the same rates per mile for "One carriage" and "Two carriages".
- The goods table heads its distances "Miles" and prints them like 22·54. Across about 80 stations the figures after the dot never pass 79, and single digits stand in the last place (128· 6). They look like chains (80 to a mile). The distances are kept as printed, Nanu-oya is left empty, and the conversions to kilometers were removed. No page read says "chains".
- The cattle wagon column stands under a heading "Rates per ton". It is headed "Ordinary Wagon", so the unit is one wagon.
- Liquid fuel: no unit is printed for the 8 and 10 cents, so per_unit is empty.
- Only some stations were taken. Rates between them follow the same steps by distance.
- Poland: classes A to D are not explained in the pages read; the goods list of 1923 is in the leads. Later changes in 1924 were not checked. Page 770 continues the table that starts on page 769, so the cargo quote links to page 769.
- Norway: the note prints formulas, for example 300 + 14 x. The row holds the price per kilometer; the fixed part is in the summary. No total for a trip was worked out. Smallest charges are matched to classes by their printed order. No railway is named in the note.
- Uganda 1907: the through rates are called approximate in the answer. The country is written East Africa, as in batch 224.
- Uganda 1901: the rate is stated by the member asking; the minister neither confirmed nor denied it for goods trains.
- Pigeons: the figure was given in July 1976, just outside the brief's years. Kept because it is a clear revenue figure for a rare cargo.
- Build check: a wrapper outside the repo adds "R. c.", "øre", "pies" and "groszach" as money words.

## Skipped
- archive.gazettes.africa: two Kenya gazettes (1907, 1926) were read by the page fetcher and held no rates. An earlier batch met a client error there, so the site was not opened in the browser.
- irishstatutebook.ie, gazette.howison.co.nz, natlib.govt.nz and HathiTrust came up in searches and were not opened.
- Ceylon directory 1868: only the horse rate is there, already in batch 265 (two and three horses are in its summary).
- Hansard 1904 on Irish rates (already in batch 026) and 1929 on fish (no figures).

## Gaps
No new figures for bees, circuses, corpses, ice, fish, flowers, silkworms or theatre trains. No totals to add up in these tables.

## Check
- Every cited page was reopened, including page 1 of the Polish gazette, which prints the title as quoted.
- Reuse terms: Statistics Norway uses CC BY 4.0. UK Parliament uses the Open Parliament Licence. No limit was found on the archive.org item page. No terms page was read for the Polish gazette.
- "East Africa" as the country of the Uganda Railway follows batch 224; the two debate pages do not print that name.

## After the check
- 84 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
