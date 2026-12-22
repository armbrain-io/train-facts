# Railroad news

Real, dated railroad news from around the world, 1830 to today: openings, races, strikes, wrecks, storms, scandals, first runs, famous passengers and everyday stories. Each story is one a newspaper of that day could have printed.

Research is under way. See `REPORT.md` for totals. Treat any batch whose status is not "done" as unchecked.

## Files

| File | Holds |
|---|---|
| `plan.csv` | The batches and what each covers |
| `progress/batch-NN.csv` | Status of each batch: open, working, checking, done (`progress.csv` is the roll-up) |
| `decisions/batch-NN.md` | Judgment calls and logs for each batch |
| `REPORT.md` | Running totals |
| `templates/batch-NN.csv` | One row per event |
| `templates/batch-NN-facts.csv` | One row per sourced fact |
| `templates/batch-NN-reports.csv` | One row per newspaper report opened |
| `templates/batch-NN-pictures.csv` | One row per picture |
| `templates/batch-NN-writing-notes.csv` | One row per event, for writers |
| `templates/batch-NN-check.csv` | Changes made by the checking pass |
| `templates/leads-NN.csv` | Promising sources not yet used |

To start a batch, copy the templates into this folder and replace `NN` with the batch number.

## Allowed values

- `date_precision`: day, month, year
- `event_type`: opening, race, strike, wreck, storm, scandal, first run, famous passenger, business, daily life
- `view`: event, place, people, train, newspaper page
- `view_of_the_paper`: for, against, neutral
- `text_status`: public domain, in copyright, unclear
- `confidence`: high, medium, low
- `color`: yes, no

## Picture use_status

Every picture gets one. If in doubt, use DO NOT USE.

| `use_status` | When |
|---|---|
| OK | Public domain, CC0 or CC BY |
| OK, SHARE-ALIKE | CC BY-SA |
| DO NOT USE | Everything else, including non-commercial, no-derivatives, all rights reserved and no clear license |

For DO NOT USE pictures, save links and details only. Never download, copy, crop, trace or edit the image.

## Rules

- Keep the event date and the print date apart.
- Keep an early casualty count and the final official count as two separate facts.
- Never present an invented quote or headline as real. New headline ideas go only in the writing notes, marked as new.
- Open every page you cite. No opened page, no record.
- Never guess a number, date or name. An empty field is fine.
- Prefer primary sources. Use Wikipedia only when nothing better exists, and mark it in `source_type`.
- If sources disagree, keep both facts and say so in the summary.
- Write in your own words. `exact_quote` is under 40 words, in the original language.
- Date anything about the present with the date it was checked.

A batch is done only after someone other than its researcher has rechecked it.
