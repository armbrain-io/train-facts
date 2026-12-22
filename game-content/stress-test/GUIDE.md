# Stress test

Look for what is wrong in the records and in the content made from them. Report it; do not fix source files.

## Automatic pass

`python3 game-content/tools/stress_test.py` writes `stress-test/findings/auto.csv`: impossible dates, report dates before the event, bad coordinates, repeated ids, likely duplicates, numbers in a record with no matching fact, reports missing within 30 days.

## Reading pass (claim a batch: `claim.py stress-test batch-10 your-name`)

Read `source.py batch-10` plus the batch's facts and reports files, and check:

1. **Translations:** does each `english_translation` say what the non-English `exact_quote` says?
2. **Quote support:** does the quote actually back the value beside it?
3. **Dates:** "yesterday" and "last week" worked out correctly against the print date?
4. **Sums:** killed, injured, money, distances agree between the record, its facts and its summary?
5. **Duplicates:** the same event under another id, in this batch or another?
6. **Content:** do the cards and articles for the batch say anything the record does not?

Without opening the web you can only test the files against each other. Say so; never claim a source was checked.

**Output:** `stress-test/findings/<batch>.csv` with the header
`finding_id,record_ids,check,severity,field,problem,evidence,suggested_fix`
Separate several record ids with `;`. `severity` is high (a fact is wrong or unsupported), medium (likely wrong or misleading) or low (untidy). A batch with nothing wrong gets the header alone. Run `python3 game-content/tools/stress_test.py` afterwards to refresh `REPORT.md`.
