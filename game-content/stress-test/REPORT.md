# Stress test report

Made by `python3 game-content/tools/stress_test.py` on 2026-12-22T06:06:43Z. Run it again to refresh; do not edit by hand.

**No web source was rechecked.** This compares the files with each other. A record with no finding can still be wrong, and a finding is a reason to look, not proof of a mistake.

- Railroad news records tested: 339 in 50 batches (0 in batches marked done). Every rule was applied to these.
- Engines and cars, people and rivals, and railroad towns got a lighter test: ids, dates, coordinates, repeated names, missing facts and quote length.
- Automatic findings: 120 (4 high, 75 medium, 41 low).
- Reading pass: no batch files yet.
- 142 news records have no newspaper report but their decisions log says so. They are not counted as findings.

High means a fact looks wrong or has nothing behind it. Medium means likely wrong or misleading. Low means untidy.

## Automatic findings by check

| Check | High | Medium | Low | Total |
|---|---|---|---|---|
| duplicate-id | 2 | 0 | 0 | 2 |
| unsupported-number | 1 | 60 | 0 | 61 |
| no-facts | 1 | 0 | 0 | 1 |
| missing-date | 0 | 6 | 0 | 6 |
| likely-duplicate | 0 | 3 | 1 | 4 |
| casualty-mismatch | 0 | 2 | 0 | 2 |
| missing-country | 0 | 2 | 0 | 2 |
| first-reported-text | 0 | 1 | 0 | 1 |
| late-first-report | 0 | 1 | 2 | 3 |
| no-report | 0 | 0 | 35 | 35 |
| report-before-event | 0 | 0 | 3 | 3 |
| **All** | 4 | 75 | 41 | 120 |

## The 20 most serious

| # | Records | Severity | Check | Problem | Evidence |
|---|---|---|---|---|---|
| 1 | RS-001-001 | high | duplicate-id | engines-and-cars: id used 2 times | batch-001.csv, batch-01.csv |
| 2 | RS-001-002 | high | duplicate-id | engines-and-cars: id used 2 times | batch-001.csv, batch-01.csv |
| 3 | DEAL-007-002 | high | no-facts | people-and-rivals: entry has no fact rows |  |
| 4 | 161-001 | high | unsupported-number | money says 70,000, which no fact row gives | money=Rs. 3,70,000 (damage to railway property); facts: 370000 |
| 5 | 52-002 | medium | casualty-mismatch | Summary says 4 killed, the killed field says 3 | Late on a Sunday evening one passenger train ran into the back of another between Schiedam and Rotterdam, killing three people and injuring at least nine. The station master had let the second train go before the ten-minute gap... |
| 6 | 61-020 | medium | casualty-mismatch | Summary says 8 killed, the killed field says 2 | A woman of about fifty and a girl of eight were killed by the express as they walked through the Rhyndaston tunnel. They had not known that the train would pass earlier than usual. |
| 7 | 01-001 | medium | unsupported-number | Summary has numbers no fact row gives: 20 | The locomotive at Harrisburg was put under steam and its whistle echoed the steamboats on Buffalo Bayou. A letter written on Christmas Day said the grading of 20 miles was complete and a ship with rails had just reached Galveston. |
| 8 | 01-005 | medium | unsupported-number | Summary has numbers no fact row gives: 25, 30 | Some 25 or 30 leading citizens carried spades and pickaxes to the city line and broke ground for a railroad meant to reach toward New Orleans. The company treasurer dug first and everyone else followed. |
| 9 | 01-013 | medium | unsupported-number | Summary has numbers no fact row gives: 25, 100 | A town was springing up at the end of the first 25 miles of track. A two-story hotel and a stable for about 100 horses were nearly finished, and merchants were getting ready to build warehouses. |
| 10 | 01-014 | medium | unsupported-number | Summary has numbers no fact row gives: 25 | A newspaper editor with a carpet bag and a spare shirt-front rode 25 miles of prairie at 18 miles an hour. He found hot coffee, crackers and cheese at the railhead and joked that the locals mispronounced "restaurant". |
| 11 | 01-020 | medium | unsupported-number | Summary has numbers no fact row gives: fifty | The directors offered shares to ordinary Texans for ten per cent down in gold, silver or United States Bank bills. Nobody could buy through an agent or take more than fifty shares. |
| 12 | 01-033 | medium | unsupported-number | Summary has numbers no fact row gives: 75 | The railroad announced that it would start taking cotton from its railhead, a mile and a half short of Marshall, to Swanson's Landing. The charge was 75 cents a bale, with storage and handling included. |
| 13 | 01-037 | medium | unsupported-number | Summary has numbers no fact row gives: 25, fifteen | The first 25 miles of the Galveston road were finished on the last day of April. The new end of track still stood some fifteen miles short of Houston. |
| 14 | 03-011 | medium | unsupported-number | Summary has numbers no fact row gives: sixteen | El Paso greeted a special train at nine in the morning with a sixteen-gun salute to mark the finished Southern Pacific line. Speeches were given in English and Spanish, and guests from Mexico were received. |
| 15 | 03-015 | medium | unsupported-number | Summary has numbers no fact row gives: 15 | An eastbound freight was wrecked near Forney at about 2:15 in the afternoon, destroying the engine and seven stock cars. Brakeman Nelson Allison was killed at once, and engineer Murphy and his fireman were badly hurt. |
| 16 | 06-001 | medium | unsupported-number | Summary has numbers no fact row gives: 8, 22 | Northbound passenger train No. 2 of the International-Great Northern derailed on a curve at a road crossing near Longview Junction at 8:22 p.m., killing one passenger and two employees. Federal investigators put it down to the... |
| 17 | 06-002 | medium | unsupported-number | Summary has numbers no fact row gives: 40 | An eastbound Texas and New Orleans passenger train derailed at about 3:40 a.m. near Mexia where rain had washed out the track, killing the fireman and injuring another employee. The federal report also said the engineman was... |
| 18 | 10-004 | medium | unsupported-number | Summary has numbers no fact row gives: hundred | The boiler of a freight engine blew up in a deep cut just outside Petersburg on its way to Richmond. Four railroad men died, two were hurt, and windows broke in a house about a hundred yards away. |
| 19 | 10-010 | medium | unsupported-number | Summary has numbers no fact row gives: 13 | Two rear cars of a crowded Danville train left the track and rolled down a bank about 13 miles from Richmond; a passenger said the engine had hit a cow. A man riding on the platform and an enslaved brakeman named Albert were... |
| 20 | 10-012 | medium | unsupported-number | Summary has numbers no fact row gives: forty | The bridge at Swift Creek gave way under the borrowed engine Jos. R. Anderson, which dropped about forty feet into the water. The men aboard lived, though one was not expected to recover. |

## What the rules cannot see

- Whether a quote really appears on the page it links to, or a translation is right.
- Numbers written in words other than English, unless the fact row has a translation. Spelled-out numbers up to twelve in summaries are not checked.
- Duplicates told in very different words, or dated more than a day apart.
- Coordinates are tested against rough country boxes only.

Full lists: `findings/auto.csv` and `findings/batch-*.csv`.
