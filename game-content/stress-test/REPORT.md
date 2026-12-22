# Stress test report

Made by `python3 game-content/tools/stress_test.py` on 2026-12-22T06:08:04Z. Run it again to refresh; do not edit by hand.

**No web source was rechecked.** This compares the files with each other. A record with no finding can still be wrong, and a finding is a reason to look, not proof of a mistake.

- Railroad news records tested: 394 in 61 batches (0 in batches marked done). Every rule was applied to these.
- Engines and cars, people and rivals, and railroad towns got a lighter test: ids, dates, coordinates, repeated names, missing facts and quote length.
- Automatic findings: 138 (3 high, 52 medium, 83 low).
- Reading pass: 13 batches read, 111 findings.
- 183 news records have no newspaper report but their decisions log says so. They are not counted as findings.

High means a fact looks wrong or has nothing behind it. Medium means likely wrong or misleading. Low means untidy.

## Automatic findings by check

| Check | High | Medium | Low | Total |
|---|---|---|---|---|
| duplicate-id | 2 | 0 | 0 | 2 |
| no-facts | 1 | 0 | 0 | 1 |
| unsupported-number | 0 | 36 | 32 | 68 |
| missing-date | 0 | 6 | 0 | 6 |
| disagreement-not-stated | 0 | 3 | 4 | 7 |
| likely-duplicate | 0 | 3 | 1 | 4 |
| missing-country | 0 | 2 | 0 | 2 |
| first-reported-text | 0 | 1 | 0 | 1 |
| late-first-report | 0 | 1 | 2 | 3 |
| long-quote | 0 | 0 | 2 | 2 |
| no-report | 0 | 0 | 37 | 37 |
| report-before-event | 0 | 0 | 5 | 5 |
| **All** | 3 | 52 | 83 | 138 |

## Reading-pass findings by check

| Check | High | Medium | Low | Total |
|---|---|---|---|---|
| dates | 3 | 10 | 9 | 22 |
| quote-support | 2 | 29 | 23 | 54 |
| sums | 2 | 3 | 2 | 7 |
| consistency | 0 | 3 | 2 | 5 |
| content | 0 | 2 | 5 | 7 |
| later-claim | 0 | 2 | 5 | 7 |
| notes | 0 | 2 | 2 | 4 |
| translations | 0 | 1 | 3 | 4 |
| duplicates | 0 | 0 | 1 | 1 |
| **All** | 7 | 52 | 52 | 111 |

## The 20 most serious

| # | Records | Severity | Check | Problem | Evidence |
|---|---|---|---|---|---|
| 1 | 03-004 | high | dates | The robbery fell on 5 April by the clock, not 4 April. | decisions: "The robbery came at 12:10 at night on Thursday night... by the clock it fell just after midnight, April 5." The note to the governor is dated 4/5. Neither the record nor the notes say so. 05-003, also just after... |
| 2 | 04-005 | high | dates | The robbery fell after midnight, so the calendar date is Saturday 18 June 1887. | Quote: "On Friday night of last week between 12 and 1 o'clock"; the check file itself says "night of 17th to 18th" but sets 1887-06-17. |
| 3 | 56-007 | high | dates | The four fact rows still carry year=1871, which the check pass struck out as unsupported. | check: "Year 1871 not on the opened source."; facts rows for country, railroad, people_named and how_it_ended all read year=1871 |
| 4 | 54-007 | high | quote-support | The record states as fact that David Banks drove the train in the 3 August death and was tried for it. The researcher's own notes call that link a guess to confirm. | decisions: "that this was the 3 August death is our reading. Confirm."; both fact rows have no quote |
| 5 | 54-011 | high | quote-support | The Peking-Hankow railway fact row cites the Spectator page, but the notes say the page does not name the line. | decisions: "The railway name is our reading of the route, not a statement on the page." |
| 6 | 01-019 | high | sums | "Eight months after independence" is wrong arithmetic for a declaration of independence on 2 March 1836. | Event date 1836-12-16 is 289 days (about nine and a half months) after 2 March 1836. Eight months fits only the battle of San Jacinto (21 April 1836). The two 1836 dates are general knowledge, not in the files. |
| 7 | 05-001 | high | sums | The death toll does not add up as written. | Summary: a woman died when the engine front hit a house, and the archive "counts 26 men killed". 26 men plus the woman is 27, yet killed = 26. There is no quote to settle whether she is counted. |
| 8 | RS-001-001 | high | duplicate-id | engines-and-cars: id used 2 times | batch-001.csv, batch-01.csv |
| 9 | RS-001-002 | high | duplicate-id | engines-and-cars: id used 2 times | batch-001.csv, batch-01.csv |
| 10 | DEAL-007-002 | high | no-facts | people-and-rivals: entry has no fact rows |  |
| 11 | 61-002;61-003 | medium | consistency | 61-002 ties a December 1866 event to the Launceston and Western Railway, but 61-003 says the company was founded the year before January 1868. | 61-003: "The company behind the line had been founded only the year before." |
| 12 | 61-005;61-014 | medium | consistency | Sources clash on when the state took over the Launceston and Western (1873 or 1888). Neither summary says so, though 61-014 quotes the 1888 date. | 61-005: "31 October 1873"; 61-014 quote: "the government taking over the L&WR in 1888" |
| 13 | 62-007 | medium | consistency | The notes say a coupling pin failed. The record says only that one could have prevented the wreck. | notes: "A cheap coupling pin was named as the thing that failed."; summary: "a coupling pin worth about 1s 3d could have prevented it"; no quote |
| 14 | 16-001 | medium | first-reported-text | first_reported holds no date; the value looks misplaced | Ten bodies had been taken from the wreck by midnight. |
| 15 | 83-001 | medium | disagreement-not-stated | Fact rows also give injured = 368, but the record gives only more than 400 and the summary does not mention it | A Tucumán to Retiro express ran into the back of a stopped local passenger train at night. Days later investigators were asking whether an armed robbery had shaken the two station men on duty. |
| 16 | 83-002 | medium | disagreement-not-stated | Fact rows also give injured = 31 (10 serious, 21 minor), but the record gives only 57 and the summary does not mention it | A train of Chilean cadets bound for the July 9 parade in Buenos Aires met another train head-on at Alpatacal. The wreck burned, and the uninjured cadets were sent on to the capital. |
| 17 | 53-004;177-002 | medium | likely-duplicate | Probably the same event in two batches | 2020-11-02 De Akkers station, Spijkenisse: An empty metro train ran past the end of its raised track and came to rest on a big sculpture of a whale tail. The drive // 2020-11-02 De Akkers station, Spijkenisse: A metro train ran... |
| 18 | PER-020-008;PER-021-007 | medium | likely-duplicate | people-and-rivals: the same name appears 2 times | daniel gooch |
| 19 | PER-020-009;PER-021-009 | medium | likely-duplicate | people-and-rivals: the same name appears 2 times | mark huish |
| 20 | 179-001 | medium | missing-date | Record has no event date | date_precision=year |

## What the rules cannot see

- Whether a quote really appears on the page it links to, or a translation is right.
- Numbers written in words other than English, unless the fact row has a translation. Spelled-out numbers up to twelve in summaries are not checked.
- Duplicates told in very different words, or dated more than a day apart.
- Coordinates are tested against rough country boxes only.

Full lists: `findings/auto.csv` and `findings/batch-*.csv`.
