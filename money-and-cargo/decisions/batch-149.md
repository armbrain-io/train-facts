# Batch 149 decisions: Switzerland and Belgium, 1843 to 2018

All pages were read on December 25, 2026.

## Sources used

- Belgian state railway reports to parliament for 1844, 1899, 1907 and 1913 (scans on the parliament's own sites, lachambre.be and dekamer.be): freight tariff of 1844, coke, rails, ties, fuel, loaded wagons, traffic and receipts, average receipt per passenger 1865 to 1913.
- Thurbo AG (Switzerland): annexes 1 to 6 of the 2018 collective labor agreement (pay bands and extra pay), and page 28 of the agreement itself (start date).
- Swiss Federal Office of Transport, decision of January 10, 2017 on Crossrail AG, pages 1 and 2 (locomotive drivers' pay in 2014).

## Choices

- Money is written "francs" or "centimes" as printed. The Belgian pages print "fr."; the Swiss pages print "Fr.".
- In the Belgian scans the figures 3 and 5 look alike. Every figure used was checked: ties by adding purchase and creosote, traffic and receipts by the printed differences, rails by the printed percent or franc rise, coke by the printed quantities and values. Two sets were read only by eye at high zoom: the fuel prices of 1906 and 1907 (14.17 and 17.13) and of 1912 and 1913 (16.86 and 20.63).
- Left out because the 3 or 5 could not be settled: average fuel prices of 1898 and 1899, tie prices of 1844, coke cost at Ostend and Ghent in 1844, the daily wagon hire of 1843 and the wagon price with a loaded return, and several years of the average receipt per passenger.
- Fuel prices of 1906, 1907, 1912 and 1913: the sentence prints no unit, so per_unit is empty.
- 1912 and 1913 receipts: the total is after a negative line for extraordinary receipts. The report changed how it counts season-ticket travelers for 1912 and 1913, so the average receipts of those two years were not used beside the older ones.
- 1899 wagons: the report itself warns that 1899 counts stations on lines taken over and 1898 does not. Only 1899 was used.
- 1844 tariff: the wagon-hire rates per 100 kilograms (line d) and the reduced rate in line e were left out; line d is a worked-out figure for hired wagons and line e covers an unnamed part of class 2.
- Thurbo: the amount is the bottom of the pay band and the top is in extras. The standard year of 2,000 hours is told in the summary. The annexes do not name the country, so the country, company and start date are cited from page 28 of the agreement, which says the annexes are part of it.
- Crossrail decision: the SBB and BLS starting pay is the union's claim and the Crossrail pay is the company's own statement. Both are told in the summary.
- Game notes cover only what the rows show.

## Skipped or not reached

- alptransit-portal.ch (Federal Archives document of 1909): the page fetcher got a client error, so it was not opened in the browser.
- Das Eisenbahnwesen der Schweiz (archive.org, 1913-14): word searches for pay and rates found nothing; not opened.
- Swiss statistical yearbook for 1928: opens in the page fetcher, but the railway and price pages were beyond the part it reads; not opened in the browser.
- swissvotes.ch, Swiss officials' pay law of 1949: pay by class only, with no railway jobs, so not used.

## Gaps

- No Belgian railway pay by job was found: the state reports give staff numbers, not pay.
- No everyday prices were added, and nothing between 1914 and 2013.
- Thurbo annexes: the page footers mix the dates 1.1.2018 (pages 5 and 9) and 1.10.2018 (pages 4 and 10). Page 10 also announces a change to night time credits from January 1, 2019; it does not touch the money amounts used.
- The checker reread every page used and found the figures correct; see batch-149-check.csv for changes to summaries, quotes and source types.

## After the check
- 89 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
