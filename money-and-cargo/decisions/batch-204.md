# Batch 204 - New Zealand 1970 to 2010

## What was used

- Victoria University of Wellington working paper 14/92 (December 1992), read on the scan: Appendix 3 (yearly results 1982 to 1992), Table 1 (1982 revenue) and Table 2 (freight by cargo, 1980 and 1990). The paper names its own sources: Railways Department, Railways Corporation and NZ Rail reports.
- New Zealand Official Yearbooks 1990 and 2000, publisher's typed text.
- APEC report on structural reforms, page 241: the KiwiRail loss for 2008/09.

## Choices

- A split financial year goes under its ending year (1998/99 is 1999, 2008/09 is 2009).
- 1989 covers 15 months and 1991 covers 8 months. Both summaries say so. Do not compare them with full years.
- Currency is "$ (as printed)" for the paper, because it prints only "$". The APEC report prints NZD.
- `_words` is set only on rows with a loss (printed in brackets) or a split year.
- 1982 and 1987 freight uses the exact Year Book figure. The paper's rounded figures agree with it.
- 1982 freight revenue is goods, livestock and parcels. Passenger revenue is left empty because the paper prints two separate lines; both are in the summary.
- The passenger field holds suburban trips only, and says so. Long distance trips are in the summary.
- The 1990 cargo table says "Year Ended March 1990" (8,571 thousand tonnes), while the yearly table gives 8.3 million tonnes for the year ended June 1990. Both are kept.

## Totals checked

- Revenue less operating costs equals the printed operating result in every year except 1989 (827 less 867 is -40, printed as 41 loss).
- The printed lines do not lead to the printed net result in 1985 and 1989 to 1992 (and are 1 off in 1982). The net result is kept as printed and the summaries for 1985 and 1989 to 1992 say so.
- The nine cargo groups add up to 11,704 (printed 11,705) in 1980 and 8,570 (printed 8,571) in 1990.
- The nine lines of 1982 revenue add up to the printed 507.3.
- The paper gives two dates for the start of NZ Rail Ltd: 28 October 1990 in the abstract and 30 October 1990 in the note to Appendix 3.

## Sites and pages skipped

- scoop.co.nz (Tranz Rail results for the years to June 2001 and 2002): the page says work use needs a paid licence. The browser returned the text behind that notice, but nothing from it was used. Do not use it without a licence.
- core.ac.uk: bot check. Left alone, nothing used.
- natlib.govt.nz and HathiTrust: not opened, as instructed.
- Year Books 1975, 1980, 1985 and 1986-87: the browser could not read them (too large). Nothing used.

## Gaps

- No fares, pay, freight rates or everyday prices were found. Nothing for 1970 to 1976, 1978, 1979, 1981, 1993 to 1998, 2000 to 2008 or 2010.
- KiwiRail operating revenue for 2008/09 was left out at first; the checker read it on page 241 of the APEC report and added it.
- The batch stopped short of 60 records because of the reading limit.

## After the check
- 34 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
