# Batch 440 - present-day passenger fares, 2026, from government fare orders

- 96 fares and 1 yearly account, from four countries: Argentina (36), Chile (7), Portugal (1), Japan (52). All pages were opened on 29 December 2026. This is fewer countries than hoped; see Gaps.
- Overlap: no earlier batch has these railways with these years and classes (build check, plus a text search for the railway names).

## Choices
- Argentina: Resolution 27/2026 has five monthly steps. City lines: May, July and September kept. Long distance and regional: May and September kept. The "per kilometer" rates are kept for September only. The page prints only "$", so the currency is "$ (as printed)". The May tables say "from publication"; the year comes from the signature page of each annex (7 and 14 May 2026). The exact publication day was seen only in a page summary, so it is not in the rows.
- Argentina: spelling of "Junín" follows the usual form; the accent is hard to see in the small picture.
- Chile: resolution 760, in force from 23:59:59 on 21 February 2026. A gazette decree published 7 December 2026 (seen only as a summary) cancels a later 33 peso rise. The fares between those dates were not traced.
- Portugal: the decree gives the price and start date, not how long one pass lasts, so per_unit is "other: pass".
- Japan: the figures are the highest fares the government allows, approved as applied for. The notices give a planned start date, and that is the year used. The fares really charged can be lower. Full-width digits in the notices are written as ordinary digits in the quotes. The distance bands are in the class field, because they are bands and not one trip length.
- "_words" is set on every row because names, years and classes are English versions of foreign text. The data file checks each amount against its own quote and translation instead.
- Wakayama Electric Railway account: only the 2024 "actual" column was used. The 2026 to 2028 columns are forecasts. Check: 571,258 less 316,314 is 254,944, as printed.

## Reuse terms (read as page summaries, 29 December 2026)
- argentina.gob.ar: Creative Commons Attribution 4.0.
- Japan: the transport ministry and its Kinki and Shikoku bureaus use the Public Data License 1.0 with credit to the source. The Kyushu bureau's own terms page was not found; its notice is a ministry document. For a checker to confirm (Kumagawa rows).
- Chile and Portugal: the gazette documents opened show no reuse ban. No separate terms page of either gazette was found or read. For a checker to confirm.

## Not used
- Indian Railways "Trains at a Glance 2025" fare tables: the site's copyright policy could not be read, so no row was made. India's press office allows free reuse, but its two notices give only the rises, not fares.
- MAV (Hungary), LRTA (Philippines): terms not settled; no row made.
- admin.ch (Switzerland): not opened, terms not checked.
- boe.es (Spain): the 2025 decree gives percentage discounts, not prices. www.boe.es and zakon.rada.gov.ua could not be fetched (their access rules did not load), so the December 2025 Spanish decree and the Ukrainian order were not read. Two other gazette documents came from the address boe.es, which answered normally.
- Bavarian gazette 2025 no. 549: gives a 20 euro discount but not the price of the Deutschlandticket.
- Estonian gazette page opened: a register rule with no prices.
- Tarumi Railway and Toyohashi Railway (Japan): only applications, not approvals.
- News reports of fares in Tanzania, Egypt, Brazil, Vietnam, South Korea: not used, official pages were looked for instead.

## Gaps
- No rows for Africa, South or Southeast Asia, Central Asia or most of Europe.

## Process note
- Browser calls were meant to go one at a time. In several steps two to five were sent together (Japan, Chile, Portugal and Argentina pages). No site refused, and each page came back complete or was loaded again.
