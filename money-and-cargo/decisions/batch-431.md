# Batch 431: Indochina, Thailand, Vietnam and the Philippines, 1885-1990

105 records: 38 freight rates, 30 fares, 3 pay rows, 34 costs. No accounts or shipments: the years on the pages read are already held by earlier batches.

## Sources
- Commercial directory of Manila, 1901 (archive.org scan of a University of California copy): the passenger and freight tariffs of the Manila-Dagupan Railway, printed pages 199 to 203, and the hack tariff, page 117.
- Annual reports of the United States War Department for the year ended June 30, 1901, report of the Philippine Commission, part 2, printed page 486: one conductor's salary for March 1900.
- Printed laws of the Philippine Commission, printed pages 471 and 472: the 1.5 percent payment on two branch lines.
- German country report on Thailand 1982, tables 12.5 and 12.7, printed pages 143 and 144. Batch 397 recorded its reprint notice (reprint allowed with source credit); that page was not reopened here.

## Choices
- The tariffs carry no date of their own, so the year is empty. Every summary says the directory is dated 1901.
- The passenger tariff does not say single or return, so per_unit is empty.
- Printed pages 202 and 203 have no money heading. Pesos comes from printed page 200, the first page of the same freight tariff. The three-figure columns are read as thousandths of a peso, because the mark for zero stands in the peso column beside the short distances. This is a reading, not something the page explains.
- Goods classes are not explained in the directory.
- Ten of the 28 stations beyond Manila were used for fares and four for goods, to avoid padding.
- The Thai table is headed as agreed hourly rates, but its two 1980 columns are explained in footnotes as average rates in Bangkok and average gross hourly earnings. Both are kept as separate rows. Trades outside the railway are in costs.
- The conductor's name is on the page and is left out here.
- The build script was run through a small wrapper that also accepts "Ps." and "per cent" as money marks. tools/build.py was not changed.

## Checks
- Every goods, livestock, carriage, luggage, funeral and special train price used equals a fixed price per km times the distance (1st class 0.047 pesos per 1000 kilos per km, 2nd 0.033, 3rd 0.024, 4th 0.020), with a floor at 20 km. The page prints 38 49 for parcels to Calasiao, where the same rule and the luggage column give 38 40; that row is not used.

## Skipped
- lawphil.net: court decisions there print pay for railway workers, but the site's licence is non-commercial. Read through the page reader only; nothing used.
- elibrary.judiciary.gov.ph (Philippine Supreme Court): the page reader returned stored copies, but the site itself showed a maintenance page and "Not Found", so no link could be tested. Nothing used; see leads.
- chanrobles.com: carries a copyright notice; terms not read; nothing used.
- quod.lib.umich.edu: says its material is for educational and research purposes; not used.
- zenodo.org article on Philippine railroads (1907): the file downloads instead of opening, so it was not read.
- archive.org search address: asked for twice through the page reader, returned an error, not tried again. Earlier notes say not to use it.
- FRASER, HathiTrust, Gallica, core.ac.uk, worldbank.org, nso.go.th and vbpl.vn: not opened.
- German country report on Thailand 1973: pages 25 and 29 were read. It has no railway pay, and its railway years are already held.

## Gaps
- Nothing new for Indochina, Vietnam or Siam before 1970. Philippine railway pay is one man's salary. No Thai fares were found.

## Process note
- Some browser calls were sent several to a step instead of one at a time. No site showed a check.
