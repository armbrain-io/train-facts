# Batch 68 decisions

- Stopped early: web page fetches hit a shared hourly limit from 05:52 UTC, and again seconds after 06:00 UTC. The one browser window was in constant use by other helpers, so it was left alone.
- paperspast.natlib.govt.nz showed a human check in the browser: skipped, not worked, not reached any other way.
- The fetch tool was asked for exact words and its quotes are used as returned. Its model reads the page, so spot-check quotes before marking the batch done. Odd spellings inside quotes are the transcription's.
- Newspaper text comes from Colin Churcher's transcriptions, not page images; page numbers are not given, so left blank.
- Pictures: not searched yet (ran out of fetches). Coordinates left empty: no source opened gave them.
- open.library.ubc.ca returned a block page: skipped. cnr-in-ontario.com refused (robots file unreadable): skipped.
- 68-001 and 68-003: the print date stands in for the event; the exact day of the change or patent is not known, so precision is month.
- 68-004: the dead were given as five (Ottawa Evening Journal, 14 Oct), three (Almonte Gazette, 15 Oct) and four (Ottawa Daily Citizen, 15 Oct; Almonte Gazette, 22 Oct). Four used. The engineer is Flavien in one report and Frank in another; the operator Mervin or Marion.
- 68-005, 68-006, 68-008: no report from the time found. 68-005 and 68-008 rest on the site author's own text; 68-006 on a 2022 article drawing on a 1982 company newsletter.
- 68-006: the article says papers of the time claimed $100; the 1982 newsletter gave $15.50. The same article mentions both $35,000 in gold and $40,000 in missed cash.
- 68-007: five dead in first reports, six later. Papers disagree on whether the express was from Toronto or Chicago, so the summary just says express. Injured counts differ (four to seven), left empty.
- Research is not finished; best next steps are in leads-68.csv.

- 1891 silk: "last week" in a paper of 9 January 1891, so dated to the month; some of the week may fall in the last days of December 1890.

- First train ride: the Citizen of 7 February 1898 says "a few days ago", so dated to the month (could be the last days of January).

- Second pass, 22 Dec from 08:26 UTC: Colin Churcher's transcriptions for 1891, 1898, 1906 and 1926 and his royal trains page opened normally. Page scans not viewed, so confidence is low.
- Wilbur 1906: "On Tuesday" in a paper of Friday 16 March, so 13 March. Elbe Mills 1891: "Wednesday morning last" in the paper of Tuesday 3 March, so 25 February. Renfrew burglary: "Friday morning last" in the paper of Friday 10 April 1891, so 3 April.
- Ottawa repair work 1906: print date stands in for the council discussion.
- An item on a child killed at Britannia (1926) and one on a boy losing a leg (1926) were left out to keep the balance.
- Vankleek Hill as home of the Eastern Ontario Review, and Kemptville, Athens, Winchester as homes of their papers, are taken from the papers' names or general knowledge.
- Pictures: not searched. Coordinates blank: not on an opened page.


## Independent check, 22 Dec 2026
- 35 of 37 records rechecked against reopened pages; changes are in batch-68-check.csv.
- NOT verified: 68-017 (first train ride, Ottawa Citizen 7 Feb 1898) and 68-022 (Alexander Cote, Ottawa Journal 29 Jan 1898). The cited 1898 page no longer shows them in the part the fetch tool can read. Someone should open the PDF itself and search for "never been on a train" and "black serge". Batch stays "checking" until then.
- 68-019 and 68-020 were found on the Winchester and Interprovincial Bridge pages of the same site; links changed.
- Duplicate check: 68-037 and 168-008: same royal train, same day, other scene. Not merged.
