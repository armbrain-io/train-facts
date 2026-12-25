# Batch 212 decisions: Denmark, private railway accounts 1882 to 1922 and Zealand freight rates printed in 1882

All pages were read as page images on December 25, 2026.

## Sources used

- North Funen Railway (Nordfynske Jernbane), "40 Aars Driftsvirksomhed", company report signed in June 1922: annex A (accounts for 40 operating years) and printed pages 3, 5 and 7 to 10.
- "Regler samt udregnede Fragt-Taxter" for the Zealand State Railways, printed in Copenhagen in 1882 (University of Toronto copy on archive.org): title page, printed pages 3 to 9, 12, 27, 31, 35, 36, 74, 75, 114, 115 and 126.

## Choices

- Money is kept as printed: Kr. and Øre.
- Years are the operating years as printed (1883-84). The accounts' closing day is not printed on the pages read, so fiscal_year_end is empty. The line opened on July 1, 1882 and the cover gives "1. Juli 1882 - 30. Juni 1922", but page 7 calls 1883-84 the first full operating year.
- "Antal Rejser" counts journeys, not people, so passengers_carried says "journeys".
- The rate book has a printing year (1882) but no start date for the rates on the pages read, so year is empty on every rate and each summary says why. The post parcel price in the same book is treated the same way.
- Distances are in Tarifmil, as printed. The book's tables give this tariff distance between stations; it was not converted to kilometers.
- Two distances were taken, 10 and 20 Tarifmil, out of 45 in the book. Named goods were put with their class from the goods list on page 31, and hay and straw from the rules on page 7. Rates with fractions of an Øre were left out.
- rate_kind is published, because it is a printed tariff book.
- The rate book does not name the country on the pages read. The country quote is its title page, which names the Zealand State Railways and Copenhagen.
- The rate book was compiled and published by a clerk in the railways' audit office, not issued as an official tariff.
- Pay on the North Funen Railway is printed only as totals per department, not by job, so there are no wage rows. The coal price is printed on page 9 and was checked against tons and cost.

## Sums

- Annex A: all seven columns add up to the printed totals. In all 40 years the three kinds of income add up to total income, and income minus cost equals the surplus.
- Page 8 of the same report differs from annex A by 1 Kr.: cost 58,672 and surplus 48,478 Kr. in 1883-84 (annex 58,671 and 48,479); income 834,400 and cost 717,671 Kr. in 1921-22 (annex 834,401 and 717,672). The annex figures are used and the summaries give both.

## Skipped or not reached

- dst.dk (Danish statistical yearbooks): one new try in the browser ended in a connection timeout. The page fetcher read the 1930 transport chapter, but it gives only a summary, so no figure was taken.
- ui.production.heritage.cvt.dk: the page fetcher got a client error on the Hads-Ning Herreders railway history (1884-1944). Not opened in the browser; the 1898 commission report on the same site was left alone too.
- HathiTrust came up in a search and was not opened.

## Gaps

- No fares, no pay, no state railway accounts, no shop prices except one post parcel, and nothing for 1847-1881 or 1923-1950.

## After the check
- 98 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
