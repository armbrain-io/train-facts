# Batch 390 - China 1932 to 1949: Kiaochow-Tsinan Railway goods tariff of 1936

- One source, a scan of a National Library of China copy on Wikimedia Commons, read on the page images. The Commons file page marks it public domain (checked December 28, 2026). The cover prints "in force from 1 June of year 25 of the Republic", which is 1936.
- Searched the batch files first: no Kiaochow-Tsinan freight rates for 1936 were there. Batch 137 has coal tonnage and accounts for this line, not repeated.
- Money is written as the page prints it, 元 (yuan). Charges printed in Chinese numerals as jiao, fen and li are typed as decimals of a yuan (10 li = 1 fen, 10 fen = 1 jiao, 10 jiao = 1 yuan). The pages do not say which paper or silver money, so no record says so.
- Basic rates (PDF page 19): the later bands are 75, 37.5 and 18.75 percent of the first band in all six classes, which matches the reductions printed on PDF page 20.
- Table charges at 400 kilometers (PDF pages 36 and 52): worked out again from the basic rates, and all 12 agree after rounding to fen.
- A note under the distance tables adds a 20 percent surcharge on top. It is blurred on PDF page 36, where it can be misread as 30 percent, but clear on pages 35 and 52. Page 2 dates the 20 percent surcharge from 1 May 1931 and the worked example on page 271 adds 20 percent. The records keep the table figure and say so. The special-rate page read here does not say whether the flat coal and coke rates carry the surcharge. The book's worked example for inland coal (PDF pages 272 and 273) adds none.
- Coal to the harbor has two rows: the flat 2.52 yuan and the temporary cut price of 2.016, printed as actually collected until the end of September 1936. Both are tariff prices, so rate_kind is published.
- Loading charges are handling fees, not carriage. They are kept in rates with "loading charge" in the cargo field. Unloading has the same price in every row and gets no row of its own.
- Every row is marked as an exception to the script's quote check, because quotes are in Chinese; each amount was compared with its quote by hand.
- Page links: pages 3 and 77 were opened at the plain address. Pages 1, 36, 52, 55 and 76 were opened at the same file with a reload mark (?n=) before the page number. Page 19 was reached by turning two pages from page 17.

## Gaps
- No passenger fares were found for 1932 to 1949. No Manchuria rows and nothing after 1936 were added.
- The batch covers one railway and one year.

## Looked at, not used
- National railway travel guide (Commons, NLC416-12jh004642-49141): the contents page names the Japanese Railway Agency (鐵道院), so it looks older than this period; the date was not checked.
- Handbook of Chinese railways (Commons, NLC416-07jh008691-3555), PDF page 104: explains that second and first class cost two and three times third class, with no amounts.
- Tientsin-Pukow travel guide (Commons, NLC416-07jh009331-17366): a 1930 edition, already used in batch 307.
- Tsingtao harbor bureau charges for loading wagons at the wharf (PDF page 78 of the tariff): charged by the port, not the railway.
- The page fetcher answered "url not found" for every Commons address; the browser opened them.
- English and Japanese sources were searched for on the web only; none was opened.

## After the check
- 73 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
