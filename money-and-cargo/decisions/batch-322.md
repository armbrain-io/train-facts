# Batch 322 decisions: New Zealand Government Railways pay from April 1, 1913

The page was read on December 26, 2026, on the government's own legislation site. It is the site's typed text, not a scan.

## Source used

- Government Railways Amendment Act 1912, Schedule "Classification of the Department". The year is 1913, because the Act came into force on April 1, 1913. New Zealand Acts carry no copyright (section 27 of the Copyright Act 1994).

## Choices

- Batch 172 took 19 rows from this schedule. This batch takes the other jobs, so the two together cover nearly all of it.
- `_words` is set on every row, because the Act prints the start year in words and shillings and pence stand in separate columns (9 6 is entered as 9s 6d). The data file checks instead that every number of an amount stands in the row quote in the same order.
- These are pay scales set by law, not wages counted from pay sheets. Section 3 says every raise depended on the member's efficiency and good conduct.
- Where a grade has one figure, the page prints it in the maximum column. Junior labourers and junior surfacemen have only a minimum figure. The summaries say so.
- Salaried officers: the scale has 11 grades with 3 to 7 yearly steps each. One row per grade, from the lowest step to the top step; every step is in the summary.
- Rows printed "Ditto" quote the line above as well, so the job can be seen.
- "(locomotive class)", "(maintenance class)" and "(traffic and stores class)" were added to labourers and storemen, because the same job name stands in more than one class. The class heading is in the who_it_covers column.
- Per calendar month is entered as month, per annum as year.

## Left out

- General Manager: printed as "not exceeding" 3,000, an upper limit and not a rate.
- Maintenance apprentices (five years) and maintenance junior tradesmen: same rates as in the locomotive class, so not repeated.
- Extra pay for marking off new work, new engine-work and angle-iron smiths (6d. a day) has no row of its own; it is in the summaries of WAGE-322-034 and WAGE-322-035.
- Chauffeur in charge, Hanmer Motor Service: £4 to £5 a week, four yearly raises of 5s. Found by the checker; not in batch 172 or here.

## Pages that did not work

- Year-Books 1927 and 1939 on the national statistics agency's site: the browser answered that it could not read the page (1939 tried three times, 1927 twice, also with a search text and a depth limit). This is not a refusal by the site.
- A web search for other Government Railways Acts on the legislation site gave no links.

## Sites skipped

- None refused in this batch. natlib.govt.nz, HathiTrust and core.ac.uk were not opened, because they were refused before. The legislation site's copyright page was not opened either.

## Gaps

- All rows are for one year, 1913. The rest of 1896 to 1945 was not extended: the 1901, 1910 and 1911 Acts were not found, and the leftover jobs of the 1896 and 1907 Acts are in the leads file.
- No hours of work are printed in the parts read.

## After the check
- 98 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
