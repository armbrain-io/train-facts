# Batch 403 - freight rates, Dutch East Indies (Indonesia) and Turkey, 1880 to 1885 and 1924

## Sources used
- Dutch government colonial reports (Koloniaal Verslag) of 1883, 1884 and 1886: Leiden University scans on archive.org, marked public domain.
- US commercial handbook on Turkey, 1926, on archive.org, marked public domain. The page has a small "Digitized by Google" line and no "Original from" mark.
- All numbers were read on the page pictures.

## Choices
- The page prints f for guilders. Small raised figures after the cents are further decimals (f 0,08⁶⁹ is 0.0869).
- For the state lines, 1882 and 1883 come from the text of the 1883 and 1884 reports. 1881, 1884 and 1885 come from the comparison table in the 1886 report. Row names of that table are on the left page (n361) and most figures on the right page (n362), so quotes join them with "...".
- rate_kind is "average" only where the page says gemiddeld (on average). It is empty for the per-ton and parcel rows of the 1886 table.
- The state tariff was printed as a proposal in the 1883 report. The 1884 report says it came into force on trial on 1 January 1884, so its year is 1884. It has two parts: a fixed fee and a kilometer rate. Each part is its own row.
- The fixed fee of f 1,00 is printed once with a bracket for classes 2, 3 and 4.
- Turkey, 1924: the wheat rate from Angora to Constantinople was removed in the check. The page does not say it was by rail and names no railway.

## Checks
- Every printed average per ton-kilometer was divided out from the per-ton average and the average distance. They agree to the last digit, give or take one.
- Eastern lines, 1883, per ton: 7.097 in the 1884 report and 7.095 in the 1886 report. The first is used and the summary gives both.
- Western lines, 1882, per ton-kilometer: 0.0982 in the 1883 report and 0.0983 in the 1886 report. The first is used and the summary gives both.
- No row repeats the 1880, 1881 or 1887 rates in batches 373 and 381. The 1880 Batavia-Buitenzorg average per ton was already there, so only its ton-kilometer figure was added.

## Skipped
- Indonesian Wikisource copy of the 1925 state railways book: typed text under a share-alike licence. Not used.
- 1922 colonial report, image n587: a freight average there belongs to Suriname, not the Indies.
- 1900 and 1895 colonial reports: traffic and income, no freight averages or tariffs found on the pages searched.
- Austrian trade report of 1903 and La Turquie économique of 1906: word searches showed no rail freight prices beyond those already in batch 065.
- Law collection Corps de droit ottoman, volume 4: the Damascus-Hauran text gives no goods tariff, and the Baghdad pages opened (174 and 178) hold none.
- World Bank, the Turkish official gazette, HathiTrust and kitlv-docs were not opened.

## Gaps
- Greece: no freight rate found. Nothing for Indonesia after 1885 or for Turkey. The reading budget ran out.

## Build
- Built through a small wrapper outside the repo that adds f as a money mark. Do not rebuild after the check.

## After the check
- 91 records kept, 1 removed (a rate not shown to be by rail). `tools/build.py` must not be rerun for this batch from the old data file.
