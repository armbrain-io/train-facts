# Batch 289: United States, cargo carried by small railroads

- Result: 78 shipments (tons by cargo) and 12 average freight rates, for eight Colorado railroads in the year ending June 30, 1885. Reading stopped there because the batch had reached its target.
- Gap: everything comes from one state, one year and one book. Nothing was recorded for the 1870s or 1890 to 1919. The leads file lists reports for other years and states.
- Source: First Annual Report of the Railroad Commissioner of the State of Colorado (printed 1886), a Google scan open on archive.org with no HathiTrust mark. Each figure comes from the company's own return; the company name and year come from the first page of that return.
- Checks: for all eight roads the tons add up exactly to the printed total. They were also compared with the commissioner's summary table (scan pages n88 and n89). The first reading was mostly from the full page picture; the independent check then reopened every cited page, read the cargo and rate tables in close-up, and found no wrong figure (changes are in batch-289-check.csv).
- Units: the tables print "tons" and do not say how many pounds. The year is the company year ending June 30, 1885.
- Mismatch, Denver, Utah & Pacific flour: its return prints 1,650 tons, the summary table 1,640. Only 1,650 fits the printed total. Both are kept.
- Mismatch, Golden, Boulder & Caribou: the percent column (coal 96.04) does not fit the printed tons (coal is 99.6 percent of them). The tons agree in three places and were kept. Its ton-miles also work out at 6.0 miles a ton on a road of 5.09 miles.
- Mismatch, Greeley, Salt Lake & Pacific: through tons (16,196) and local tons (42,183) add up to 58,379, but the page prints 59,379. The cargo tons add up to 59,379. The through and local tons were not recorded.
- Georgetown, Breckenridge & Leadville: freight earnings divided by ton-miles give 25.67 cents; the page prints 25.65. The printed figure was kept.
- Left out: the Denver and New Orleans average rate, printed as the fraction 1 1/3 cents; "average rate to move all freight" lines, whose meaning is unclear; and very small cargo rows on five roads (cut-offs from 20 to 80 tons).
- Left out as too large for this batch: Denver and Rio Grande (1,003,666 tons), Burlington, Santa Fe and Union Pacific.
- Sites refused or blocked in this batch: none. HathiTrust and the other sites already marked as refused were not opened.

## After the check
- 90 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
