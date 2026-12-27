# Batch 336 decisions: New Zealand Government Railways pay, 1897 and 1908

Both pages were read on December 27, 2026, on the government's own legislation site. They are the site's typed text, not scans.

## Sources used

- Government Railways Department Classification Act 1896: year set to 1897, because the classification came into force on March 31, 1897.
- Government Railways Department Classification Act 1907: year set to 1908, because the Act came into force on April 1, 1908.

## Choices

- Batch 172 took jobs from both schedules. This batch takes only jobs, or grades of a job, that it did not take, with the same year rule and railway name.
- These are pay scales set by law, not wages counted from pay sheets.
- `_words` is set on every row, because the Acts print the start year in words and shillings and pence stand in separate columns (8 6 is entered as 8s 6d). The data file checks instead that every number of an amount stands in the row quote in the same order.
- Where a grade has one figure, the page prints it in the maximum column. The summaries say so.
- For the ten grades of salaried officers and the raises that add up in plain numbers, minimum plus raises equals the maximum in every grade.
- Rows printed "Ditto" quote the line above as well. "..." marks left-out rows.
- The class or service heading is in who_it_covers. "(locomotive class)", "(traffic and stores class)" and "(Lake Wakatipu steamer service)" were added to job names that stand in more than one place.
- The cadets' table prints only £ over its figures. That it is yearly pay comes from the note under it ("£10 per annum additional to above rates").
- 1896 Act, section 4: every raise depended on efficiency and good conduct and needed a certificate from the head of the department. The 1907 Act does not repeat this in its own text, so the 1908 summaries do not claim it.
- 1896 Act, section 9: parliament could cut or raise all rates by one percentage in a year. Not checked whether it did.

## Left out

- 1907: second grades of train examiners, furnacemen, masons, leading maintenance tradesmen, maintenance fitters, signal-adjusters and electric-line men; signal-erectors, electric-line erectors, washout-men, storemen, strikers, surfacemen-miners, disabled workmen, junior labourers, other leading hands. They are in the leads file. Maintenance apprentices have the same rates as in the locomotive class.
- 1896: only the part from train-examiners to the first line gangers was read, plus sections 1 to 22. The first division (salaried staff), the traffic class, the workshop trades and the end of the schedule were not read, to save budget.
- Coalmen in charge of a steam-pump (1896): the page gives no figure, only "same as" firemen, second grade.

## Sites skipped

- None refused. No sign-in and no human check came up. The legislation site's copyright page was not opened.

## Gaps

- The 1901 Act and the changes between 1897 and 1908 were not opened, so pay between the two dates may differ.
- No hours of work are printed in the parts read.

## After the check
- 81 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
