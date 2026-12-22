# Method (every batch follows this; read spec.md first)

## Files and formats
All CSV, UTF-8, written with Python's csv module (quoting matters). Headers exactly:

- batch-NN.csv: id,station,town,country,latitude,longitude,railroad,architect,opened,rebuilt,closed,status_today,use_today,main_industries,shipped_in,shipped_out,exterior_materials,exterior_colors,interior_features,local_customs,summary
- batch-NN-facts.csv: id,field,value,unit,year,source_link,source_type,exact_quote,english_translation
- batch-NN-photos.csv: photo_id,id,view,era,year_taken,description,page_link,image_link,license,rights_holder,credit_line,use_status,color
- batch-NN-build-notes.csv: id,era,footprint_and_size,floors,roof_shape,towers_or_canopies,window_and_door_layout,interior_layout,materials,colors,signs_and_fittings,photo_ids_seen,confidence
- batch-NN-check.csv: id,field,old value,new value,reason
- leads-NN.csv: link,place,what_it_may_hold,why_it_matters

IDs: station BNN-SMM (B01-S01). Photo BNN-SMM-PKK (B01-S01-P01).
Several values in one cell: separate with "; " and put dates in brackets, e.g. "cloth milling (1800s-1960s); limestone quarrying (1850s-)".
Dates: YYYY or YYYY-MM-DD. Present-day facts carry "(checked 2026-12-21)" with the real date of the check.
view: exterior, interior, platform, town. era: before 1900, 1900-1945, 1946-1979, 1980 to today.
status_today: one of open, reused, abandoned, demolished, then "(checked YYYY-MM-DD)"; details go in use_today. Check dates are Central time dates (TZ=America/Chicago date). use_status: OK / OK, SHARE-ALIKE / DO NOT USE. color: yes / no.
source_type: heritage register, listing mirror, government report, museum or archive, local history society, rail operator, rail infrastructure owner, community rail partnership, architect website, council, tourism site, newspaper, old book, enthusiast site, photo caption, colour photograph, Wikipedia.

## Facts
- Every filled cell in batch-NN.csv except id and summary needs at least one row in facts, including station, town, country, latitude and longitude. A cell with several items needs a row per item.
- exact_quote is copied from the opened page, under 40 words. english_translation stays empty for English quotes.
- Colour from a photo: value says what colour, year is the year taken, source_link is the photo page, source_type "colour photograph", exact_quote is the page's title or caption. Black and white or hand-tinted pictures are never colour evidence.
- Sources that disagree: keep a fact row for each and say so in the summary.
- Industries, goods in and out, and local customs are about the town or station and need their own sources. Leave empty when no opened page says it. Never infer goods from an industry.
- summary: two plain sentences, only from facts in the file.

## Searching
1. Official register entry first (England: historicengland.org.uk list entry; other countries: national or state register).
2. Then local history societies, industrial archaeology journals, museums, county history, council and rail operator pages. Wikipedia last and only for what nothing else gives.
3. Coordinates: Geograph subject location (convert to decimal degrees) or britishlistedbuildings.co.uk (source_type "listing mirror").
4. Photos: Geograph (geograph.org.uk; many 1950s-60s station photos, CC BY-SA 2.0), Wikimedia Commons, museum and archive catalogues. Search each station name plus "waiting room", "ticket hall" or "booking hall", "train shed", "refreshment room", "signal box", and each era.
5. Read text pages with WebFetch and ask it to copy sentences word for word in quotation marks. If the answer reads like a summary, open the page in the browser and use the snapshot's find option.
6. Addresses come from search results or links on opened pages. Do not invent them.

## Confirming a photo
- Open the photo's own page in the browser, then screenshot just the image element (jpeg). Never use save=true and never download an image file.
- Read the licence, author and date taken from that page, word for word. No licence shown = "not stated" and DO NOT USE. image_link stays empty if the page does not give one.
- Check the station name and that the view label matches what is in the picture. A goods yard, bridge or nearby house is not an exterior of the station building.
- If the date taken is unknown, leave year_taken empty and pick the era only when the page supports it; otherwise skip the photo.
- Up to 3 exteriors and 3 interiors per era. Include an OK or SHARE-ALIKE photo whenever one exists.
- No interior found: add "searched, none found: <id>" to decisions.md.

## Build notes
One row per station per era that has evidence. Own words, plain facts, from several photos plus text where possible. footprint_and_size only if a source gives a figure. Leave a cell empty when not seen. confidence: high = text source plus photos agree; medium = several photos or one good text; low = one photo.

