# Period-style newspaper articles

One new article per news record, written as a paper of that day might have. It is **new writing**, never presented as a real report.

**Output:** `articles/data/<batch>.jsonl`. **Claim:** the batch.

| Field | Rule |
|---|---|
| `article_id` | `NA-<record id>` |
| `record_ids`, `source_status`, `source_hash` | as for event cards |
| `masthead` | one of the invented names below |
| `issue_date` | the first date written as `YYYY-MM-DD` (or `YYYY-MM`) anywhere in `first_reported`; if none, the record's `event_date` (empty if the record has none) |
| `headline` | up to 90 characters, your own (not copied from `headlines_as_printed`) |
| `body` | 80 to 230 words; shorter is better than padded |
| `new_writing` | `true` |
| `notice` | `New writing for the game. Not a real newspaper report.` |

Mastheads: The Cowcatcher Chronicle, The Semaphore and Whistle, The Brass Lantern Dispatch, The Sleeper and Spike Gazette, The Footplate Examiner, The Coupling Pin Courier.

## Writing rules

- Use only what was known on the issue date. Ignore `what_came_out_later` and, if it happened later, `how_it_ended`.
- **No quotation marks and no quoted speech.** Not from real people and not from made-up ones.
- No invented people, numbers, causes, weather or crowd sizes. Period tone comes from word choice, not from new facts. `period_words` helps.
- Accusations stay as accusations: "is said to", "stands charged". Never add wrongdoing.
- Do not repeat slurs or the prejudices of the period.
- Write numbers from the record as digits.

## Worked example

```json
{"article_id":"NA-01-001","record_ids":["01-001"],"source_status":"unchecked","source_hash":{"01-001":"9091d5af73"},"masthead":"The Cowcatcher Chronicle","issue_date":"1853-01-05","headline":"The Iron Horse Finds Its Voice at Harrisburg","body":"We have word from Harrisburg that steam has been raised upon the locomotive there, and that its shrill whistle gave answer to the voices of the steamers on Buffalo Bayou. Our readers who have long been promised a railroad may take this as the first sound of it. The grading of 20 miles is reported complete, and a vessel bearing rails has reached Galveston. It must be owned that no track yet lies upon the ground. The friends of the road expect the laying to begin without delay, and hope the planters will before long send their crops to market by it. We shall watch the teamsters and their oxen with interest, for their long season of mastery may be drawing toward its close.","new_writing":true,"notice":"New writing for the game. Not a real newspaper report."}
```
