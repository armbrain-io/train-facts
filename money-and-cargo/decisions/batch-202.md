# Batch 202 - Netherlands, 1900 to 1950

- Source: scans of the weekly journal Economisch-Statistische Berichten (issues of 1921, 1924, 1926 and 1939) on esb.nu, the journal's own site. Every number was read on the page image.
- Money is guilders, printed "f". The passenger income of 1927 to 1937 is in millions of guilders and covers traffic inside the country only. The 1926 figure (70.9) was left out because batch 081 already has all passenger income for 1926.
- Border freight 1929 to 1937 is in thousands of tons, as printed. The table says "per spoor" (by rail) and names no railway, so the railroad field is empty. It does not define the ton or say whether transit goods are included.
- Losses for 1935, 1936 and 1937 are rounded millions given in the text. The 1938 loss is an expectation, so it was left out.
- Coal: 3.50 guilders is the printed normal tariff. The page does not say whether the 2.50 for 650-ton trains is published or paid, so rate_kind is empty. "Ruim" (rather more than) is explained in the summaries.
- July 1921 receipts are for one month, so they are shipment rows. The Dutch East Indies lines in the same table were not used. The Zuider Stoomtramwegmaatschappij was left out because its amount ends in half a cent.
- 1924 staff cost (96,141,000) has no matching column and was left out.

## Totals checked

- Border freight: rail, road and water add up to the printed total in all 36 cases.
- July 1921: the railway row and the Rotterdam tramway row add up. The other tramway totals are higher than passengers plus goods; the table does not say why.

## Sites skipped

- None refused. The yearbooks (Jaarcijfers) were not opened, for lack of room.

## Gaps

- Nothing for 1900 to 1920 or the 1940s. No wages and no new fares. Page finder checks of eight 1930s and 1940s issues found no Dutch railway tables in the part it could read (editions 851, 1037, 1196, 1507, 1641, 1679, 1684; 1538 may have them at the end).

## After the check
- 62 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
