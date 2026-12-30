# Index of the railroad news records

Built Dec 22, 2026 01:00 AM CST from 1516 of 1927 records in batch-NN.csv. Made only from those records; no new web reading.

- people.csv, companies.csv, places.csv: each name with other spellings, record count, record ids, why notable, checked status
- classification.csv: per record themes, tone, era, region, game link, game idea, storyline
- notable.md: what recurs
- problems.csv: possible duplicates, contradictions and naming clashes for the checker
- locations.csv: one row per news record, in batch order, with coordinates when the record already gives them or when the place names one town that matches a single GeoNames city

`locations.csv` is made by `tools/place_stories.py`. A row stays empty when the text names a route, a region, a river or a line, or when more than one GeoNames town fits. GeoNames (https://www.geonames.org/) is used under Creative Commons Attribution 4.0 (https://creativecommons.org/licenses/by/4.0/).

"checked" means the record's batch is marked done in progress/. Themes, tones, game ideas and the "why notable" lines are Claude's reading of the records, not sourced facts.
