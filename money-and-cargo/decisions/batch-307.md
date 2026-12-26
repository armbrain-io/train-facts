# Batch 307 - China 1930 to 1975, railway pay and fares

- Two sources, both National Library of China scans on Wikimedia Commons, read on page images: the 1933 state railway labour statistics (pay) and the Tientsin-Pukow travel guide (fares).
- Pay is the printed average per man per day. For each job row the printed total was divided by the number of men and agrees with the printed average within one hundredth. Where a total or a highest or lowest figure was blurred it is left out with "..." (two rows have no printed total quoted).
- Removed at the check: Canton-Kowloon locomotive driver (WAGE-307-053). The printed total 13.95 for 12 men does not fit the printed average 2.35 or the lowest pay of 1.50.
- Rows left out because average and total clash or the average is above the highest pay: Nanking-Shanghai station hands, sewing women and track gang heads; Kiaochow-Tsinan carpenters and casters; Peiping-Suiyuan ordinary firemen and oilers.
- The all-worker averages on PDF page 23 were checked against totals (page 20) and head counts (page 24): all 13 agree.
- Year: the book says the figures were sent in during year 22 of the Republic; the preface (PDF page 4) is dated December of that year (1933). Year is set to 1933.
- Money: the wage chart (PDF page 8) is in yuan. The two Canton lines are in small-coin money (note on PDF page 23) and are labelled so.
- English job names are plain translations; the Chinese name is in brackets.
- Fares: the Peiping-Pukow express table is dated June of year 19 of the Republic at its foot (PDF page 96), so year is 1930 (corrected at the check). The fares include the express extra. The notes print surcharges for Peiping-Tientsin and berth charges.
- Built with /home/user/scratch/wrap307.py, which lets the build script accept ".85" for 0.85, a Chinese name in brackets, year 22 for 1933, and the yuan sign as money. tools/build.py was not changed.

## Sites skipped
- hljszw.org.cn: rules file could not be read and the site timed out; not opened further.
- cia.gov, core.ac.uk and fraser.stlouisfed.org came up in searches and were not opened (barred). Copies of CIA papers on archive.org were not opened either.
- archive.org text search for the China Year Book 1935 and the 1936 Manchuria report broke off with server errors.

## Gaps
- Nothing for 1934 to 1975. No open page with People's Republic railway pay by job was found.
- No everyday prices taken.

## Reuse
- Both Wikimedia Commons file pages mark the scans as public domain (checked December 26, 2026).

## After the check
- 92 records kept, 1 removed. `tools/build.py` must not be rerun for this batch from the old data file.
