# Batch 608: Uganda Railway fares, rates and everyday prices, British East Africa
- One source: Handbook of British East Africa, 1912 (archive.org item handbookofbritis0000hfwa). Its details page shows no rights or licence line, no HathiTrust name and no "Original from"; the archive.org record gives the publication date as 1912 and the contributor as Internet Archive. No earlier batch used it. Every figure was read on the page image.
- The fares and prices are undated, so year is empty. The running head of each page reads "HANDBOOK OF BRITISH EAST AFRICA, 1912". The title page (scan n14), opened in the check, prints "THIRD IMPRESSION", "1912" and "(Reprinted 1913)", so this copy is the 1913 reprint of the 1912 book. The game note's decade rests on the 1912 edition.
- Money is Indian rupees of 100 cents. Page 192 prints the rupee as worth 1s. 4d. Prices printed in the cents column alone are kept as cents.
- Distances come from the station list on page 39. They fit the fares used (18 cents a mile first class single). That list prints Kiu at 237 miles, between 248 and 276, so Kiu was not used.
- The parcels table prints "300" miles twice and has no 200 line. Neither line was used.
- Page 45 also prints the Nairobi, Port Florence and Entebbe return fares in pounds, shillings and pence. They were not added as separate rows.
- Price ranges ("30 cents to 37", "from 50") were left out, as were fares to small stations between the ones used.
- rate_kind is "published" only for the "Rate list for luggage and parcels"; other rows leave it empty.
- Goods rates for ordinary freight were not found on the pages read (35, 36, 37, 39 to 43, 45, 46, 190 to 192); page 46 sends readers to the railway's own pamphlets for live stock.
- Gaps: West Africa, Nyasaland and the German and French colonies are not covered here; see leads-608.csv. No site refused.

## After the check
- 104 records kept, none removed; 1 game note wording fix. `tools/build.py` must not be rerun for this batch (converted-distance facts were fixed by hand).
