# Batch 227 - Ottoman Empire and Chile, about 1905 to 1928
## Sources used (page images read in the browser)
- German travel guide, Konstantinopel und das westliche Kleinasien, Baedeker, Leipzig 1905 (archive.org item konstantinopelu00baedgoog, an ordinary Google scan; the pages opened carry no "Original from" mark): passenger fares on the Anatolian, Smyrna-Aidin, French Smyrna, Mudania-Brussa and Adrianople-Constantinople lines.
- Railways of South America, Part III: Chile, US Department of Commerce, 1930 (archive.org item railwaysofsoutha03long, Boston Public Library): State Railways accounts 1923-1926, the Antuco railway 1918-1927, the Nitrate Railways, and the state inspectorate's pay scale. Batches 057 and 071 used other figures from this report; the State Railways years 1914 and 1927 were already in batch 071 and are not repeated.
## Choices
- Fares have no year: the guide is dated 1905 on its title page but does not date the fares. The summaries say so.
- Fractions of a piastre are given as decimals (35½ is 35.5) and the printed form is in the summary and quote.
- "Pi. Gold" and "Pi. G." are entered as gold piastres. The Budscha fare is printed "Pi. S.", which page 194 of the guide explains as silver piastres.
- Where the guide prints the class names once and then a list of prices, the class follows the printed order and the summary says so.
- Page 194 of the guide names the railways at Smyrna: the Ottoman Smyrna and Aidin Railway (Punta station) for Budscha, Ephesus and the Maeander valley, and the Smyrna-Kassaba-Bahn (Basma Chané station) for Magnesia, Bergama, Sart, Afiun Karahissar and Burnabad. Page 236 calls the second a French company. Soma and Menemen are stops on its routes to Bergama.
- The Smyrna to Sardes distance is blurred on the scan (124 or 121 km), so it is left out.
- Adrianople to Constantinople: three fares are printed without class names. Only the dearest is a record; the other two are in its summary.
- Country quote for the fares comes from the guide's introduction (Türkei).
- The Chile pay scale is for the state office that inspects railways, set by the decree-law of March 13, 1925. It is not pay at a train company. Later changes to the scale were not looked for.
- Nitrate Railways years end June 30 and are written as printed (1924-25). Its accounts rows hold passengers only. Up and down freight are separate shipment rows; no total was worked out.
- One small additive change to tools/build.py: "piaster" and "pi. g" were added to the money marks, because the script did not know the German spelling.
## Totals checked
- State Railways 1923-1926: southern plus northern sections match the printed totals for passengers, freight tons, passenger money, freight money and (1925) baggage money.
- Antuco: receipts less expenses match the printed gain or loss every year except 1927 (printed loss 18,977, worked out 18,978). The report prints no expenses for 1918.
## Skipped or no use
- Actes de la concession des chemins de fer de la Turquie d'Europe (archive.org actesdelaconces00turkgoog): the scan is a 12-page agreement of 1872. The rules on fares are in an annex that is not in it.
- La Turquie économique (laturquieconom00carluoft): the part checked by text search (to about page 57) showed no railway prices; the rest was not read.
- Murray's handbook for Asia Minor, 1895 (archive.org Travel1895Murray): its fares are for ships.
- South American Handbook: the copies found on archive.org are from 1932 and later or lending copies, so none was opened.
- memoriachilena.gob.cl report files and HathiTrust: not opened.
## Gaps
- No freight rates were found for either country in this batch. The 1930 report says the private Chilean lines had no uniform freight rates and gives no price list on the pages found. No Chile fares were found beyond those in batch 057.

## After the check
- 106 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
