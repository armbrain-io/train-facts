# Batch 607: railway freight rates in Mexico, Honduras, Panama, British Guiana and Peru, 1890s
- One source: US Special Consular Reports, Vol. XII, Highways of Commerce, issued 1895 and reissued 1899 (archive.org item highwayscommerc00commgoog). The details page says NOT_IN_COPYRIGHT; it does not name HathiTrust or "Original from". No earlier batch used it. Every rate was read on the page image.
- The year is the date of each consul's signed report: Mexico May 25, 1894; Panama June 1, 1894; British Guiana June 2, 1894; Honduras March 29, 1895. No date was found for the Peru report on the pages read, so the year is empty there.
- Mexico prints "cents" or "$" without saying whose money for freight, so the currency is "as printed". The Sonora fares name both United States and Mexican currency.
- The source's own conversions to US cents (Peru, Honduras) are not copied. The Honduras one (.0455 cent for 1 centavo) does not fit its 2½ pesos ($1.14) on the same page.
- rate_kind: "average" where the report says so, "published" for the Paita and Piura "general schedule", otherwise empty.
- The pages read do not say which goods were in each class, so the cargo is the class name.
- The Merida and Izamal and the Merida and Campeche rows use the rates the report says apply to them too.
- Panama's third to sixth classes and Peru's second, fourth and fifth classes print no unit of their own; the unit is the one printed with the class before. The summaries say so.
- The Demerara weight classes print no charging unit, so per_unit is empty.
## Left out
- Unclear figures: Mexican Central class 3; Mexican National class 2 (Laredo line); Monterey and Mexican Gulf class 1 carload; Merida and Valladolid third class; all Sonora cells with fractions and the whole Sonora class 3 column.
- The Mexican Railway range (scan page n57): its fractions were not checked in close-up.
- Peruvian Central Railway: the report promises its schedule, but none is on scan pages n138 to n140.
- Passenger fares on the same pages (see leads-607.csv).
## Sites
- The archive.org word search for lumbermarketswe00commgoog gave a server error, so that book was not read. No site refused a page read. Two long archive.org search addresses were rejected by the page fetcher for length.

## After the check
- 101 records kept, none removed; 7 wording fixes. `tools/build.py` must not be rerun for this batch from the old data file.
