# Batch 001 decisions

- INCOMPLETE: 2 of up to 40 records. WebFetch hit its hourly limit; the tool said not to retry before the next UTC hour (06:00 UTC, 12:00 AM CST). WebSearch was also rate limited. Status left at "working", not "checking", so the batch is resumed.
- To resume: open the links in leads-001.csv first. 12 museum records there were requested and refused by the limit, not by the site.
- Quotes came through WebFetch, which reads pages with a small model. Check each one against the live page. The museum page and the Wikipedia page were served as stored copies (2026-11-23 and 2026-12-21).
- RS-001-001 weight: the tool gave 38 tons 9 cwt once, but the quote it returned was cut at "38 tons", so only 38 tons is recorded.
- RS-001-002 number_built: the GER Society page gives 289, but no exact quote was obtained, so it is named in the summary and leads but has no facts row.
- RS-001-002 pulling_force: the source page also lists 24,340 lb under the same label. 16,942 lb matches 17.5 x 24 in cylinders, 4 ft 11 in wheels and 160 psi, so it was used.
- Pictures: none viewed. None is OK to use. An open-license picture search for both records is still to do (the search was rate limited, so this is not "searched, none found").
