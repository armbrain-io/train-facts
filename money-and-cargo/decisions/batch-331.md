# Batch 331 - China 1930 to 1934, railway pay by job

- One source, a National Library of China scan on Wikimedia Commons (public domain), read on page images: the state railway labour statistics with figures for year 22 of the Republic (1933). Same book as batch 307; other railways, so no railway, year and job is repeated.
- Tables used (PDF page numbers): Lunghai general affairs 92, locomotive 93-94, traffic 95-96; Hunan-Hupeh locomotive 107, traffic 109; Chengtai locomotive 114.
- The lead listed these as printed pages, but 92-99 and so on are PDF page numbers (printed page = PDF page minus 17).
- Pay is the printed average per man per day. For every row kept, printed total divided by head count agrees with the printed average to the cent (rounding to two decimals, or cut off by half a cent at most), and the average lies between the printed lowest and highest pay.
- Lunghai tables were added up. General affairs: 102 men and 58.01, both agree. Locomotive: 1,939 men and 1,432.94, both agree. Traffic: 1,038 men and 610.45, both agree. Hunan-Hupeh, added up at the check: locomotive 1,430 men and 1,075.84, traffic 967 men and 460.61, all agree. The Chengtai grand total was not read.
- Left out because figures clash: Lunghai boilermakers (average .44 is below the lowest pay .50), Lunghai heads of loading gangs (total 38.67 for 65 men gives .59, printed .57), Chengtai assistant fitters (total gives .73, printed .70).
- Left out with care: Lunghai forge men (next to the clashing boilermaker row, average almost at the lowest pay). Also most one-man rows, and rows whose job name is too blotted to read for certain, among them the largest traffic group on both lines (probably pointsmen) and row 10 on the Chengtai page.
- Year is set to 1933: the book says all material was sent in during year 22. Money is yuan (wage chart, PDF page 8). The small-coin note in the book covers only the Canton-Hankow southern section and Canton-Kowloon, not the lines used here.
- Two Lunghai job names occur in two departments with different pay; the department is written into those job names.
- English job names are plain translations; the Chinese name is in brackets.
- Built with /home/user/scratch/wrap331.py (a copy of the batch 307 wrapper). tools/build.py was not changed.

## Gaps
- No pay for 1930, 1931, 1932 or 1934. No other kinds of record taken.

## Page checks
- Every cited page was read on its image through the same address with a reload mark (?n=2 and so on). As stored, without the mark, the addresses ending #page=92 and #page=109 were seen to open on their own page; the others were sent one after another in the same window, where a PDF does not move, so they stayed on page 92.
- The small-coin note (PDF page 23) was read again at the check: it covers only the Canton-Hankow southern section and Canton-Kowloon.

## After the check
- 83 records kept, 5 removed because a character in the Chinese job name cannot be read for certain (WAGE-331-015, 016, 061, 082, 084). All changes are in batch-331-check.csv.
- Highest pay was taken out of two rows (WAGE-331-018 and 030) because the digit is blurred.
- The Hunan-Hupeh locomotive table has two rows called fireman (rows 23 and 31); both are now given in WAGE-331-066, and the fireman comparison was taken out of the game notes.
- Each stored link was loaded fresh as written; all ten open on their own page. PDF page 108, added at the check, was opened with a reload mark.
- `tools/build.py` must not be rerun for this batch from the old data file.

## After the check
- 83 records kept, 5 removed. `tools/build.py` must not be rerun for this batch from the old data file.
