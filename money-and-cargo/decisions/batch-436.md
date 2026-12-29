# Batch 436: Belgian State Railway in the 1840s

One source was read on the page image: the report on the Belgian state railway for 1844, presented to parliament on 19 February 1845 (lachambre.be, 334 pages). Batch 149 already used its tariff and coke prices; nothing here repeats those rows.

## Choices

- Tie and coal prices are tender prices. Only cells with one price were used; cells with a range or several prices were left out.
- The report is dated February 1845, so 1845 prices are contract prices for that year. The report says the 1845 coal tender was held in 1844.
- The tie and coal tables print no money name. The report's own text gives tie prices in "fr." apiece (page image 17), so ties are in francs. It names no money for the coal tenders, so the currency of the coal prices is left empty.
- The tables run over two facing pages. Row names for 1842 to 1845 ties and for 1843 to 1845 coal are on the left page, matched by row order.
- Pay is printed only as yearly totals for groups of staff, with no head count. These are in the wages file, and each job name and summary says it is a total. They are not pay per person, and per_unit says "total for the whole group".
- Fares: 0.39, 0.29 and 0.19 francs a league are what the report calls the approximate base of the tariff. The other fares are average receipts per passenger.
- Receipts per ton are averages over trips of all lengths.
- 1843 receipts by kind are printed before 46,829.43 francs paid to the French railway administration. The 1843 total in accounts is after that payment.
- The report prints decimals with a hyphen (fr. 4-39). The build check cannot match that, so those rows carry the "_words" mark after a separate check in the data file.

## Checks

- Adding up to the printed totals: general administration, track and stations, salaried staff of the locomotive service, transport service, all five parts of the 1844 running costs, all four parts of 1843, receipts by kind for both years, small goods, luggage, money packets, livestock, horses, carriages and heavy goods.
- The locomotive service total (2,716,016.42 francs) was not proved from its lines: several small lines on page image 67 have unclear digits. None of those lines was used. The lines that were used were read at 400 percent, except spare parts for locomotives (111,000), read at lower zoom.
- Receipts per ton for hired wagons (11.89 and 12.46) match receipts divided by weight.
- The scan makes 3 and 5 look alike. Left out for that reason: second-class average fare of 1843, receipts per ton of class 2 and class 3 in 1843, coal at Monplaisir in 1842 and at Antwerp in 1840.

## Skipped or not reached

- Georgia Railroad reports 1840 to 1842 (archive.org item 1840-1842): the item's rights note asks commercial users to contact the holding library, so it was not used. Only an inside cover image was opened.
- Belgian report of November 1839 (dekamer.be): the page fetcher found no pay, coke price or freight tariff in the part it could read; the receipts section comes later. Not read on the scan.
- Not opened: Michigan Central 1848 pages, the Prussian handbook of 1844, the 1848 Disturnell guide and the British leads. This batch therefore has no United States, British or Prussian rows.
- Annexes on cartage costs (XVIII to XX), the Belgian-Rhenish tariff (XXVII) and monthly traffic (XXXIII) of the 1844 report were not read.

## Independent check

- Reuse: the Chamber's own site says in its FAQ that official acts carry no copyright and "Les documents parlementaires qui constituent des actes officiels peuvent donc être librement reproduits", distributed reports included; it advises naming the Chamber's site. Only the site itself, brochures and works from third parties need permission.
- All 111 records were compared with the page images. No amount changed and no record was removed. Changes are in batch-436-check.csv.
- The 1843 coke bonuses now name engine drivers only: shop foremen joined under an order of 6 May 1844.
- Coke-oven table XV (page images 99 and 100) prices the coal used in 1844 under "Fr. c." per hectoliter. It is about coal used, not the tenders, so it was not taken as proof of the tender currency.

## After the check
- 111 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
