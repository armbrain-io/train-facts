# Batch 14 (Mexico) decisions

- The shell's network settings refused curl for the web hosts tried (e.g. sec.gov, revistas.inah.gob.mx, en.wikipedia.org). Pages were opened with WebFetch only, which returns text through a summarizing model. Quotes were requested verbatim, not compared against raw page text by script. Checkers should compare them.
- WebFetch reached its hourly limit at about 05:03 UTC; no pages could be opened until the next hour. Rows with an empty exact_quote come from a page whose WebFetch answer paraphrased instead of quoting. They need a quote added from the source.
- Where a fact row cites a page that disagrees with another, both are kept as separate rows for the same field.
- Arthur Stilwell left out: his main railroad work was in the United States.
