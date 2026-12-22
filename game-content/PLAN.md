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
