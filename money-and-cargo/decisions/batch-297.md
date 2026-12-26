# Batch 297 - Libya, Suriname, Swaziland, Mauritania and Congo (Brazzaville), 1956 to 1975

96 records: 56 costs, 10 accounts, 30 shipments. These are the dataset's first rows for all five countries. No fares, freight rates or railway pay were found.

## Sources used

- Five country reports of the West German Federal Statistical Office: Libya 1968, Swaziland 1971, Mauritania 1971, Congo 1974, Suriname 1976. Page 2 of each was opened: it allows reprinting, in part too, if the source is named. Every page cited was read as a page image.
- Those pages also say that provisional and estimated figures are mostly not marked. Traffic rows repeat this in their summary.

## Choices

- Suriname has prices and pay only. The report prints no railway traffic table (page 19 lists only road and sea traffic). Its railway still needs a colonial report: see the leads file.
- Traffic printed as passenger-kilometers or tonne-kilometers is in shipments with that unit. Line length and freight tonnes are in accounts, with the money columns empty.
- Mauritania: the table gives 4.9 to 5.9 million net tonne-kilometers for 7.9 to 9.2 million tonnes on a 650 km line. That cannot be right (the unit is probably wrong), so the row was left out.
- Mauritania 1970 and Congo 1972 come from footnotes under the tables. The Mauritania 1970 tonnage (7,389,000) clashes with page 15 of the same report, where iron ore exports rise to 9.2 million tonnes; the row stays with a warning and the 1970s game note was removed.
- Swaziland 1965 covers April to December only.
- Libya: the 1965 prices are for December; 1963 is marked only as an average, with no month. Libyan yearly pay was put together by the West German embassy, not taken from official wage statistics.
- Prices are for certain months: Mbabane April (July in 1963), Nouakchott December (June in 1970), Brazzaville September, Paramaribo October.
- Pay by branch is not railway pay, so it sits in costs as an everyday price, with the branch named.
- Suriname prices are on page 22; the heading with the place and month is on page 21 and is quoted for the "kind" field.

## Sites and sources not used

- Baedeker's The Mediterranean (Gutenberg text): the page reader found no railway, fares or prices for Tripoli in the part it read.
- archive.org has no item for a Koloniaal Verslag of 1915 under the pattern used for 1855 and 1856.
- entreprises-coloniales.fr (Reunion railway): typed copies of old newspapers, not scans, so not opened.
- hal.univ-reunion.fr: timed out in batch 142; not tried again.
- No site refused access.

## Gaps

- Reunion still has no rows. Gabon, Botswana and the other missing countries were not reached.
- The build script does not know the Libyan and Suriname money words; a small wrapper outside the repo added them.

## After the check
- 96 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
