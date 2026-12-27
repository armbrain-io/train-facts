# Batch 359 decisions: Australian colonies, fares and freight rates, 1881 to 1893

All numbers were read on zoomed page images on December 27, 2026.

## Sources used

- Five issues of the Government Gazette of Western Australia on the state legislation site: 1881 no. 9 (PDF pages 6 and 7), 1883 no. 41 (pages 1 and 2), 1884 no. 49 (page 13), 1891 no. 26 (pages 6 and 7) and the supplement of May 6, 1893 (pages 1, 3, 4, 8, 14, 15 and 16).

## Choices

- Every record is from Western Australia. The gazettes were the one source found that prints full fares and rates and was open to use.
- Money is written "£ s d (as printed)". The tables print shillings and pence in columns (2 6); the amount is entered as 2s 6d and `_words` is set, because the script cannot match the two forms. The data file checks the digits against the quote.
- 1881: the notice is dated February 17, 1881 and gives no start date. The year is left empty for these 13 rows and the date of the notice is in the summary. Guildford to Fremantle is printed at the same fare as Fremantle to Guildford and was not entered twice.
- 1883 and 1884: the column says only "Fares". They are entered as one-way because the same page says a return ticket cost a fare and a half.
- 1883: stops whose distance is printed with a small fraction were left out, because the fraction is hard to read. Corpses are printed at 1s. per mile with no least charge.
- 1884: Taylor's, McGuire, Mercy's and Ryan's stops were left out. Bowes and Northampton have the same fares in the table.
- 1893: By-Law No. 46 came into force on May 27, 1893. Rates are given at up to 10, 50, 100 and 200 miles for all seven classes. Example goods come from the list on page 8; only part of the list was read. The rows apply to the class, not to a single cargo.
- 1893: classes M, A and B had least loads (page 4) and their rates were for haulage only (page 3). Fremantle to Perth had its own rates, so the mileage table does not apply between those two stations.

## Skipped

- parliament.qld.gov.au: the 1889 Queensland railway paper returned a client error to the page fetcher; not opened in the browser.
- archive.org "Statistics of the Colony of Victoria, 1873": marked non-commercial and no derivatives, and taken from the Bureau of Statistics; not used.
- abs.gov.au, ausstats, victorianrailways.net, bitre.gov.au, natlib.govt.nz, Trove, HathiTrust: not opened.
- 1898 Western Australian rate book: the page fetcher got a server error (not a refusal). See leads.
- Tasmanian papers 1875 no. 52 and 1878 no. 34: seen through the page fetcher, no rates or pay.

## Gaps

- No railway pay by job, costs, accounts or shipments. New South Wales pay is in batches 150 and 294, Victoria's 1884 pay in batch 345.
- Nothing before 1881 and nothing for Queensland, South Australia, Victoria, New South Wales or Tasmania.
- Some stored links differ from the address opened only in the page number after "#page=" or in viewer settings; these pages were reached by turning pages in the same file.

## Reuse terms (read December 27, 2026)

- The site's copyright page licenses most of its material under CC BY 4.0, but lists the "Western Australian Government Gazette" and "material that is no longer protected by copyright" as not available under that licence. It says "Copyright in the material displayed on this website is owned by the State of Western Australia." It prints no non-commercial, share-alike or no-reproduction rule for the gazettes. The gazettes used here date from 1881 to 1893 and are treated as out of copyright, so the rows were kept.

## After the check
- 96 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
- Government Gazette of Western Australia, 1881 to 1973: copyright in these issues has run out (50 years), so rows are kept.
