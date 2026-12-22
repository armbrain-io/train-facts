# Railroad towns and stations

Real railroad towns and stations from around the world, 1830 to today: how they looked inside and out, what they lived on and how that changed.

No data has been collected yet.

## Files

| File | Holds |
|---|---|
| `plan.csv` | The batches and what each covers |
| `progress.csv` | Status of each batch: open, working, checking, done |
| `decisions.md` | Judgment calls made along the way |
| `templates/batch-NN.csv` | One row per station |
| `templates/batch-NN-facts.csv` | One row per sourced fact |
| `templates/batch-NN-photos.csv` | One row per photo |
| `templates/batch-NN-build-notes.csv` | One row per station per era, for 3D artists |
| `templates/batch-NN-check.csv` | Changes made by the checking pass |
| `templates/leads-NN.csv` | Promising sources not yet used |

To start a batch, copy the templates into this folder and replace `NN` with the batch number.

## Allowed values

- `status_today`: open, reused, abandoned, demolished
- `view`: exterior, interior, platform, town
- `era`: before 1900, 1900-1945, 1946-1979, 1980 to today
- `confidence`: high, medium, low
- `color`: yes, no

## Photo use_status

Every photo gets one. If in doubt, use DO NOT USE.

| `use_status` | When |
|---|---|
| OK | Public domain, CC0 or CC BY |
| OK, SHARE-ALIKE | CC BY-SA |
| DO NOT USE | Everything else, including non-commercial, no-derivatives, all rights reserved and no clear license |

For DO NOT USE photos, save links and details only. Never download, copy, crop, trace or edit the image.

## Rules

- Black and white and hand-tinted pictures are not evidence of color.
- Build notes are plain facts in our own words, from several photos where possible.
- Open every page you cite. No opened page, no record.
- Never guess a number, date or name. An empty field is fine.
- Prefer primary sources. Use Wikipedia only when nothing better exists, and mark it in `source_type`.
- If sources disagree, keep both facts and say so in the summary.
- Write in your own words. `exact_quote` is under 40 words, in the original language.
- Date anything about the present with the date it was checked.

A batch is done only after someone other than its researcher has rechecked it.