## Traps and blocks
- loc.gov (Library of Congress, including HABS/HAER): its search and item pages show a human check that could not be passed, even by hand. Skip it. No copies or mirrors of its pages. Never call solve_captcha.
- Command-line downloads (curl, wget) to archive sites are refused by network settings. Use web search, web fetch and the browser.
- A register entry's history and details can name different people (architect, engineer, builder). Keep each with its role.
- Similar names are different places (Tetbury is not Tetbury Road). Check the name and line.
- britishlistedbuildings and similar sites copy Historic England text; cite the official entry for anything but coordinates.
- ONE BROWSER USER AT A TIME inside a run. In the pilot, helpers launched by the same session all got the same window and overwrote each other's pages. Parallel helpers may search and web fetch only; a single helper (or you) does all browser work. Still check the page address before recording from any view.
- Web fetch gives short quotes only (ask for pieces under 120 characters) and can serve an old stored copy. Confirm quotes on the live page (browser snapshot with find) before relying on them. Two pages it returned in the pilot were gone (error 410).
- Geograph: fetch a few pages at a time (it rate-limits bursts). Its "cluster" list pages opened in the browser find station photos quickly.
- Wikimedia Commons: web fetch often fails; read file pages in the browser. The page's date field can be the scan date, so check the title and description.
- steampicturelibrary.com has good GWR interiors (all DO NOT USE). It also sells AI-colourised versions: never colour evidence.
- Blocked or down in the pilot, skip: francisfrith.com, sremg.org.uk, visitokehampton.co.uk and nationaltransporttrust.org.uk (human checks), bbc.co.uk, insidermedia.com and genuki.org.uk (refused), photos.gdsit.co.uk (robots rules). Open small sites slowly.
- Gap to expect: photos before 1946 are scarce on Geograph and Commons. Try museum, county archive and postcard collections for each station.

## Mistakes the pilot check found (do not repeat)
The check changed about a quarter of the pilot's facts. Get these right the first time:
1. The quote itself must contain the number, date or material it supports. Never add a full stop to a cut sentence.
2. Read the whole page before recording a disagreement or moving on: one "disagreement" was false, and useful facts on cited pages were missed.
3. Date a "today" use by what the source shows, e.g. "museum (2022)", not by the day you read it.
4. Demand for goods is not goods shipped.
5. Give each colour a part of the building and the photo's year. Take no colours or materials from black and white, dark or AI-coloured pictures.
6. page_link is the picture's own page wherever one exists, not a gallery.
7. A signal box seen from outside is view "town", not "exterior".
8. Use one licence wording for all Geograph photos, copied from the page, the same as in batch-01-photos.csv.
9. When sources disagree on a date, put both in the cell; every claim in the summary needs a fact row.
The checker: change the batch files directly, log each change in batch-NN-check.csv, and drop anything you cannot reopen.

## More traps (batches 2 to 6)
- Web fetch is limited to about 400 calls an hour, shared by every helper. Run at most two text helpers at once.
- Copy quotes from the live page where you can. A quote must contain the year, figure or country claimed. Old field visits do not prove today's status.
- Compare a page's table with its text; they can differ.
- Do not rely on these as sole sources (human check, refused or not loading): disused-stations.org.uk (subbrit station pages redirect there), mainlymuseums.com, mkheritage.org.uk, livingarchive.org.uk, bluebell-railway.com, ribaj.com, railwaygazette.com, railscot.co.uk in the browser, paperspast.natlib.govt.nz, ianvisits.co.uk.
- kentrail.org.uk is now kentrail.uk; scrca.foscl.org.uk is now scrca.aire2eden.uk; use www.visionofbritain.org.uk.
- Photo catalogue titles can name the wrong station (Britain from Above EPW039652 is Ventnor West). Many Historic England photo pages show "Image not available".

## Run rules
- Batches run from the setup thread (scheduled runs cannot see the folder). Order per batch: (1) a text helper, no browser, writes work/batch-NN/T-stations.csv, T-facts.csv, T-leads.csv, T-decisions.md; (2) a photo helper with the browser writes P-photos.csv, P-build-notes.csv, P-decisions.md; (3) tools/batch.py merge NN, delete the part CSVs; (4) a fresh checker with the browser; (5) tools/batch.py check NN, then progress NN done kept removed. Only one browser helper at a time; text helpers for later batches run alongside it. Stop if a STOP file exists in this folder.
- Up to 40 stations. Finish and save each station before starting the next, so a partly done batch is still usable. Never pad. If usage is running short, stop adding stations and send what is saved to the check.
- Helpers write to work/batch-NN/ (one file set per helper); merge into the batch files, then delete the part CSVs before the check. Keep their decisions notes.
Claim as in spec.md run notes. Keep your progress.csv row's time fresh at least hourly. After research, a fresh helper that did no research runs the full check in spec.md and writes batch-NN-check.csv; only then set done.
