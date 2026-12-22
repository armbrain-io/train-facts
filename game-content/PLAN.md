# Plan

Asked for on Dec 22, 2026 (Central): five ways to make more of the research without browsing the web, each written so other Claudes can help.

| Step | What | Done when |
|---|---|---|
| 1 | Guides, schemas, claim system, validator | pushed |
| 2 | Event cards and articles, batch by batch | `worklist.py` shows nothing missing |
| 3 | Storylines by theme | each theme with 3 or more linked records has one |
| 4 | Database script with tests | `python3 game-content/database/test_db.py` passes |
| 5 | Stress test: automatic checks, then a reading pass per batch | every batch has a findings file |

The research is still running and mostly unchecked. So content is rebuilt from the records: run `worklist.py` again later to find new records (missing) and changed ones (out of date).

Order of work when new records arrive: cards and articles first, then stress-test, then storylines. Rebuild the database last.

## Where it stood on Dec 22, 2026, about 1:05 AM Central

| Product | Made | Left to do |
|---|---|---|
| Event cards | 1,105 of 1,927 records | run `worklist.py` |
| Articles | 1,095 of 1,927 records | run `worklist.py` |
| Storylines | 105 | new themes from records no storyline uses yet |
| Database | script and tests pass | nothing; rebuild after pulling |
| Stress test | 825 reading findings, 456 automatic | records with no reading yet, and anything added later |

No news batch was marked checked, so all content is labelled `unchecked`. No finding has been fixed in the source folders.
