# Batch 440 - present-day passenger fares, 2026, from government fare orders

- 96 fares and 1 yearly account, from four countries: Argentina (36), Chile (7), Portugal (1), Japan (52). All pages were opened on 29 December 2026. This is fewer countries than hoped; see Gaps.
- Overlap: no earlier batch has these railways with these years and classes (build check, plus a text search for the railway names).

## Choices
- Argentina: Resolution 27/2026 has five monthly steps. City lines: May, July and September kept. Long distance and regional: May and September kept. The "per kilometer" rates are kept for September only. The page prints only "$", so the currency is "$ (as printed)". The May tables say "from publication"; the year comes from the signature page of each annex (7 and 14 May 2026). The order page prints the publication day, 18 May 2026 (added to the summaries by the checker).
- Argentina: spelling of "Junín" follows the usual form; the accent is hard to see in the small picture.
- Chile: resolution 760, in force from 23:59:59 on 21 February 2026. A gazette decree published 7 December 2026 cancels a later rise in adult fares (https://www.diariooficial.interior.gob.cl/publicaciones/2026/12/07/44618/01/2913578.pdf#page=2). The fares between those dates were not traced.
- Portugal: the decree gives the price and start date, not how long one pass lasts, so per_unit is "other: pass".
- Japan: the figures are the highest fares the government allows, approved as applied for. The notices give a planned start date, and that is the year used. The fares really charged can be lower. Full-width digits in the notices are written as ordinary digits in the quotes. The distance bands are in the class field, because they are bands and not one trip length.
- "_words" is set on every row because names, years and classes are English versions of foreign text. The data file checks each amount against its own quote and translation instead.
- Wakayama Electric Railway account: only the 2024 "actual" column was used. The 2026 to 2028 columns are forecasts. Check: 571,258 less 316,314 is 254,944, as printed.

## Reuse terms (read in the browser by the checker, 29 December 2026)
- argentina.gob.ar: "El Administrador licencia todos sus contenidos bajo la licencia Creative Commons Atribución 4.0 Internacional ... excepto cuando se declare lo contrario." (https://www.argentina.gob.ar/terminos-y-condiciones)
- Chile gazette: "La reutilización del Diario Oficial está abierta a todos". Conditions: the content is not altered, its sense is not distorted, the Diario Oficial is named clearly as the source, and its date is given. The summaries now give name and date. (https://www.diariooficial.interior.gob.cl/condiciones/)
- Portugal gazette: "O acesso universal e gratuito compreende a possibilidade de impressão, arquivo, pesquisa e livre acesso ao conteúdo dos atos publicados". No reuse ban and no open licence on that page; the footer says "TODOS OS DIREITOS RESERVADOS". Kept. (https://diariodarepublica.pt/dr/geral/avisos-legais)
- Japan: the transport ministry (https://www.mlit.go.jp/link.html) and its Kinki (/kinki/annai/hp_riyoukijyun.html), Shikoku (/shikoku/annai/link_chosaku.html) and Kyushu (/kyushu/link.html) bureaus on wwwtb.mlit.go.jp allow use under 公共データ利用規約（第1.0版）, the Public Data License 1.0. The source must be named, and edited content must be marked as edited.

## Check notes
- Every fare and the yearly account were compared with the cited pages: no wrong amount, class, place or date. Changes are in batch-440-check.csv.
- Argentina: Article 6 of Resolution 27/2026 lets the operator charge up to 75 percent less or more than the reference fares (long distance and regional). The register lists one later order that changes it, Resolution 40/2026 (a 55 percent discount for some riders, seen as a page summary). A search found no later train fare table; one may exist.
- The Japanese notices do not print the word Japan; the country quotes are company addresses.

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

## After the check
- 97 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
