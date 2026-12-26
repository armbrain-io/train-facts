# Batch 298: Poland, railway pay by job and fares

- Sources used: three orders in the Polish law gazette (Dziennik Ustaw): 1920 no. 40 item 242 (fares), 1952 no. 34 item 241 and 1957 no. 23 item 110 (railway pay). All numbers were read on the scanned pages.
- The pay rows are legal pay scales, not records of money paid. Allowances are separate rows and say so in the job name.
- 1952: the base pay tables print no money word. The zł sign comes from the allowance table on the last page of the same order. The station table does not print "monthly"; the order counts pay by calendar months (§ 2). The engine crew tables do print "monthly rate".
- 1952: jobs whose pay is printed as a range (from - to) were left out, because the amount field takes one number. Crew rows 2 and 6 were left out because some engine series numbers are blurred on the scan.
- 1952: the key to the letter N (job without fixed working hours) is printed on page 12 of the scan (gazette page 392).
- 1957: the function allowance lists (A and B rates by job) and the conductor allowance table were seen but not used; see the leads file.
- 1920: money is Polish fenigs and marks, as printed. The check found that the rates printed in item 242 were never charged as printed: order item 269 (27 May 1920) raised every charge except milk by 100% from the same day, 1 June 1920. Items 292 and 293 confirm it (292: the increase covers part II of the tariff, where these fares are; 293: express trains cost 50% more than fast trains from 15 June 1920). The amounts stay as printed, each row says so, and item 269 is cited.
- No sums to check: none of the tables prints a total.
- Server trouble, not a refusal: eli.gov.pl gave error 500 and timeouts for the 1920 and 1957 orders; the parliament's own address (api.sejm.gov.pl) for the same orders opened.
- Sites that refused: none met. Libraries polona.pl, jbc.bj.uj.edu.pl and mbc.malopolska.pl were not tried.
- Gaps: nothing before 1920 and nothing after 1957 in this batch; no everyday prices, because these sources give none.
- 1957: shunting allowances count one hour of work as 5 km, and allowances may be raised in the coal basin and in hard winters (gazette page 233); this is now in the rows.
- Later changes: the gazette's own register lists the first change to the 1952 order from 1 January 1953 and to the 1957 order from 1 January 1968, so both scales stand for the years given.

## After the check
- 95 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
