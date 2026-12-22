# Job spec (the owner's words, sent Mon Dec 21 2026, 9:13 PM CT - do not edit this section)

Run a large research job for a railroad history game. Work on your own until I say stop or it is January 8, 2027. Don't ask me questions: pick the sensible choice and log it in decisions.md.

GOAL
Build a checked dataset of real railroad towns, stations, and routes worldwide, from 1830 to today: what they looked like inside and out, what they lived on, and how both changed. Artists will use it to build original 3D stations. Accuracy beats volume. An empty field is fine. A guessed one is not.

SETUP
1. Save everything in the shared project folder, under railroad-towns/.
2. Write plan.csv: 60 batches split by country or region, no overlap. Weight toward places with good public archives, but cover every inhabited continent. Each station belongs to one batch only, and its record covers its whole history from 1830 to today.
3. Mix the stations: big and small, still open, reused, abandoned and demolished, plus some that opened after 1960.
4. Write progress.csv: batch, status (open, working, checking, done), last updated, records kept, records removed. Every run reads it first and claims a batch before starting. A batch with no update for 3 hours is open again.
5. Do batch 1 alone as a pilot, including its check. Fix any problem with the method, then go wide.

RUNNING
- After the pilot, work up to 5 batches at once.
- Set an hourly routine. Each run claims the next unfinished batch and takes it through research and checking. If 5 are already working, it exits quietly.
- If usage runs out, stop cleanly. The next hourly run after the reset carries on from progress.csv.

EACH BATCH: up to 40 records. Fewer is fine. Never pad.
batch-NN.csv, one row per station:
id, station, town, country, latitude, longitude, railroad, architect, opened, rebuilt, closed, status_today (open, reused, abandoned, demolished), use_today, main_industries (with dates), shipped_in (with dates), shipped_out (with dates), exterior_materials, exterior_colors (with dates), interior_features (with dates), local_customs, summary (two plain sentences)

batch-NN-facts.csv, one row for each fact, covering every filled field above except id and summary:
id, field, value, unit, year, source_link, source_type, exact_quote (under 40 words, original language), english_translation

batch-NN-photos.csv, one row per photo:
photo_id, id, view (exterior, interior, platform, town), era, year_taken, description, page_link, image_link, license (as worded on the page, or "not stated"), rights_holder, credit_line, use_status, color (yes or no)

batch-NN-build-notes.csv, one row per station per era, for the 3D artists:
id, era, footprint_and_size (only if a source gives it), floors, roof_shape, towers_or_canopies, window_and_door_layout, interior_layout, materials, colors, signs_and_fittings, photo_ids_seen, confidence (high, medium, low)

PHOTOS
- For every station, search for both exterior and interior photos: waiting room, ticket hall, train shed, restaurant, signal box.
- For each era (before 1900, 1900-1945, 1946-1979, 1980 to today), collect up to 3 exteriors and 3 interiors from different angles. Take what exists.
- Collect photos whatever their license, and set use_status on every one:
  OK = public domain, CC0 or CC BY
  OK, SHARE-ALIKE = CC BY-SA
  DO NOT USE = everything else, including non-commercial, no-derivatives, all rights reserved, and any photo with no clear license
- If in doubt, mark it DO NOT USE.
- For DO NOT USE photos, save the links and details only. Never download, copy, crop, trace or edit the image. Always include an OK photo as well if one exists.
- Write build notes in your own words, as plain facts about the building. Base them on several photos where possible, never on copying one photo's angle, lighting or composition.
- Open each photo and confirm it shows the right station and the right view.
- If no interior turns up, write "searched, none found" in decisions.md with the station id.

SOURCES
- Open every page you cite. No opened page, no record.
- Never guess a number, date or color. A black and white photo is not evidence of color. A color photo is evidence only for the year it was taken, and hand-tinted postcards don't count.
- Do not write peak, first, largest, fastest or only unless a source says it, and quote the words that do.
- Prefer original newspapers, government reports, museums, archives and old books. For recent decades, also use rail operators, transport agencies, heritage registers and local councils. Use Wikipedia only when nothing better exists, and mark it in source_type.
- If sources disagree, keep both facts and say so in the summary.
- Date everything about the present with the date you checked it.

CHECKING
Give each finished batch to a fresh helper that did not research it. It reopens every source and photo page, compares every number, date, quote, license and credit line, confirms use_status and the interior and exterior labels, checks the build notes against the photos, and looks for duplicates in all other batches. It fixes or removes whatever doesn't match and logs each change in batch-NN-check.csv: id, field, old value, new value, reason. A batch is done only after this check.

LEADS
Put promising sources you didn't have time for in leads-NN.csv: link, place, what it may hold, why it matters. When all 60 batches are done, remove duplicate leads, rank them, and turn the best into new batches from 61 up, with the same rules. Stop when 3 batches in a row each add fewer than 10 new records.

REPORTING
Post one summary a day at 8 AM Central: batches done, records kept, records removed, stations with exterior photos, stations with interior photos, photos by use_status, and anything odd. Post sooner only if the job is stuck. When it ends, merge everything into all-stations.csv, all-facts.csv, all-photos.csv and all-build-notes.csv, turn off the routine, and post the totals.

LIMITS
Use only public web pages. Don't use my email, calendar, files or contacts. Don't sign in, buy anything or send anything to anyone. If a site blocks you, skip it and log it.

# Run notes (added by the coordinator, not the owner's words)
- "My files" means the owner's personal files; this project's railroad-towns/ folder is where the work goes.
- A bot check or CAPTCHA counts as a block: leave it, skip the site, log it in decisions.md. Never ask the owner about it.
- View photos on their pages in the browser. Never save an image file to disk, and never save screenshots of DO NOT USE photos.
- The 3-in-a-row stop rule applies to the lead batches from 61 up. Batches 1-60 all run.
- Claiming a batch: after reading progress.csv, write claims/batch-NN.txt with a random token and set the row to working; wait 20 seconds, re-read both, and carry on only if your token is still there. Re-read progress.csv right before every write, change only your own row, and re-read after to confirm.
- Refresh your row's last updated time at least every hour while you work, so it isn't taken as abandoned.
- "5 at once" = rows with status working or checking and updated within the last 3 hours.
- Times in last updated are ISO 8601 with the Central offset.
- decisions.md is append-only; re-read just before appending.
- pilot-ok.txt is written only when batch 1 is done, checked, and the method fixes are written in method.md. Every later batch reads method.md first.
- Changed Dec 21, 11:18 PM CT, from the owner's rewritten prompt: added routes to the goal and the superlative rule under SOURCES.
- Routes (coordinator's choice, since the owner named no file): batch-NN-routes.csv with route_id, route, railroad, station_ids, towns, opened, closed, status_today. Every filled field has a facts row (id = route_id), checked like station facts. Same source rules. Batches finished before this change get routes and the superlative check added.
- Added by the owner in the research thread, Dec 21, 11:23 PM CT: "when you find photos, try to identify the locomotive, cars, location, etc. about it and put that in the research." Layout: the extra columns at the end of batch-NN-photos.csv (see method.md).
