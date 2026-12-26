# Batch 261 decisions: Finland and Denmark, passenger fares and railway pay

All pages used were read as page images on December 26, 2026.

## Sources used

- Travel guide to Russia, title page dated 1914 (archive.org, item russiawithtehera00baed): Finland section, printed pages 201, 202, 207, 218, 221, 232 and 240.
- Travel guide to Norway, Sweden and Denmark, eighth edition, title page dated 1903 (archive.org, item norwayswedendenm00karl): printed pages 433, 435, 441, 443, 446 and 449.
- The same guide, ninth edition, title page dated 1909 (archive.org, item 02145706.5485.emory.edu): title page and printed page 421.

All three title pages (1903, 1909, 1914) were opened by the checker and print those years.

## Choices

- There are no pay rows. Every railway pay source found was closed, timed out or about another country. Batch 148 still holds the only Danish railway pay (1893).
- The guides do not date their prices, so year is empty on every row. Each summary gives the title page year.
- Finnish route fares are printed without class names. Page 202 says a first-class fare equals second and third added together. The three fares on each line fit that order: eight of the eleven routes match exactly, and Villmanstrand, Åbo by Karis and Vasa are 5 penni lower than the sum. The class field relies on this, and each summary says so.
- Finnish money: page 201 says the mark has 100 penni. Fares such as "15 m. 50" are written 15.50, with the printed form in the summary.
- Danish fares are printed without class names. They are called first, second and third of three fares, not first, second and third class. The guide says only for the Thisted to Langaa line that there is no first class.
- Danish amounts of a krone or more are written as decimals (2 kr. 80 is 2.80); smaller ones stay in ø. as printed.
- "_words" is set only on rows where the printed form (m./p. or kr./ø.) is split by a unit mark and the check cannot match the decimal.
- Railroad is empty, except where the page prints a line name (Coast Railway, Zealand Northern Railway).
- Distances with a printed half mile (Silkeborg, Hou) are left empty.
- Copenhagen to Helsingør is in both Danish guides. The 1909 rows say "1909 guide" in the class field so that the two sets stay apart.
- Station porter, cloak room, luggage ticket, beer and coffee prices are filed as everyday prices.
- Per_unit is left empty on fares, because the pages do not print a unit for a single trip.

## Left out

- St. Petersburg to Viborg fares: the trip starts in Russia.
- Copenhagen to Korsør: the third fare (3 kr. 35) looks odd beside the second (4 kr.). Not used; see leads.
- Two guide fares to Hamburg and Berlin: international trips.

## Total checks

- The tables have no totals. First-class Finnish fares were checked against second plus third (see above).

## Sites skipped

- finlex.fi: the page fetcher got a client error on the statute collection page for 1923, so the site was not used further. Another page of the site had already opened in the browser and showed only a title, without the law text.
- digi.econbiz.de: a bot check answered. Left alone.
- archive.org search address: one badly formed search query gave a client error. It was not repeated. Item pages opened normally.
- elov.dk: the Danish pay commission reports of 1954 give "page not found" (404).
- dst.dk and explorer.dst.dk (Statistics Denmark): connection timed out each time.
- otos.stat.fi and tidsskrift.dk: files download instead of opening, as earlier batches found.
- doria.fi, folketingstidende.dk, ui.production.heritage.cvt.dk: refused earlier, not opened.
- Runeberg, Finnish state calendars of 1888 and 1913: the railway pages list posts and names but no pay.

## Gaps

- No Finnish railway pay by job, and no Danish railway pay after 1893.
- No dated fares, and nothing for 1855 to 1900 or after 1914.

## After the check
- 83 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
