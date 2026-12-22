# Event cards

One card per news record. The player runs a railroad, meets the event, picks a choice, and sees effects.

**Output:** `event-cards/data/<batch>.jsonl`, one JSON object per line. **Claim:** the batch.

| Field | Rule |
|---|---|
| `card_id` | `EC-<record id>` |
| `record_ids` | list with that one id |
| `source_status`, `source_hash` | copy from `source.py`; hash is `{"01-001": "9091d5af73"}` |
| `date` | the record's `event_date`, unchanged |
| `title` | up to 70 characters |
| `setup` | up to 450 characters, facts from the record only, told to the player |
| `choices` | 2 or 3, each `label` (70), `effects`, `result` (260) |
| `effects` | whole numbers -3 to 3 for `money`, `workers`, `track`; optional `rivals`, `public`. Higher is always better for the player: `rivals` +2 means your line gains on its rivals |
| `what_really_happened` | from `how_it_ended`; `""` if the record has none. Do not use it to make one choice "correct" |
| `invented` | `["title","choices","effects","results"]` |
| `sensitive` | `true` if anyone was killed or hurt, or the event involves violence or discrimination |

## Writing rules

- No choice may be at least as good as another on every effect. Each one costs something.
- Choices and results are game fiction about "your line". Do not say what a real person decided, thought or did wrong.
- Deaths are told plainly. No jokes, no score for harm.
- Never offer a choice that rewards discrimination or violence against a group.
- Write numbers from the record as digits. The validator rejects digits the record does not hold.

## Worked example

```json
{"card_id":"EC-01-001","record_ids":["01-001"],"source_status":"unchecked","source_hash":{"01-001":"9091d5af73"},"date":"1852-12-24","title":"Steam up, and no rails yet","setup":"At Harrisburg, Texas, your locomotive is in steam and its whistle answers the boats on Buffalo Bayou. A ship with rails has just reached Galveston. Grading of 20 miles is complete, but no track is laid.","choices":[{"label":"Hire extra hands and lay rail at once","effects":{"money":-2,"workers":-1,"track":3},"result":"Track climbs out of town quickly. The pay book and the crews both feel it."},{"label":"Lay rail at a steady pace with the crew you have","effects":{"money":-1,"workers":1,"track":1},"result":"The work is slower, the men last, and the cash box holds."},{"label":"Hold an open day to win planters' subscriptions first","effects":{"money":2,"workers":0,"track":-1,"public":2},"result":"Pledges come in while the rails wait in their stacks."}],"what_really_happened":"The writer expected track-laying to start on the following Monday and planters to be using the line within three months.","invented":["title","choices","effects","results"],"sensitive":false}
```
