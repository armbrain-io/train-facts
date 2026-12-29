# Batch 429 - Dutch East Indies pay, fares, coal and accounts, 1894 to 1920

## Sources used (read on the scanned page in the browser)
- Dutch colonial reports (Koloniaal Verslag) of 1895, 1900, 1906, 1910, 1918 and 1921: Leiden University scans on archive.org, marked public domain.

## Choices
- Pay is for private railway and tram workshops, by region, for 1917 and 1920. The tables name no company, so the railroad field gives the kind of workshop and the region.
- Where the table prints a range ("0,85 à 3,50"), the low and high ends are two rows, marked "lowest" and "highest" in the job. The pages call these average daily pay.
- "Inlanders" is translated as Indonesians and "Vreemde oosterlingen" as foreign Asians.
- The 1917 heading for Soerabaja stands at the foot of image n611; its rows are on n612.
- "f" is entered as guilders. The guilder mark is printed only on the top row of each wage page, so the currency quote comes from another row of the same page, always from the same pay column.
- A small raised 5 after the cents is half a cent (14,76⁵ is 14.765). In lengths it is half a kilometer.
- 1894 accounts: row names are on the left page (n555) and the private lines on the right page (n556), so quotes for private lines join the two with "...".
- One-cent tariff of 1900: the pages do not print "per kilometer", so the unit is empty.
- Coolie pay for 1899 is general pay by region, so it is in costs as an everyday price.
- Atjeh 1904: cost is the "actual working cost" without extra works, which matches the printed deficit.
- Rate of 1895 for coal: a credit between two government services, so rate_kind is empty.

## Totals checked
- 1894: the ten lines add up to the printed totals for gross receipts (13,365,328), costs (6,042,940), passengers (10,641,876) and freight tons (1,779,568). Net equals receipts less costs on every line, and the parts of the receipts add up on every line.
- Deli 1894: the parts add up only with the season tickets and special trains in note hh.
- Atjeh 1899 and 1904: receipts less costs give the printed deficit.

## Left out because another batch has them, with differences seen
- Batch 215 has Atjeh 1898 and 1905. For 1905 it has cost 799,970 (all spending); this report also prints 682,144 without extra works.
- Batch 215 has Tegal-Balapoelang 1894 with receipts of 71,421. This report prints 71,521, and its parts add up to that. Both sources were reopened in the check: the batch 215 value is kept and the other figure is added there as a conflicting fact.
- Batch 215 has Batavia-Kedong Gedeh 1894 with receipts of 302,180. This report prints 307,607, and its parts add up to that. Handled the same way.

## Gaps
- No pay for drivers, firemen or station staff was found by the word searches made. No new Suriname rows: earlier batches used those reports, and the searches gave no railway pay.
- No shipments. The reports were not read in full. No page after 1920 was used.
- kitlv-docs.library.leiden.edu was not opened. No site refused the browser. One archive.org search address returned an error.
- `tools/build.py` does not know the "f" mark, raised digits or Dutch line names; a small wrapper outside the repo added them. Do not rebuild this batch with the plain script.

## After the check
- 106 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
