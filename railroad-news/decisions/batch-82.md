# Batch 82 decisions

- Papers Past (paperspast.natlib.govt.nz) showed a human check (hCaptcha) in the browser; not worked, site skipped by every route.
- Web searches were rate limited (429) and the hourly fetch limit was used up until 06:00 UTC on 22 Dec; the browser window was already in use by another helper of the same session, so it was left alone.
- Trove (trove.nla.gov.au) returned an access-denied page to the fetch tool; Welsh Newspapers Online and the California Digital Newspaper Collection refuse automated fetches (robots). All three skipped by every route.
- Library of Congress newspaper search: fetch service at its shared cap on two tries, not opened.
- The fetch tool answers through a reader that quotes at most about 125 characters verbatim, so quotes are short.
- Leads come from search result titles only; none of those pages was opened, so what they hold is a guess from the title.
- Stopped early: page fetches are used up until 07:00 UTC, after the 06:52 stop, and the only browser window is in constant use by another helper. Batch left open; start from the leads file.
- No records: no page could be opened for this batch.
