# Batch 295 decisions: Portugal and Hungary, passenger fares (guides of 1911 and 1913)

All numbers were read on zoomed page images on December 26, 2026.

## Sources used

- Spain and Portugal, Handbook for Travellers, fourth edition, 1913 (archive.org item spainportugalhan00karl, listed there as not in copyright): title page (n8), abbreviations (n11), Portugal section n676 to n764.
- Austria-Hungary guide, 1911 edition (archive.org item austriahungarywi00karl): zone tariff of the Hungarian railways (n691) and its notes (n692). Batch 093 took local zone 1 and zones I, VI, XII and XVI; this batch adds local zones 2 and 3 and zones III, VIII and XIV.

## Choices

- Neither guide dates its fares, so year is empty. The edition year is in source_type and in the summaries.
- Portuguese lines print three fares without naming the classes, so class is "first/second/third of the three fares printed", as in batch 093.
- Money: the 1913 guide prints "rs." and explains "rs. = reïs". It says (n677) that a decree of May 22, 1911 was to replace the milreïs with the escudo at a date not yet fixed, so all amounts are still reïs.
- Station names are kept in the old spelling of the guide (Cintra, Cascaes, Villa Viçosa, Vizeu).
- Trips on the south lines (Evora, Villa Viçosa, Beja, Faro, Villa Real) start at Barreiro across the Tagus. The guide does not say whether the steamer is in the fare.
- Distance is given only where the guide prints it for that place. The Faro distance comes from the next page.
- "_words" is set only on rows whose distance is printed with ½, and on Hungarian rows printed as "—.80" (0.80 crowns).
- Fares left out because a digit is broken in the print: third fare Lisbon to Evora, third fare Lisbon to Villa Real, third fare Lisbon to Mafra.
- Worn but readable digits: 3880 (Lisbon to Villa Viçosa; machine text reads 3830, the image shows 8), 200 (Pinhal Novo to Setubal), 1730 (Lisbon to Caldas da Rainha).
- Setil to Vendas Novas: the third fare is clearly printed 570, which is low beside the other two (1420, 1110). Kept as printed.
- Hungarian zones left out on purpose: II, IV, V, VII, IX, X, XI, XIII, XV, and the express fares of zones I and VI. They follow the same pattern and can be read from the same page.

## Sites skipped or not used

- ojs.bibl.u-szeged.hu article on railwaymen about 1900: the file downloads instead of opening in the browser, so the pay table (printed p. 47) could not be read on the page.
- cp.pt staff magazines 339 (1957) and 473 (1968): the page fetcher found no pay by job and no ticket prices; not opened further.
- HathiTrust, core.ac.uk, e-rara.ch, restitutio.bcub.ro, the "Rumania in 1900" copy and real.mtak.hu: not opened, as instructed. No other site refused access. The fetch service hit its own limit on archive.org twice; a later try worked.

## Gaps

- No railway pay by job, and nothing new for Greece or Romania. Nothing after 1913. Leads are in leads-295.csv.

## After the check
- 94 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
