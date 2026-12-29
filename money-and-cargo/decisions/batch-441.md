# Batch 441 - Latin America, passenger fares and railway pay, 1963 to 1974

- 123 records: 64 fares, 13 freight rates, 7 railway wages, 39 everyday prices and town or farm pay. Countries: Brazil, Chile, Costa Rica, Ecuador.
- Overlap: checked against every batch CSV by country, railway, year and item. No earlier batch used the São Paulo decrees. Chilean pay for 1965 and 1966 and Costa Rican pay for 1965 and 1969 are in earlier batches, so only later years were added. Chilean 1968 prices were left out for the same reason, and so was the 1976 column for Ecuador.

## Choices
- Brazil: the tariff tables are pictures inside the decree pages. The page prints money with a mark before the thousandths, such as 6,57.0 or 8,60.00. These are written as 6.570 and 8.6000. The steps agree: on the Paulista each distance band is one tenth of the first band lower than the one before.
- Brazil: only "Cr$" is printed, so the currency is "Cr$ (as printed)". The year is that of the decree; each one says it starts on publication. The summaries give the date of the official gazette from the archive's law pages, one day after the date printed at the foot of each decree.
- Decree 43.059 covers four railways with one set of sheets. Items that name Sorocabana stations or lines are filed under the Sorocabana; the rest carry all four names. Some general items (booklets, berths) may have been used mainly on the Sorocabana; the page does not say.
- Decree 43.059 was corrected in print (tables C-1 to C-5, C-9 to C-14, D-1, D-2). The correction was read. It changes no figure used here.
- Decree 45.812 (December 1965) calls its bases a ceiling to be reached in stages. The summary says so.
- The Campos do Jordão decree prints two numbers, 43.945 in the title and 42.945 over the sheets. The law archive lists it as 42.945.
- Its suburban fare has no per_unit, because the page does not print one.
- Chile: the 1969 railway pay is far above 1966. The footnote limits 1965 and 1966 to Valparaíso and gives no town for 1969. The summary warns about this.
- Costa Rica: loaders get less in 1972 than in 1971. Kept as printed.

## Left out because the print is not clear
- Paulista 1963: upper berth (720 or 729) and luxury car for three sections (200 or 203).
- Costa Rica: track workers 1971.
- Sorocabana December 1965: per-kilometer tables, the picture is too broken.
- Chile: lorry drivers 1969, their footnote was not read.

## Reuse terms
- al.sp.gov.br: the licence page says the portal's content is under Creative Commons Attribution 4.0 (https://www.al.sp.gov.br/alesp/license/). The checker opened the page in the browser and read: "O conteúdo do Portal da Alesp - www.al.sp.gov.br - está licenciado com uma Licença Creative Commons - Atribuição 4.0 Internacional." It has no non-commercial or share-alike term. Credit: Assembleia Legislativa do Estado de São Paulo.
- German country reports Chile 1971, Costa Rica 1974 and Ecuador 1978: page 2 of each, read on the scan, says "Nachdruck - auch auszugsweise - nur mit Quellenangabe gestattet" (reprint, also in part, only with the source named). No voucher copy is asked for.

## Not used
- argentina.gob.ar Resolutions 98/1999, 139/1999 and 9/2001: about fares, but no amounts in the text. Resolution 252/1999 was not read (the page reader hit its limit).
- Brazilian federal decrees 50.486 (1961) and 51.813 (1963): rules and discounts, no prices.
- German reports Honduras 1966 and Argentina 1969: no railway pay or fares found by the page reader.

## Gaps
- Nothing here for Argentina, Peru, Bolivia, Colombia, Mexico, Uruguay, Paraguay, Venezuela, Cuba or Central America beyond Costa Rica, and nothing after 1974.

## Process note
- Browser calls were meant to go one at a time. In the first part of the work (all the São Paulo pages except the last, and the first pages of the three German reports) several were sent in one step. No site refused, and the later calls went singly.

## Check
- All 123 records were compared with their pages. No amount was changed and no record was removed. The changes are in batch-441-check.csv.
- Later decrees: 42.944 (January 1964) names and replaces 42.387. 44.185-A (December 1964) names and replaces 43.059 on the Sorocabana. 44.496 (February 1965) replaces the rates in force on the Sorocabana, Araraquara, Bragantina, São Paulo e Minas, Paulista and Mogiana. 44.975 (July 1965) sets new rates for seven railways, but its page shows no tables. 44.651 (March 1965) changes Campos do Jordão and 50.326 (September 1968) the Sorocabana suburban fares; these two were read only as entries in the archive's lists.
- Pages for the gazette dates and later decrees: https://www.al.sp.gov.br/legislacao/pesquisa?dtInicio=1963-08-20&dtFim=1965-07-31&palavraChave=329768&tamanho=50 (decrees of August 1963 to July 1965) and https://www.al.sp.gov.br/norma/90847 (decree 45.812).
- The suburban fares recorded here miss the February 1965 step, which is in leads-441.csv.

## After the check
- 123 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
