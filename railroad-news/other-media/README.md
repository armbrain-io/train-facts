# Railroad news in other media

Dated railroad events as preserved in newsreels, film, television, radio, letters, telegrams and magazines.
**Status: unchecked.** A second pass trimmed claims the saved quotes did not support (`other-media-check.csv`) but did not reopen the sources; the two `OM-morefiles` rows have had no pass. Started 2026-12-22 (UTC).

| File | Holds |
|---|---|
| `other-media.csv` | One row per event: the news fields plus `media_type`, `creator`, `rights_status`, `media_title`, `item_link` |
| `other-media-facts.csv` | One row per sourced fact, with its page and a short quote |
| `files/manifest.csv` | Files whose own page says public domain or CC BY / CC BY-SA, with direct links |
| `files/CREDITS.md` | Credit line and licence wording for each file |
| `files/download.py` | Downloads the manifest's files |
| `other-media-check.csv` | What the second pass changed and why |

## Getting the files
The research environment could not reach the archive sites to download, so the files are **links only** here.
On your own machine: `python3 railroad-news/other-media/files/download.py other-media-files`
It fetches every listed file, including one of about 500 MB. It has not been run against the live sites yet.

## Before using a file in the game
- `rights_status` on a record is about the media item. Treat `unclear` and `in copyright` as link only.
- `license_as_worded` can limit a public-domain claim to one country (often the United States).
- `OK, SHARE-ALIKE` (CC BY-SA) needs credit, and adapted versions keep the same licence.
- Left out of the manifest until US status is checked: the 1938 Trans-Iranian Railway newsreel, the 1894 Glonn opening picture and the 1906/1908 Simplon timetable.

## To continue (same quality rules as `../README.md`)
Ids are `OM-<source group>-NNN`. Open every page cited; no opened page, no record. Sources not yet used:
- Wikimedia Commons categories: Videos of rail transport in the Netherlands; Polygoonjournaal in <year>; Opening ceremonies of railway lines; Train timetables in the United States; Rail transport posters
- Library of Congress: early railroad films; Abraham Lincoln Papers (railroad telegrams and letters)
- University of Nebraska, "Railroads and the Making of Modern America": Samuel Reed letters, 1888 Burlington strike letters
- INA mediaclip (Channel Tunnel, Eurostar, TGV collections); nzhistory.govt.nz "Railways" pages; NFSA "Trains" pages
- Not covered yet: most radio, Asia, Africa, Latin America, employee magazines
- Refused or bot-checked (left alone): RTE, CBC, Learning on Screen, NZETC, parts of loc.gov, themorgan.org
