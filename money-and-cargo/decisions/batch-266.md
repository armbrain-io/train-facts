# Batch 266 - British, French and Portuguese Africa: fares and railway pay

## Sources used (page images read in the browser, all on archive.org)
- Nigeria handbook, catalogued 1919 (Smithsonian scan). Corrections pasted in at the front mention 1919, but the fare and luggage tables carry no date, so the year is empty.
- Colonial annual reports, Wellcome Collection scans: Sierra Leone 1934, Gold Coast 1931-32, Mauritius 1934.

## Choices
- Batch 059 already used part of the Nigeria handbook. Only stations, cargoes and charges it left out are here: ten fares, two freight rates, luggage charges, tea and bed linen, house servants.
- The handbook's contents page calls the appendix "Extracts from Nigerian Railway Tariff", and page 49 says the tariff is published, so rate_kind is "published".
- Money is printed as pounds, shillings and pence without saying whose pound, so the currency says "as printed". "1 0" in a table means 1 shilling 0 pence.
- Sierra Leone pay uses the average paid in 1934; the scale is in the summary. Batch 225 holds 1933 and 1938, so jobs can be compared.
- "Lighters-up" is left out because its printed average (1s 0d) is below the printed minimum (1s 3d).
- The report names the "Railway Department" on its telephone page, which is the page cited for the name.
- Gold Coast washermen (£1 5s.) are left out because no time unit is printed. The hours column is blank beside the railway rows, so hours are empty.
- Pay outside the railway is under costs as everyday price.

## Checks
- Fares were tested against the printed 3d. a mile. Minna, Zaria, Baro and Naraguta are each 3d lower than that; zoomed in, the digits are as recorded.
- Luggage by Boat Express is printed cheaper than by ordinary train for all six places. Kept as printed and said in the summaries, with the page's note that luggage above 22 cwt paid more on the boat train.

- Mauritius pay is in "Rs." The report (page 33) says a new paper rupee based on sterling replaced the Indian rupee by a law of March 1934, and the pay page does not say which rupee it means, so the currency is "as printed".
- The corrections pasted into the Nigeria handbook do not touch any page used here.

## Sites and sources skipped
- archive.org search address (advancedsearch.php): one call refused as too long, three gave a client error. Not used again; pages were found by web search.
- Admiralty Handbook of Kenya Colony (archive.org, 1920): its record says the scan is a Google Books file from Yale, and it has no text search. Pages not opened, because a HathiTrust copy could not be ruled out.
- HathiTrust and the other barred sites were not opened. No sign-in or CAPTCHA page came up.

## Gaps
- No fares found for Kenya, Mozambique, Angola, Morocco, Madagascar, Ivory Coast, Nyasaland or Mauritius, and no railway pay for Mauritius (its 1934 report gives none on the pages read).
- Searches for Castle Line guides, East African handbooks and Moroccan and Malagasy guides gave no readable fare table in the time allowed.

## After the check
- 96 records kept, none removed. Mauritius currency labels in batch 091 were also changed to "rupees (Rs., as printed)". `tools/build.py` must not be rerun for this batch from the old data file.
