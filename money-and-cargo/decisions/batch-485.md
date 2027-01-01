# Batch 485: Brazil 1920, more cargo by line

## Source used
- Statistics of the Railways of Brazil for 1920, federal railway inspectorate, printed 1924 (open scan on archive.org). Table 15, goods by kind, printed pages 108 to 111. The title page and the notice after it are cited as batch 483 read them; they were not reopened.

## Choices
- 139 shipment rows, all for 1920. These pages hold no 1919 cargo, so the 1919 half of the brief has no rows.
- Rows were picked by going down each of the 13 named cargoes in turn by size, skipping the cargo rows batch 483 already filed. Every line with a readable unfiled figure has at least one row. Santos a Jundiahy has none here because batch 483 filed all its named cargoes. Two trivial amounts (1,0 and 3,7 tonnes) were dropped.
- "Diversas" (sundry goods) and the network total rows are not filed.
- Figures keep the printed punctuation, slips included (47,491,0 for cereals in Rio Grande do Sul).
- A figure with a broken or faint digit was not filed, even where the totals suggest the digit. In quotes it is shown as "...".
- Line names follow batches 464 and 483 so rows can be joined. The quotes carry the name as the goods table prints it, for example "Mossoró—Porto Franco a Mossoró".
- Page 108 starts its last block again at row 30, while page 109 numbers the same rows 32 to 39. They were matched by position and the summaries say so.
- "_words" is set on salt rows, whose printed heading "Sal" is too short for the quote check. The batch script checks that each quote holds its figure.

## Sums that do not fit
All 56 line rows read were added up against the printed totals, and the lines of each network against its printed total row. S. Paulo Railway: sugar and salt miss the network total for the same reason as the two lines below.
- Oeste de Minas: 84 tonnes short; its cereals figure has a broken digit.
- Madeira-Mamoré: 50 tonnes over; its tobacco figure is broken.
- Rêde Sul Mineira: Cruzeiro a Tuyuty is 14 over and Tuyuty a Pratapolis 14 short. That equals the 14 tonnes of rubber printed on the first line, so the rubber was not filed.
- Campo Limpo a Vargem: 50 short with sugar read as 4.339. Ramal de Piracaia: 20 over with salt read as 459. Neither figure was filed.
- Four lines are off by less than one tonne, as are three network totals.
- Batch 483 quotes the cloth figure of Itararé ao Uruguay as 1 831,0 inside its maté leaf row. It reads 1 834,0 here, and only that fits the network total of 3.197,0. Batch 483's filed value is not affected.

## Sites
- No site refused the browser and no bot check appeared.

## Gaps
- More readable cargo cells remain on these pages, mostly small amounts. See leads-485.csv.

## After the check
- 139 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
