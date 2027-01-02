# Batch 602 decisions: Spain and Portugal, fares and everyday prices in a 1908 guidebook

92 records: 67 fares and 25 costs, plus 2 game notes. Everything was read on the page image on January 2, 2027.

## Source

- Spain and Portugal, Handbook for Travellers, third edition, 1908 (archive.org item spainportugalhan00karlrich). The details page lists it as not in copyright, from the University of California Libraries, and names no other library copy service.
- Scan pages used: n10 (title page), n18 (money), n25 to n28 (railway notes), n342, n434, n495, n649, n729, n788.
- Earlier batches used the 1898 edition (255, 350) and the 1913 edition (295), so this edition is new.

## Choices

- The guide does not date its prices, so year is empty. Each summary gives the title-page year.
- Spanish money is recorded as pesetas and céntimos because page n18 explains "p." and the 100 céntimos. Portuguese money stays "rs. (as printed)" because no page read spells it out.
- "_words" is set where a fare is printed as "18 p. 25": the decimal point is ours, the quote is as printed.
- Route fares are printed without class names, so class is "first/second/third of the three fares printed".
- Monforte to Vigo and Lisbon to Oporto are also in batches 350 and 295 from other editions. They are kept because the figures differ. The summary names the edition; the class field holds only the class.
- Miles printed with a half are in the summary, not in the distance field.
- The guide calls Lisbon's lifts and inclined railways by one heading, so the class says "lift or inclined railway".
- Lisbon cab hire by the hour is printed at the same price for the old town and the suburbs. Only the old-town rows are recorded.
- The country quote on most rows is the title page, which names both countries. The town decides which one.

## Left out

- Kilometre ticket printed between 3200 and 4400 kilometers: its distance is smudged. The mile figure for 3200 kilometers is unclear too and is not given.
- Tour ticket from Port Bou to Hendaye: both prices are smudged.
- Lisbon lift No. 5: one fare has an unclear digit. Transfer on No. 6 was left out with it.
- Train from Bétera: the page read does not name the other end of the fare.
- Ranges (railway meals, porter, platform ticket) and the hire of a pillow or rug: already in batch 255 from the 1898 edition.
- Ferrol steamer and the Santiago road coach: not railway fares.
- The guide prints 7450 miles and, on the page before, "7540 M." for the longest kilometre ticket. The fare list's 7450 matches 12,000 kilometers; the per-kilometer example with 7540 was not used. That example says about 5.5 c. per kilometer in 1st class, but 792 p. for 12,000 kilometers is 6.6 c. The row says so. The 1240-mile example (8.25 c.) fits its price.

## Gaps

- No freight rates, pay or accounts were read. Fares north of Oporto and many Spanish routes in this edition remain (see leads).

## After the check
- 92 records kept, none removed; 33 fixes logged. The 2000 km distance on FARE-602-001/002 has one smudged digit, kept because the page also prints 1240 miles. `tools/build.py` must not be rerun for this batch from the old data file.
