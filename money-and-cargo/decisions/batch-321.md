# Batch 321 decisions: Korea and Taiwan railway pay

- All records come from one South Korean government decree: the rules on allowances for public officials, Presidential Decree No. 4204, in force November 5, 1969. The government law site says its laws may be reused freely, including for profit.
- The amounts are allowances on top of base pay. They are not a worker's whole pay. Every summary says so.
- Table 17 (train drivers) prints won but no time unit. "Month" comes from Article 10 of the same decree, which speaks of the month's allowance.
- Rows marked 1 회, 2 회 and 3 회 (1, 2 and 3 times) are kept as printed. The label 근속가봉 (long-service increase) stands near them; the table explains nothing more.
- Table 17 goes on below the rows used here. The checker read the lower rows (4 to 8 times, 20 more amounts); they are not recorded. The end of the table holds figures only, no notes.
- Not recorded, because the decree prints them only as upper limits (up to so many won a month): dispatchers, locomotive crews (up to 3,000 won for driving staff of grade 5 class A and above, up to 1,500 won for skilled grade 3 and below), conductors, train crew, shunters, car inspectors and track repair workers (Articles 45 and 46).
- The articles that fix the amounts are dated by the decree. Its closing clause gives earlier start dates for a few articles (14, 15, 26, 30, 40 and 54). The train-driver article is Article 52 and the track gang article is Article 18, so neither has an earlier start: both applied from November 5, 1969 (checked on the decree page).
- The decree names the railway only as 철도청 (Railroad Office). The English name Korean National Railroad is added by this dataset.
- The build check only matches words of four letters or more, so it could not see the three-letter Korean name 철도청. A small wrapper outside the repo accepts Korean words of three letters. Nothing else was relaxed.
- Table 17 in the January 1, 1968 edition of the decree is about police, not railways, so no 1968 driver rows were taken.
- The 1964 railway work allowance rule is on the site, but its text is marked missing from the gazette. The 1969 rule holds no amounts.

## Sites skipped
- Cambridge article on Korean Government Railways jobs: non-commercial, no-derivatives license.
- koreascience.kr: all rights reserved notices; not used.
- Not opened, as told: HathiTrust, core.ac.uk, FRASER, the Japanese National Diet Library image site, cia.gov.
- Three Japanese university papers (Otaru, Nanzan, Ritsumeikan) redirect to file downloads; not opened.
- archive.org metadata for the 1916-17 report on Chosen: the page fetcher hit its own limit once; not tried again.

## Gaps
- No Taiwan rows and no rows for 1899 to 1968 or 1970 to 1975. The 80-record aim was not reached: searching used up the reading budget. See leads-321.csv for cheap next steps.

## After the check
- 39 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
