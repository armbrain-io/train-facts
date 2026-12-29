# Batch 445 - Africa 1950 to 2000, passenger fares and freight rates

## Sources used

- Kenya government Economic Surveys for 1981, 1984, 1985, 1989, 1990, 1995, 1999 and 2001 (Kenya National Bureau of Statistics, knbs.or.ke): the yearly railway traffic table with income per tonne-kilometer and per passenger-kilometer.
- British government report to the United Nations on Tanganyika for 1952 (Wellcome Collection copy on archive.org, marked public domain): printed fares and goods class rates.
- Colonial Office report on Sierra Leone for 1956 (same collection, marked public domain).

## Choices

- Kenya: `rate_kind` is "average" only for 1978, where the survey says "average revenue". The later tables print "Revenue per tonne/km" without the word, so the field is empty and the summary says it is an average.
- Kenya: where surveys overlap, the later survey was used if it was read. Years: 1978 from the 1981 survey, 1979 from 1984, 1980 to 1983 from 1985, 1984 from 1989, 1985 to 1989 from 1990, 1990 to 1993 from 1995, 1994 and 1995 from 1999, 1996 to 2000 from 2001. 1989 and 2000 are provisional in the survey used; a later survey may have revised them.
- Kenya income is in Kenya pounds to 1995 and in Kenya shillings from 1996, as printed. The per-kilometer figures match 20 shillings to the pound and 100 cents to the shilling.
- Kenya accounts for 1978 were not added: batch 370 has that year from another source with different figures.
- A footnote in the 1995 survey says freight income was revised to calendar years from 1986 and includes "other coaching". Earlier years may not be calendar years.
- Tanganyika goods rates are the low and high ends of the class range. The report does not name the goods.
- City bus fares in Dar es Salaam are entered as everyday prices.
- Sierra Leone: average income per ton-mile and passenger-mile is not printed, so none was worked out. Gross spending includes special works and is not entered as running cost.

## Mismatches

- Kenya, every printed average was checked against income divided by traffic. Small gaps: 1978 (printed 25.4 cents, worked out 24.7), 1979 (25 against 24.5), 1982 (39 against 37.9), 1993 (221 against 222.7).
- Kenya 1984 first came out as 4,040 thousand tonnes and 54 cents (1985 survey), then 3,655 thousand and 55 cents (1989 survey). The later one is used.
- Kenya 1986 journeys: 3,563 thousand in the 1990 survey, 2,563 thousand in the 1989 survey. Left empty, both kept as facts.
- Kenya 1980: the 1981 survey gives 23.5 cents, the 1985 survey 24. The later one is used.

## Skipped

- pdf.usaid.gov: the browser could not connect (tried twice). No figure from it is used; three reports are in leads.
- World Bank papers, HathiTrust, core.ac.uk and other barred sites: not opened.
- German country reports: Kenya 1973 and the 1962 volume on Ivory Coast, Upper Volta and Sierra Leone hold no fares or rates according to the page reader.
- UK Commons debates: two East Africa index pages checked with the page reader, no rates seen.
- Economic Survey of the Colonial Territories 1951 (archive.org): the page search did not answer; in leads.

## Gaps

- No row for French-speaking or Portuguese-speaking Africa, Nigeria, Ghana, Sudan or Southern Africa in this batch.

## Independent check, 29 December 2026

- All 84 records compared with the cited pages. No printed number was wrong and no record was removed. Changes are in batch-445-check.csv. `tools/build.py` must not be rerun for this batch from the old data file.
- Kenya reuse terms: the website footer says "Copyright 2026 © Kenya National Bureau of Statistics | All Rights Reserved"; no terms page was found. The title pages of the 1981, 1984, 1989, 1990, 1995, 1999 and 2001 surveys say copyright reserved and "Extracts may be published if the source is duly acknowledged". The 1985 survey prints no notice on its title pages.
- Tanganyika and Sierra Leone reports: archive.org says "This work is available under the Creative Commons, Public Domain Mark".
- Sierra Leone 1956: gross receipts cover railway and port together, so the revenue field was emptied.

## After the check
- 84 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
