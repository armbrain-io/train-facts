# Stress test report

Made by `python3 game-content/tools/stress_test.py` on 2026-12-22T07:04:05Z. Run it again to refresh; do not edit by hand.

**No web source was rechecked.** This compares the files with each other. A record with no finding can still be wrong, and a finding is a reason to look, not proof of a mistake.

- Railroad news records tested: 1927 in 136 batches (0 in batches marked done). Every rule was applied to these.
- Engines and cars, people and rivals, and railroad towns got a lighter test: ids, dates, coordinates, repeated names, missing facts and quote length.
- Automatic findings: 456 (18 high, 237 medium, 201 low).
- Reading pass: 124 batches read, 825 findings.
- 917 news records have no newspaper report but their decisions log says so. They are not counted as findings.

High means a fact looks wrong or has nothing behind it. Medium means likely wrong or misleading. Low means untidy.

## Automatic findings by check

| Check | High | Medium | Low | Total |
|---|---|---|---|---|
| unsupported-number | 7 | 154 | 125 | 286 |
| report-before-event | 6 | 0 | 15 | 21 |
| duplicate-id | 2 | 0 | 0 | 2 |
| killed-conflict | 2 | 0 | 0 | 2 |
| no-facts | 1 | 0 | 0 | 1 |
| late-first-report | 0 | 12 | 5 | 17 |
| likely-duplicate | 0 | 12 | 1 | 13 |
| weekday-mismatch | 0 | 12 | 0 | 12 |
| disagreement-not-stated | 0 | 11 | 4 | 15 |
| event-date-conflict | 0 | 9 | 0 | 9 |
| missing-country | 0 | 9 | 0 | 9 |
| first-reported-text | 0 | 7 | 0 | 7 |
| missing-date | 0 | 6 | 0 | 6 |
| not-the-first-report | 0 | 3 | 0 | 3 |
| casualty-mismatch | 0 | 1 | 0 | 1 |
| date-precision | 0 | 1 | 0 | 1 |
| long-quote | 0 | 0 | 2 | 2 |
| no-report | 0 | 0 | 49 | 49 |
| **All** | 18 | 237 | 201 | 456 |

## Reading-pass findings by check

| Check | High | Medium | Low | Total |
|---|---|---|---|---|
| quote-support | 17 | 127 | 195 | 339 |
| duplicates | 14 | 15 | 6 | 35 |
| dates | 10 | 79 | 76 | 165 |
| content | 8 | 55 | 107 | 170 |
| sums | 3 | 35 | 24 | 62 |
| consistency | 1 | 12 | 6 | 19 |
| translation | 0 | 4 | 7 | 11 |
| translations | 0 | 2 | 5 | 7 |
| later-claim | 0 | 1 | 8 | 9 |
| notes | 0 | 1 | 2 | 3 |
| people | 0 | 1 | 1 | 2 |
| place | 0 | 1 | 0 | 1 |
| reports | 0 | 0 | 2 | 2 |
| **All** | 53 | 333 | 439 | 825 |

## The 20 most serious

| # | Records | Severity | Check | Problem | Evidence |
|---|---|---|---|---|---|
| 1 | 62-029 | high | consistency | The record says the northbound time stood until 1988, but its own summary gives a faster run the same day. | how_it_ended: "The time stood until an XPT beat it in 1988."; notes: "No train went faster on the route until 1988."; summary: "2 hours 1 minute 51 seconds ... Its return trip came in just under two hours." |
| 2 | 01-019 | high | content | The card repeats the wrong count of months. | Setup: "Eight months after independence, your company holds a charter". See the finding on the 01-019 summary. |
| 3 | 03-005 | high | content | An article dated 1878 reports a detail that the facts mark as a memory from 1921. | Issue date 1878-04-13: "reported to have drenched the sides of the express car with kerosene and threatened the messenger with a count of fifty". Fact: "robbers' threat, as recalled in 1921". The article rule is to use only what... |
| 4 | 04-002 | high | content | The article puts the wreck on the wrong day. | issue_date 1893-06-06 with "A bridge failed yesterday", which means 5 June. The event date is 6 June; the paper is dated 7 June. The date in first_reported follows the paper's name, so the event date was used instead. |
| 5 | 04-004 | high | content | The article and card repeat two details that the checker removed as not in the source. | Article headline "Hungry Men, a Desert Siding"; card title "Marchers stranded on a desert siding". Check file: "no siding is mentioned" and "'desert' is not on the opened page". The article also makes the company speak: "The... |
| 6 | 15-002 | high | content | The record is filed as a race, but its own summary says the rival engine did not run. | event_type "race"; summary: "the rival English engine was out of service with a faulty supply pipe"; notes still offer "Brother Jonathan Shows John Bull His Heels" and "A rival-engine contest event". |
| 7 | 165-004 | high | content | The summary and the notes contradict each other about what the Queen opened. | Summary: "opened the High Level station at Newcastle and the Royal Border Bridge"; notes: "Two great bridges had been opened by the Queen in a day". From general knowledge, not checked: she opened Newcastle Central Station that... |
| 8 | 62-001 | high | content | The Australia storyline still uses record 62-002, which the check pass deleted as unsupported. | storyline EC-62-002: "The first section of Sydney's underground railway begins operating"; check: "The quoted sentence is not on the page." |
| 9 | 96-006 | high | content | The notes turn the length of the trip into a clock time. | Headline: "Tunis-Alger en 17 heures 14 minutes"; notes: "The car pulled in at 17:14". The log itself says the two "may have been mixed up" |
| 10 | 128-022 | high | dates | The voters cannot have been coming home after the election if the date is right. | Quote: train running "On the early hours of November 7, at 2:00 in the morning". 7 November 1944 was itself election day (general knowledge, not in the files), so they would be travelling home to vote. Headline: "Home from the... |
| 11 | 02-014 | high | report-before-event | First report is dated before the event | event_date=1863-07-27; first_reported=Houston Telegraph, 1863-07-29 (notice dated 1863-07-23) |
| 12 | 107-013 | high | report-before-event | A report is dated before the event | event_date=1881-06-09; La Ilustración Gallega y Asturiana 1881-04-18: |
| 13 | 107-030 | high | report-before-event | First report is dated before the event | event_date=1917-08-08; first_reported=1917-08-07, La Correspondencia de Valencia (evening) |
| 14 | 32-002 | high | report-before-event | A report is dated before the event | event_date=1840-10-25; The Spectator 1840-07-25: |
| 15 | 32-003 | high | report-before-event | A report is dated before the event | event_date=1840-11-10; The Spectator 1840-07-25: |
| 16 | 32-004 | high | report-before-event | A report is dated before the event | event_date=1841-12-24; The Spectator 1840-07-25: |
| 17 | 87-005;111-001 | high | killed-conflict | Same event, different death counts | 87-005: 385; 111-001: 298 |
| 18 | 87-007;127-002 | high | killed-conflict | Same event, different death counts | 87-007: 19; 127-002: 16, and at least 3 local people |
| 19 | RS-001-001 | high | duplicate-id | engines-and-cars: id used 2 times | batch-001.csv, batch-01.csv |
| 20 | RS-001-002 | high | duplicate-id | engines-and-cars: id used 2 times | batch-001.csv, batch-01.csv |

## What the rules cannot see

- Whether a quote really appears on the page it links to, or a translation is right.
- Numbers written in words other than English, unless the fact row has a translation. Spelled-out numbers up to twelve in summaries are not checked.
- Duplicates told in very different words, or dated more than a day apart.
- Coordinates are tested against rough country boxes only.

Full lists: `findings/auto.csv` and `findings/batch-*.csv`.
