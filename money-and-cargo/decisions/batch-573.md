# Batch 573 decisions: France 1886 to 1890 and 1895, by company

114 records: 78 accounts, 18 average fare income rows and 18 average freight income rows. All numbers were read on page images on January 1, 2027.

## Source

- Archiv für Eisenbahnwesen, the journal of the Prussian Ministry of Public Works, as open Google scans on archive.org: 1889 (bub_gb_actAAAAAYAAJ, printed pages 446 and 447), 1891 (bub_gb_NsnNAAAAMAAJ, pages 324 to 327, 674 and 675) and 1897 (bub_gb_08zNAAAAMAAJ, pages 830 and 831).
- The details pages of all three volumes show the Public Domain Mark 1.0 and no mention of HathiTrust or "Original from". The pages say only "Digitized by Google". The title pages were not opened; the year of each volume comes from its details page.
- Finding aid: the journal's own index for 1878 to 1898 (bub_gb_KU8wAAAAYAAJ, printed pages 15 and 16).

## Choices

- Two kinds of table are used. The short notes reprint the French official journal: length and income for each company, no costs. The 1891 article gives income, cost, passengers and freight for three groups: state, great companies, smaller companies.
- Names and lengths stand on the left page, money on the right. Rows were matched by their order, and income divided by average length confirms the match.
- Route length is the average length worked during the year, not the length on December 31.
- For the State Railways and the group of great companies in 1887 and 1888 the 1891 article is used, because it also gives cost and traffic. Where the 1889 volume prints another income, the summary says so.
- "Smaller companies" (Kleinere) and "various companies" (Verschiedene) are kept as two names, because the two sources print different figures.
- The average income per passenger and per tonne is not a posted price. It is mostly lower than printed income divided by traffic; a footnote says that income includes side income.
- Totals for all main railways in 1886 and 1888 are in batch 128 and were not repeated.
- The 1897 volume also prints 1896 for every company. It lies outside this batch's years and was not recorded.

## Sums checked

- Income adds up to the printed totals in all five years of the company tables. Income, cost, passenger income, freight income, passengers and tonnes of the three groups add up in 1886, 1887 and 1888.
- Income divided by average length gives the printed income per kilometer for every company, to within one franc, except Paris to Orléans in 1890: 27,128 against 27,139 printed. Kept as printed, with a note.
- The printed averages per passenger-kilometer and tonne-kilometer fit the averages per passenger and per tonne, to within a few hundredths of a centime.
- Year-end lengths of the companies add up to 58 km more than the printed sum in 1887 and 1888 and 51 km more in 1889 and 1890. The tables do not explain this. Year-end lengths are not recorded as the route length.
- 1897 volume, page 831: the change in total income from 1895 to 1896 is printed as 32,703,266, but the two printed totals differ by 30,917,326. The column heading also says 1894 instead of 1895. Only the 1895 income is used.

## Left out

- Income, cost and surplus per kilometer of the three groups (page 326) and percent shares (page 327).
- The average for private railways together ("davon"), and the 1888 average per passenger-kilometer for all: the print is doubtful.
- Average length of the great and smaller companies as groups: footnotes say that shared sections are treated differently from year to year.

## Gaps

- No goods by kind, no passengers by class, no staff pay and no coal on the pages read.
- Nothing for 1878 to 1885 or 1891 to 1894: research stopped at the reading limit. See leads-573.csv.

## Skipped

- No site refused access.
- Two names were tidied after the build (double brackets removed).

## After the check
- 114 records kept, none removed. Average lengths for 1887-1890 also miss their printed totals. ACCT-573-054 notes the different 1890 total in ACCT-028-010. `tools/build.py` must not be rerun for this batch from the old data file.
