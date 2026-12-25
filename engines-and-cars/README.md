# Engines and cars

Locomotive, passenger car and freight car classes from around the world, 1830 to today: who made them, what they cost, what they could do, how they looked and why they were replaced. One record is one class or type.

Collection is in progress. Rows are unchecked until their batch's progress file says done.

## Files

| File | Holds |
|---|---|
| `plan.csv` | The batches and what each covers |
| `index.csv` | Start here: one line per class in checked batches, with other names, tags and the `file` to open |
| `progress/batch-NN.csv` | Status of each batch: open, working, checking, done |
| `decisions/batch-NN.md` | Judgment calls made along the way |
| `templates/batch-NN.csv` | One row per class or type |
| `templates/batch-NN-facts.csv` | One row per sourced fact |
| `templates/batch-NN-pictures.csv` | One row per picture |
| `templates/batch-NN-build-notes.csv` | One row per type per look, for 3D artists |
| `templates/batch-NN-check.csv` | Changes made by the checking pass |
| `templates/leads-NN.csv` | Promising sources not yet used |

The batch files (`batch-NN.csv`, `batch-NN-facts.csv`, and so on) sit beside this README and follow the templates.

To start a batch, copy the templates into this folder and replace `NN` with the batch number.

## Allowed values

- `kind`: steam, diesel, electric, railcar and multiple unit, passenger car, freight car
- `view`: left side, right side, front, rear, three-quarter, cab, interior, underside, drawing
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

- Keep numbers in the source's unit. A metric version is a separate fact marked "converted".
- Design speed, everyday speed and record speed are separate facts.
- Keep prices as printed, with currency and year. No inflation adjustment.
- Black and white and hand-tinted pictures are not evidence of color.
- Open every page you cite. No opened page, no record.
- Never guess a number, date or name. An empty field is fine.
- Prefer primary sources. Use Wikipedia only when nothing better exists, and mark it in `source_type`.
- If sources disagree, keep both facts and say so in the summary.
- Write in your own words. `exact_quote` is under 40 words, in the original language.
- Date anything about the present with the date it was checked.

A batch is done only after someone other than its researcher has rechecked it.

## IDs

Classes are `RS-BBB-NNN` (batch, then record). Pictures add `-P01`. An ID is never reused.

## Searching and tags

Search `index.csv` first, then open the batch files named in its `file` column (two-digit numbers, such as `batch-07.csv`). The files with three-digit numbers, such as `batch-007.csv`, come from a separate, unchecked run that reused some of the same IDs: do not use them. `other_names` and `tags` are separated by `; `.

Tags:

- Use: express, passenger, mixed-traffic, goods, mail, mineral, shunting, switcher, road-switcher, suburban, commuter, interurban, high-speed, dock, industrial, quarry, royal
- Engines: tank, single-driver, compound, articulated, rack, mountain, diesel-electric, diesel-hydraulic, electro-diesel, gas-electric, ac, dc, third-rail, overhead, box-cab, steeple-cab, cab-unit
- Multiple units: railcar, multiple-unit, diesel-multiple-unit, electric-multiple-unit, streamliner
- Passenger cars: carriage, first-class, second-class, third-class, sleeping, dining, saloon, open-saloon, compartment, corridor, clerestory
- Freight cars: wagon, boxcar, covered-van, open, flat, well-wagon, gondola, hopper, ore-car, tank, reefer, stock-car, container, caboose, brake-van, private-owner
- Running gear: four-wheel, six-wheel, bogie
- Gauge: narrow-gauge, standard-gauge, broad-gauge
- History: preserved, replica, one-off, unsuccessful, numerous (100 or more built)

Tags are a sorting aid added by the researcher, not sourced facts.

## source_type values

maker, patent, museum, archive, engineering journal, book of the day, railway company, preserved railway, history society, history site, magazine, commercial site, enthusiast site, Wikipedia, other site, and converted (a metric figure worked out from the quoted original).

Fan and shop sites are used only to find better sources. Their pages are listed in the leads files. A few name, kind, country and railroad facts still cite one (`source_type` enthusiast site).
