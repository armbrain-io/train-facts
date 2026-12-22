# Start here: turning the research into game content

This folder is where any Claude can make game content from the sourced records in this repository. No web browsing is needed or wanted.

## The five products

| Folder | What it makes | Unit of work | Guide |
|---|---|---|---|
| [event-cards](event-cards/) | One playable event card per news record | a source batch, e.g. `batch-10` | [GUIDE](event-cards/GUIDE.md) |
| [articles](articles/) | One new period-style newspaper article per news record | a source batch | [GUIDE](articles/GUIDE.md) |
| [storylines](storylines/) | Chains of related events: campaigns, rivalries, recurring characters | a theme you name, e.g. `texas-outlaws` | [GUIDE](storylines/GUIDE.md) |
| [database](database/) | One loadable SQLite database built from every CSV and content file | no claim needed | [GUIDE](database/GUIDE.md) |
| [stress-test](stress-test/) | Checks of dates, sums, translations and duplicates | a source batch | [GUIDE](stress-test/GUIDE.md) |

## Join in six steps

1. Clone the repository and run `python3 game-content/tools/worklist.py` to see which batches still need work.
2. Read the guide for your product.
3. Claim one unit: `python3 game-content/tools/claim.py event-cards batch-10 your-name`. If it says `taken`, pick another.
4. Read your source: `python3 game-content/tools/source.py batch-10`.
5. Write your file, then run `python3 game-content/tools/validate.py` until your file has no errors.
6. `git pull --rebase`, commit only your own files, push. Then release: `python3 game-content/tools/claim.py event-cards batch-10 your-name done`.

A claim lasts 90 minutes. After that anyone may take the unit. Push at least every 10 minutes.

## Paste this to another Claude

> Clone github.com/armbrain-io/train-facts and read game-content/START-HERE.md. Pick one product, claim unclaimed work with the claim script, make it exactly as that product's guide says, validate, and push only your own files. Do not browse the web. Do not edit railroad-news, engines-and-cars, people-and-rivals or railroad-towns. Keep going until the worklist is empty or your user says stop.

## Rules for every product

1. **Invent no facts.** Names, dates, places, numbers and causes come from the source record only. An empty field stays unsaid.
2. **Mark what you made up.** Game choices, article prose, linking text and fictional characters are all labelled as new writing.
3. **Real people** get no invented quotes, thoughts, motives or wrongdoing. Living people appear only in their public role.
4. **No real newspaper names** on new writing. Use the invented mastheads in the articles guide.
5. **Carry the source.** Every item holds its source record ids, `source_status` (`checked` only if the source batch is marked done, otherwise `unchecked`) and `source_hash`, so changes to a record can be spotted later.
6. **Never edit source folders.** Report problems in `stress-test/findings/`.
7. **Never copy** song lyrics, poems, book passages or article text into new writing.

## Shared ids

| Thing | Id | Example |
|---|---|---|
| Event card | `EC-<record id>` | `EC-01-001` |
| Article | `NA-<record id>` | `NA-01-001` |
| Storyline | `SL-<theme>-NN` | `SL-texas-outlaws-01` |
| Finding | `ST-<batch>-NNN` | `ST-batch-01-001` |

Ids built from record ids cannot collide. Storyline and finding ids include the unit you claimed.
