# Batch 159: South Africa, thin decades

## Sources used
- Statistics South Africa, land transport release P7162: issues of December 2013, December 2015, October 2020, December 2024 and June 2026. The freight and passenger tables were read on the page images.
- South African parliament debate of 17 March 1977 on hansards.org.za (typed copy).
- The Emigrant's Guide (London, undated), scan by Toronto Public Library.
- Cape Times report of November 2026 on Metrorail monthly fares, checked December 25, 2026.

## Choices
- The land transport tables name no railway, so the railway field says it is the national rail total. Years are calendar years. Passenger totals come from a second page of the same release, linked on those facts.
- Monthly freight rows are given for 2012, 2020 and 2025 only, to show the seasons and the drop in April 2020. The other years have yearly rows only.
- Each year is taken from the release named on its row. Later releases can revise the figures. December 2013, December 2015 and October 2020 were marked preliminary.
- The table title says income is "at current prices", meaning the prices of each year.
- The 1970-71 and 1975-76 passenger counts are dated by the later of the two years. The speaker does not say if they are financial years.
- The police sergeant's pay has no year because the speaker gives none.
- The emigrant guide prints no date on its cover. The year is empty. Page 93 says the sea cable was laid in 1879, so the text is later than that. The guide gives two different prices for an assisted sea passage to Natal (£5 on the advertisement, £10 on page 89); neither was used because it is not a railway or everyday price.
- Pay of farm workers and artisans is in costs, not wages, because it is not railway work.
- Old Metrorail fares are in the summaries only, because the report does not say when they began.

## Totals checked
The twelve months add up exactly to the printed freight tons and freight income for all eight full years. The checker added the passenger months too: journeys and income match the printed totals for all eight years.

## Checker
- The build script does not know "R180" as a money sign. The Metrorail table context is the report's opening sentence, which does pass; each currency fact still quotes its own line with the R amount.

## Sites skipped
- nla.gov.au: bot check page. Not opened.
- libdspace.ufh.ac.za (Emigrants' Guide to South Africa, 1893): connection timed out in the browser. Not used.
- archive.org search inside the 1875 Cape handbook and the 1895 Natal handbook broke off, so tables had to be found by turning pages. Six pages of the Cape handbook were opened and held nothing to use.
- wiredspace, DRISA, HathiTrust, core.ac.uk and openknowledge.worldbank.org were not opened.

## Gaps
- No new freight rates per ton.
- Little before 1890: only undated Natal prices.
- Nothing for the 1980s, 1990s or 2000s. The parliament debates in the leads file are the best next step.

## After the check
- 54 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
