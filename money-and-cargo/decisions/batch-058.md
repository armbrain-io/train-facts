# Batch 058 - South Africa, 1860 to today

- Main sources: the official handbook of the Cape Colony (about 1875), the official handbook of the Cape and South Africa (1893), the Natal railway guide (1903), a Dutch history of the Netherlands-South African Railway Company, the South African Railways brochure of April 1924, a House of Assembly debate of 5 April 1928, a Government Gazette notice of 29 July 2026 and the government news agency's report on Transnet's 2025/26 results.
- Where the scans come from: all archive.org books used name the University of California Libraries as contributor. The Dutch history is on the University of Pretoria's own repository. The brochure is on DRISA (a volunteer project with Transnet) in its "SAR / THL Publications" collection; the project says it digitizes the Transnet Heritage Library.
- Left out on purpose: DRISA's run of General Manager's Annual Reports, 1910 to 1972. The site does not say where those scans come from, and the statistics page of the 1972 report still shows part of an "Original from" footer like the one HathiTrust puts on its page scans. HathiTrust refuses our browser, so these may be copies of its scans. Nothing from that collection was used. This is why the 1930s to 2010s are empty.
- The debate is a transcription by the ZA Hansards website, which says it works from physical copies. No scan was found. Its 1927-28 railway accounts are a revised estimate, not final accounts.
- Money: pounds everywhere before 1961 (sterling in the colonies, then South African pounds), rand and cents for 2026. The Dutch history prints both guilders and pounds; pounds are used and the guilders are in the summary. Its £ s d sums are written with dots, as printed.
- Shillings and pence are written 17/9 in the Natal guide and kept that way.
- Fares and prices with no date on the page have an empty year. The summary gives the book's date.
- Fares from Durban to Pietermaritzburg are for 70¾ miles; the distance field is empty because it only takes whole printed numbers.
- The Natal table is printed sideways, one column per year. Year, label and figure are joined in the quotes with "..." at each join. The same is done for the South African Railways and Dutch tables; ditto marks are not written out.
- Checks done: South African Railways earnings, tons and surplus add up in every year used. Natal expenses as a percent of receipts match the printed percents in every year used. The Dutch company's costs and profits add up to its receipts in 1895, 1897, 1898 and 1899. In 1896 the printed profit in pounds is £100,000 too high; the guilder figures add up, so it looks like a misprint. It is kept as printed and explained in the summary.
- One misprint: the increase in live stock from 1909 to 1923 is printed "71 ,303" but the yearly figures differ by 715,303.
- South African Railways years overlap: the year to 31 December 1916 is followed by the year to 31 March 1917. The 1917 row was not used.
- The 2026 rail charges are what train operators pay to use the track. They are filed as rates (cargo) and tolls (passenger trains and loose locomotives), not as shippers' freight rates.
- Refused or not usable: the full-text search of one archive.org handbook (1886) was broken. The Metrorail fare notice of 2025 gives only the size of the increases, so no fare was taken from it.
- Not found in the time available: published freight rates for wool and ostrich feathers, Orange Free State figures, and anything between 1930 and 2025.
- Independent check: every source was reopened. The 1924 brochure's pages carry only DRISA's own footer, its cover is a scan of a worn paper copy, and nothing points to HathiTrust or Google; DRISA does not name the holding library. The 1927-28 row is now filed under 1928, the year the financial year ended. All changes are in batch-058-check.csv.

## After the check
- All 103 records kept; the checker changed quotes, source labels, summaries and one year. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite those fixes.
