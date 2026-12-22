# Batch 46 decisions: Southern Africa

**This batch is partial.** 11 people, 5 companies, 8 deals, against a target of about 40 records. The page-reading budget shared by all helpers ran out after the first 18 source pages, and its message said to stop and use what was in hand. Later searches were rate limited too.

## For the checker
- **Quotes are not confirmed word for word.** Direct download (curl) is blocked for these sites, so every quote came through WebFetch, which hands back text picked out by a small model. Reopen each page before trusting a quote.
- 36 fact rows have an empty exact_quote. The tool gave those facts in its own words, so no quote was written.
- true_story and summary fields rest on the other fact rows and have none of their own. A few details in them (Pickering's strike and gun incident, the 1914 connivance claim, the "nearly seven hundred" dismissed in 1914, 12 weeks in 1987) come from the same pages as their record.
- Most people have only one source. A friendly and a hostile source were not both found for most.
- Country is left empty for most people because the pages did not state it plainly.
- Delagoa award: the page as read gives interest from "the 25th day of June, 1899". That looks odd beside a payment on account in 1890, so the date was left out of the data. Check it.
- Lawley's first name came from search results and the page list, not a quoted line. Check it.

## Judgment calls
- Sivewright and Logan: the contract story rests on Wikipedia. No bribery is claimed.
- DEAL-046-003 has no type because none on the list fits a catering contract. The 1891 Sivewright traffic deal is kept in his own record for the same reason.
- Swifambo: the fronting statement is the appeal court's, as reported by GroundUp. PRASA officials named in that report were not given records.
- 1987 strike: the driver whose dismissal began it, and the workers later tried, were not given records. The figures 16,000 and 18,000 are both kept.
- De Aar gang fight with 60 dead: one modern article only, so left out and put in leads.
- Sir David Hunter: the page opened held almost nothing, so no record.
- George Pauling may also suit batch 60. No other batch file named him when this was written.

## Blocked or not reached
- curl: refused by the network settings for the source sites.
- WebFetch: hourly budget used up. WebSearch: rate limited. Unopened pages are in leads-46.csv.

## Pictures
- PER-046-001 and PER-046-006: only DO NOT USE pictures seen. Image links were not captured.
- Everyone else: not searched, because the budget ran out. This is not "searched, none found".
