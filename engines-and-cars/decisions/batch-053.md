# Batch 053 decisions

- Batch number: the assignment text gave number 051 with the title "Australia and New Zealand, 1854-today, steam". In plan.csv that title is row 053, and 051 is "India and South Asia, steam". The title was followed, so all files and IDs use 053. Nothing was written under 051.
- INCOMPLETE: the web fetch tool reported an hourly limit at about 05:05 UTC on 2026-12-22, with fetching blocked until 06:00 UTC, after this run's cutoff of 05:38 UTC. 22 of up to 40 records were written. No web page was opened after that.
- Pictures: NOT SEARCHED for any of RS-053-001 to RS-053-022. This is not "searched, none found". The pictures file holds only its header, and no picture supports any build note.
- Quotes were returned by the fetch tool, which was asked for exact text. They have not been compared with the raw page; the checker must reopen each page and compare them.
- "kind = steam" on the museum list rests on a boiler pressure line where there is one, otherwise only on the wheel arrangement line. Recheck RS-053-001, 010 to 018 against the full entry.
- Dates on museum cards are for the one preserved engine, so they are stored as museum_engine_entered_service and museum_engine_withdrawn, and first_built and retired are empty.
- number_built holds the museum's "Number in class". For RS-053-006 the 10 are only the engines taken over by South Australia, so number_built is empty.
- NM34: the page prints "Total Weight: 3000 gallons", plainly a mistake, so no weight was recorded. No. 409: the page prints 148.955 tons and also (148,955 tons); recorded as 148.955 tons.
- Rx93: the page prints a length of 58' 12''; kept as printed.
- Silverton Y class (RS-053-011) and South Australian Y class (RS-053-010) are kept apart because the museum lists different owners and class totals. Check whether they are one design.
- Ka: a second page (trainweb nzsteam) gives 30,815 lbf tractive effort and 35 built; Steam Incorporated gives 32,740 pounds at 85% boiler pressure. The second page gave no exact quotes, so its figures are not in the facts file.
- Pm: country, railroad, wheel arrangement, faults and survivors are described on the page but came back only as a summary, so those fields are empty until quoted.
- 38 class: the page gives 25 non-streamlined and 5 streamlined; the total of 30 is our sum and is not recorded as a sourced fact. Clyde Engineering is stated as maker of 3801 only.
