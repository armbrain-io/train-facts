# Batch 677 - France, 2000 to 2025: rail traffic, revenue, average revenue and costs

Checked 2 January 2027.

- Licence: the legal notice of the French transport ministry's statistics service (https://www.statistiques.developpement-durable.gouv.fr/mentions-legales) says its publications and data are free to download "sous licence ouverte telle que décrite dans le décret n°2017-638", and may be reused commercially unless otherwise stated. It asks reusers to name the source and its update date. The page does not use the word Etalab. No separate licence line was looked for on every page of the two reports.
- Sources used: "Les transports en 2009 (tome 1)", June 2010 (PDF pages 36, 52, 71 and 90), and "Bilan annuel des transports en 2024", November 2025 (PDF pages 87 and 169). All figures were read on the page image.
- Batches 029, 078, 401 and 439 already hold French rows for these years; the build found no repeats.
- All money is in euros at the prices of its own year. Percent changes appear only in summaries. Index charts and curves without printed values were not turned into numbers.

Totals:
- Freight by journey (Figure M3.1): the parts match the total for 2000. For 2007, 2008 and 2009 the parts add to 42.7, 40.7 and 32.2 against printed totals of 42.6, 40.6 and 32.1. Printed figures kept.
- Passenger-kilometres 2009 (Figure V3.1) and 2024 (Figure F3-1): parts match the totals.
- Revenue 2009 (Figure S5.3): parts match 8,356. Traffic parts add to 83.2 against a printed 83.3. Dividing revenue by traffic gives every printed average.
- SNCF accounts 2008 and 2009 (Figure S5.2): output, value added, operating surplus and net result all add up.
- SNCF passenger traffic for 2009 is 86.0 billion passenger-kilometres in Figure V3.1 and 83.3 in Figure S5.3. V3.1 is seasonally adjusted and includes ID-TGV trains; S5.3 leaves ID-TGV out of long-distance trains. Both kept.

Left out:
- Figure B2.3-2 of the 2024 report (SNCF passengers): one of its footnotes was not read, and its parts add to 107 against a printed 108.
- Average yearly pay on PDF page 71 of the 2009 report: it covers all transport, and the start of the sentence was not read.

Gaps: fewer rows than the 80 asked for, because research stopped at its limit. Not found or not read: passenger numbers (as opposed to passenger-kilometres), freight by kind of goods as printed numbers, rail staff numbers and pay by job, and the years 2001 to 2006 and 2010 to 2023. The long series are in Excel files that the reading tool could not open; they are in leads-677.csv.

Sites: statistiques.developpement-durable.gouv.fr without "www" could not be fetched (its robots file did not load), so the 2025 report there was skipped.

## After the check
- 48 records kept, none removed or changed. The 2024 report adds its own line on PDF page 219 ("Reproduction partielle autorisée sous réserve de la mention de la source et de l'auteur"); the 7 rows it covers (SHIP-677-029 to 034, ACCT-677-003) use a few figures with the source named. `tools/build.py` must not be rerun for this batch from the old data file.
