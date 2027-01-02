# Batch 525 decisions: Italy, passenger fares from an undated guide catalogued 1860

72 records, all passenger fares by class. The brief asked for 100 to 140 rows over Italy, Spain and Portugal; research stopped at the usage limit, so there are no rows for Spain or Portugal and no freight or luggage rates.

## Source

- Viaggio in Italia, nuovissima guida, tenth edition, Milan (archive.org viaggioinitalian00fabi). The scan is open on archive.org and was made from a Getty Research Institute copy; it is not a Google scan.
- The title page (n8) prints no year. archive.org catalogues the book as 1860. Page 192 (n237) mentions an accident in 1860, so the text is not older than that. The fares carry no date, so year is empty in every row.

## Choices

- Figures were read on page images on January 1, 2027. In this small type 3 and 5 look alike, so lines were enlarged and compared with other digits on the same line.
- Left out as smudged or damaged: first class Milan to Bergamo, third class Bergamo to Brescia, first class Naples to Castellammare, and the distances Turin to Arona, Milan to Bergamo, Padua to Venice and Naples to Salerno.
- Turin to Alessandria by Vercelli: the line prints no money name, so currency is empty.
- Naples lines are priced in "gr."; the unit is kept as printed.
- Naples to Caserta (n673) is left out because the line does not say it is a railway fare. Turin to Paris (n64) is left out because part of the trip over Mont Cenis was not checked as rail.
- No line names a railway company, so railroad is empty.
- The script's list of money marks lacks "gr." and "fr" without a dot. The batch was built with those two marks added for this run only; tools/build.py is unchanged.

## Sums

- Alessandria to Bologna: the three legs read give 20.70 in first class, 15.60 in second and 11.45 in third, against 24.40, 18.55 and 13.65 for the whole route. The last leg, Modena to Bologna, was not found, so the sum cannot be checked.
- Milan to Venice: the legs add up to the printed 23 in second class. In third class they add up to 16.05 if the damaged Bergamo to Brescia fare is 2.75. In first class the four clear legs give 24.30 and the smudged Bergamo fare starts with 5, well under the printed 36.65.

## Overlap

- Batch 164 has Naples to Castellammare at 50, 35 and 25 grani from a book printed in 1843; this guide prints 36 for second class and 25 for third. Both are kept.

## Sites

- No site refused the browser. One archive.org text search address failed and another server answered.
- Opened and not used: Bradshaw's Continental guide bub_gb_w3dKAAAAYAAJ (dated July 1887). Checked through the page fetcher only: bradshawsmonthly00lond (catalogued 1878), and bradshawsillust01chargoog and bradshawsillust03bradgoog (no fares by class found in the part read).

## After the check
- 72 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
