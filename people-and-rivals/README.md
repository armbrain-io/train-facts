# People and rivals

Real railroad people and companies from around the world, 1830 to today: founders, financiers, engineers, labor leaders and swindlers, what they built, who they fought, the deals and how it ended.

Rows are unchecked until the batch progress file says done. IDs are PER-BBB-NNN, CO-BBB-NNN and DEAL-BBB-NNN (batch, then record); picture IDs add -P01.

## Files

| File | Holds |
|---|---|
| `plan.csv` | The batches and what each covers |
| `progress/batch-NN.csv` | Status of each batch: open, working, checking, done |
| `decisions/batch-NN.md` | Judgment calls made along the way |
| `templates/batch-NN-people.csv` | One row per person |
| `templates/batch-NN-companies.csv` | One row per company |
| `templates/batch-NN-deals.csv` | One row per deal or fight |
| `templates/batch-NN-facts.csv` | One row per sourced fact from the three files above |
| `templates/batch-NN-pictures.csv` | One row per picture |
| `templates/batch-NN-character-notes.csv` | One row per person, for writers |
| `templates/batch-NN-check.csv` | Changes made by the checking pass |
| `templates/leads-NN.csv` | Promising sources not yet used |

To start a batch, copy the templates into this folder and replace `NN` with the batch number.

## Allowed values

- `role`: founder, financier, engineer, manager, labor leader, politician, swindler
- `how_it_ended` (companies): merged, bankrupt, taken by the state, still running
- `type` (deals): purchase, merger, rate war, stock fight, strike, lawsuit, bribe, land grant, race to build
- `view`: portrait, office, home, works, cartoon, company emblem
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

- Call someone a swindler, briber or thief only if a court, an official inquiry or their own words say so. Otherwise write "accused of" and name the accuser.
- For living people, record only public work, from official records or established news outlets. No home, family or health details, and no accusations without a court ruling.
- Every motive in the character notes rests on a named fact row, or the field stays empty.
- Mark company histories and paid biographies as "company or family" in `source_type`.
- Add "check trademark" to the description of every company emblem.
- Open every page you cite. No opened page, no record.
- Never guess a number, date or name. An empty field is fine.
- Prefer primary sources. Use Wikipedia only when nothing better exists, and mark it in `source_type`.
- If sources disagree, keep both facts and say so in the summary.
- Write in your own words. `exact_quote` is under 40 words, in the original language.
- Date anything about the present with the date it was checked.

A batch is done only after someone other than its researcher has rechecked it.
