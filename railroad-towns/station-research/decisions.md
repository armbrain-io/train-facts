# Decisions log (append only)

All times Central.

## Setup (Dec 21 2026)
- 60 batches in plan.csv, split by country or region with no overlap. Weighted to Britain, Ireland, the US and western Europe for archive quality; every inhabited continent is covered.
- A station on a border belongs to the batch of the country or state the building stands in today.
- Batch 1 (pilot) is England - South West: official list entries are readable and it has a mix of early, reused, lost and post-1960 stations.
- The pilot aims for about 10 stations, not 40, so the method is proven in depth first. Fewer is allowed by the spec.

## Blocked or unreachable sites
- Dec 21 2026: www.loc.gov (Library of Congress, including HABS/HAER) shows a "verify you are human" check. Not worked. Skip the site. Do not fetch its pages through copies, caches or mirrors.
- Dec 21 2026: command-line downloads (curl) to archive sites are not allowed by this session's network settings. Use web search, web fetch and the browser only.
- Dec 21 2026, 9:20 PM: retried www.loc.gov once because the owner asked in the main chat. The item page https://www.loc.gov/item/pa0065 still shows the "verify you are human" box. Not worked; loc.gov stays skipped.
- Dec 21 2026, 9:21-9:23 PM: retried loc.gov at the owner's request, starting at the home page. The home page loaded with no check, but the site's own search and item pages still showed the "verify you are human" box. One permitted attempt did not clear it, and the owner could not get past it by hand. Final: loc.gov is skipped for the whole job. Later runs do not retry it and never call solve_captcha.

## Batch 01 research (Dec 21 2026)
- 9 stations researched by three helpers (S01-S09). Their judgement calls and "searched, none found" notes are in work/batch-01/A-decisions.md, B-decisions.md and C-decisions.md.
- searched, none found (interiors, any era): B01-S03, B01-S07.
- Later runs let only one helper use the browser at a time (see method.md).

## Pilot result (Dec 21 2026)
- Batch 01 done: 9 stations kept, 0 removed. Independent check: 323 facts and 90 photos; 6 facts removed, 75 corrected or re-sourced, 22 added (339 now); 38 photo rows changed, none removed.
- Stations with exterior photos: 9. With interior photos: 7. Photos: 6 OK, 44 OK SHARE-ALIKE, 40 DO NOT USE.
- Sites with human checks or refusals are listed in method.md and are skipped.

## Run change (Dec 21 2026, 10:15 PM CT)
- The hourly batch routine's session could not see /mnt/project-files, so it started no batch. The batches now run from the setup thread, which has the folder. The hourly and 8 AM summary routines need another way to reach the folder.
- From batch 02: aim for about 12 stations per batch (the limit is 40), so each gets full depth and more batches finish. Text research for one batch may run while another batch is using the browser.

## Batch 02 done (Dec 21 2026, England - South East)
- 13 stations kept, 0 removed. Check: 349 facts and 89 photos; 17 facts removed, 26 added (358), 2 photos removed (87). Log in batch-02-check.csv.
- Verney Junction is marked abandoned on Wikipedia's word only.
