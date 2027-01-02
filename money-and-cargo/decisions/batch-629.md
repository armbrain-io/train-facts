# Batch 629 - United States railroad pay by job on numbered railroads, report dated 1890

- Source: US Commissioner of Labor, fifth annual report, "Railroad Labor" (archive.org item railroadlabor00labogoog). The details page states no licence limit, does not name HathiTrust, and says the book was digitized by Google from the University of Michigan library.
- 113 pay rows: average daily pay of conductors, engineers and enginemen on each numbered railroad, from printed pages 90, 92 and 94 (images n97, n99, n101). Region groups come from printed page 15 (image n22).
- The railroads are unnamed in the report, so the railroad field is the printed road number. No name was inferred.
- The table prints no year, so the year field is empty, as in batch 228. The quote showing the country is on image n19; batch 228 read it and it was not opened again here.
- Engineers and enginemen are two separate tables in the report and are kept apart.
- Employees paid by the mile, trip, piece, contract or commission are left out of these tables (printed headnote). Every summary says so.
- Half cents are printed as "½" and written as decimals. Only those rows carry the "_words" switch.

## Checks by adding

- People: the roads add up to the printed totals in all three tables (conductors 5,184; engineers 2,974; enginemen 998). Left-out roads were counted in this check.
- Average pay weighted by the number of people: enginemen 3.186 against 3.19 printed. Conductors give 2.645 against 2.63 printed, and engineers 3.202 against 3.22½ printed. These two do not match, and the pages read do not say how the overall average was worked out. It was not resolved.
- Engineers by region group, worked out the same way, also come out 2 to 7 cents below the group averages in batch 228. Where a group is one railroad (31 and 58) the figures are identical.

## Left out

- Unclear digits: conductors on roads 18, 29, 42, 50 and 55; engineers on roads 6, 10, 11 and 53; enginemen on road 15.
- Engineers on roads 31 and 58: already in batch 228 as the Southwestern and Northwestern groups.
- Road 38 is listed under engineers with no figures.

## Gaps

- No hours, days worked or related costs: the pages read do not print them.
- Images n91, n92 and n94 (baggagemasters, baggagemen, blacksmiths, brakemen) were seen but not used; see the leads file.
- No site refused the browser.

## After the check
- 108 records kept, 5 removed for an unclear last digit: WAGE-629-063, 088, 094, 100, 104 (engineers on roads 18, 46, 52; enginemen on roads 3, 16). Weighted averages of the printed figures do not match the printed conductor and engineer averages (2.645 against 2.63, 3.202 against 3.22½); no cause found. `tools/build.py` must not be rerun for this batch from the old data file.
