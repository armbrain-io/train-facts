# Batch 346 - the Netherlands: freight rates in the 1880s, fares 1871 to 1964

All numbers were read on page images.

## Sources used
- Railway Rates: English and Foreign, printed 1886 (archive.org, Google scan without a HathiTrust mark): printed pages 54 to 59 and Appendix III, pages xii to xvi.
- Dutch railway handbook printed 1876 (archive.org): page 531, usual fares per kilometer.
- Two editions of one travel guide, printed 1871 and 1891 (archive.org): Dutch routes that batch 188 had left as leads.
- West German federal statistical yearbooks 1954 and 1965 (Mannheim University Library scans, one PDF per page): Dutch fares in guilders, 1950 and 1952, and Amsterdam-Bern fares, 1958 and 1964.
- US consuls' report on labor in Europe, 1884: food prices in Rotterdam.

## Choices
- Books do not date their prices, so year is empty; the summary gives the printing year. The model contract circular is dated 1885 by the contract form on the page before it.
- The tariff for goods passing between Dutch railways (page xiii) prints 0.10, 0.06 and so on under the word "Cents". The next page prints figures of the same size under "Fl." (guilders), so the unit contradicts itself. Those rates were left out.
- The fourth rate in the circular (100 kilograms to 3 tons) has an unreadable fraction (2⅓ or 2½) and was left out.
- Printed fractions are written as decimals: 1½ cent is 1.5, fl. 0.02½ is 0.025, 17½ miles is 17.5.
- Six more of the exceptional port rates on page 55 were not used. They add nothing new.
- 1871 fares Rotterdam-Utrecht and Amsterdam-the Helder are the same as fares already in batches 038 and 162, so they were left out. Amsterdam-Utrecht and Utrecht-Arnheim differ from the 1878 guide and are kept.
- The handbook also prints Dutch fares in centimes (10,5, 8,4 and 5,2). It calls them approximate, so only the fares in cents are used.
- The 1954 yearbook gives fares by distance, not by place. The first line is valid "until 31 January 1950" and is filed under 1950.
- Amsterdam-Bern fares are in Deutsche Mark because the yearbook changed the foreign parts into that money itself.
- None of the figures used come from a table with totals.
- A scratch copy of the build script knows two more money signs (hfl and c.). The shared script was not changed.

## Skipped sources
- archive.org word search for the 1876 handbook: client error in the page fetcher. Not tried by any other route; pages were turned instead.
- search.library.wisc.edu (consular report page): browser not allowed. Skipped.
- fraser.stlouisfed.org, HathiTrust and the Utrecht and government repositories: not opened, as instructed.
- dbnl.org: one page was read by the page fetcher only; nothing taken.
- International Labour Office reviews of 1924, 1925 and 1931: no Dutch railway pay in the parts the fetcher could read. Its 1923 report on the Netherlands covers hours only.
- Economisch-Statistische Berichten 1922, 1923, 1930, 1932, 1935, 1937, 1939, 1950, 1952, 1954, 1955, 1956, 1959, 1961, 1973 and 1974: checked with the page fetcher; no clear new fare, rate or pay row. The June 1930 page was read on the scan: it gives only the size of a potato freight cut (0.18 and 0.15 cent per kilogram over 100 km), not the rate itself.
- Delpher newspapers were not opened.

## Gaps
- No railway pay by job was found. Nothing before 1871, no freight rate after 1886, and no fares for 1892 to 1949.

## After the check
- 101 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
