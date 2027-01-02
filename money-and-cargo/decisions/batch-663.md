# Batch 663 decisions: Italy, 1850s

Numbers were read on page images on January 2, 2027. The brief called the 1850s empty; batch 524 already holds 12 fares and 6 luggage rates from the 1852 guide and batch 525 holds fares from a guide catalogued 1860, so none of those were repeated.

## Sources

- Handbook for Travellers in Southern Italy, London 1853 (title page n5), archive.org item handbookfortrav03blewgoog. Scan pages read: n99, n101, n190, n191, n192, n194, n195.
- Handbook for Travellers in Northern Italy, fourth edition, London 1852 (title page n7), archive.org item handbookfortrav18firgoog. Scan pages read: n47, n173, n174, n336, n337, n464, n490.
- Both item records say NOT_IN_COPYRIGHT and name no other licence; no HathiTrust mark was seen on the pages read. The records were read through the page fetcher, which did not reach the end of them.

## Choices

- Neither guide dates its prices, so year is empty on every row.
- Money is kept as printed: Neapolitan ducats, carlini, grani and piastres; francs and cents at Turin; fr. at Milan; zwanzigers at Venice; pauls at Leghorn; scudi for the Rome to Naples stagecoach.
- Leghorn to Florence: page 424 prints 7s., 4s. 6d. and 3s.; page 450, under "Railroad to Pisa and Florence", prints 7 pauls, 4/6 pauls and 3 pauls. Batch 524 left these out. Here the page 424 fares are kept as printed and each summary states the conflict. They should not be used as a firm price.
- The Southern Italy guide says the Naples lines run "at moderate fares" in its railroad section (n99) and prints no figure there, so there are no Naples railway fares.
- Monthly passenger counts are in shipments, as "nearly" and "about" figures. They are averages, not yearly totals.
- Stagecoach and omnibus fares are marked in the class column as not railway fares. Theatre seats, guides, carriages, post horses and gondolas are everyday prices. Boats, landing charges and passport fees were left out.
- The cost of building the Capua line (1,200,000 ducats, n99) was left out because no record kind fits it.
- The quote check was switched off for ranges, amounts printed as words, the two ducats-and-grani amounts and the Leghorn to Florence fares; these were compared with the page by eye. The checking script does not know "pauls", so the currency quote for the Leghorn coach runs on into the next sentence, which also prints pauls.

## Left out as unclear

- Venice: the fraction for later gondola hours and for the church sacristan; the price of dinner at the Restaurant Français (3 or 8 zwanzigers).
- Milan: the fraction for later carriage hours. Kingdom of Naples: the fraction in the price of three horses for a day.

## Gaps and sites

- No freight rates, yearly receipts or wages were found in the pages read.
- The book search does not work for the 1858 Southern Italy guide (item not indexed), and the page fetcher hit its limit once. No site refused the browser.

## After the check
- 88 records kept, none removed; 1 game note fix. `tools/build.py` must not be rerun for this batch from the old data file.
