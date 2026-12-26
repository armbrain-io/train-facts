# Batch 303: Egypt and Sudan, fares (pay not found)
## Choices
- Two guidebooks on archive.org, read on the page images: the 1885 Lower Egypt guide (item egypthand00karl) and pages of the 1914 guide that earlier batches had not used.
- The 1885 scan has no title page. Its preface calls it the second edition; the year 1885 comes from the library's catalogue and a pencil note, so `year` is empty and the summaries say so. Prices in both guides are undated.
- The 1885 guide mostly prints fares in a row without class names. They are recorded as "first of the three fares" and so on, not as first, second or third class.
- The 1885 guide prints "paras" only after the last fare in a row ("111 piastres tariff 30, 74 pias. 20, 44 pias. 30 paras"). Amounts are kept as printed; summaries write "paras" out in full.
- Tanta to Damietta (54 and 36 piastres) is printed again for the other direction; it is recorded once.
- Alexandria to Cairo and Suez fares also exist from the 1878 guide (batch 203). These rows are the later edition with different prices.
- The Shellal to Wadi Halfa rows are Sudan Government river steamers that met the train, marked as steamers in the summary.
- Built through a small wrapper outside the repo that adds "pias", "piast" and "£E" as money words; the shared script was not changed.
## Skipped
- iris.unito.it, a book chapter on Sudanese trade unions (An Uphill Job): non-commercial licence, and the page fetcher found only percentage raises. Not used.
- qdl.qa and HathiTrust results came up in searches and were not opened.
- Two debates in the British parliament record (27 March 1911 and 30 July 1951) were checked with the page fetcher; it found no pay by job. The site did not refuse.
- One archive.org metadata request hit the fetch service's own limit; it was not needed.
## Gaps
- No railway pay by job was found for either country. Searches in English only; French and Arabic were not tried for lack of budget.
- No fares for 1855 to 1877, or for 1915 to 1963.
- The 1885 page with the fare to Ramleh, the Cairo cab and omnibus tables, and the Bedrashen fare were not read.

## After the check
- 68 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
