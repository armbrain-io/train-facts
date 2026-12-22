# Storylines

Chains of related records: a **campaign** (one long effort), a **rivalry**, or a **recurring character** (a person, company or place that keeps coming back).

**Output:** `storylines/data/<theme>.json`, a JSON list of storylines. **Claim:** the theme name (`claim.py storylines texas-outlaws your-name`). Look at existing files and claims first so two themes do not cover the same records. `railroad-news/index/` helps you find links.

| Field | Rule |
|---|---|
| `storyline_id` | `SL-<theme>-NN` |
| `kind` | `campaign`, `rivalry` or `recurring-character` |
| `title` (80), `premise` (500) | your framing, facts from the records only |
| `link_basis` (300) | what the records share: a company, person, place or cause named in them |
| `record_ids` | 3 or more |
| `source_status`, `source_hash` | `checked` only if every record's batch is done; one hash per record |
| `chapters` | in date order, each `record_id`, `card_id` (`EC-<id>`), `beat` (400) |
| `recurring` | each `name`, `real` (true or false), `note` |
| `invented` | what you made up, e.g. `["title","premise","beats"]` |

## Rules

- Link only what the records show. Two events near each other are not a cause and effect unless a record says so.
- A real name in `recurring` must appear in those records. A fictional character has `"real": false` and a note saying it is invented. Fictional characters never accuse, harm or speak for a real person.
- No quoted speech.
- A beat tells that chapter's event and may add a game hook ("your line must now choose...").

## Worked example (shape)

```json
[{"storyline_id":"SL-example-01","kind":"rivalry","title":"...","premise":"...","link_basis":"Records name the same two railroads","record_ids":["01-002","...","..."],"source_status":"unchecked","source_hash":{"01-002":"..."},"chapters":[{"order":1,"record_id":"01-002","card_id":"EC-01-002","beat":"Two roads court the planters of Washington County, and a public meeting sides with the Harrisburg line."}],"recurring":[{"name":"Paul Bremond","real":true,"note":"President of the rival road, as named in the record"}],"invented":["title","premise","beats"]}]
```
