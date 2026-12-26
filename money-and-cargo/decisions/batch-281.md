# Batch 281 - El Salvador, Honduras, Costa Rica, Panama and Haiti: fares, rates, pay and accounts

## Sources used (page images and PDF pages read in the browser)
- University of Costa Rica online statistical compendium, tables 11202 (Atlantic Railway), 11203 (Pacific Railway) and 11205 (railway pay). They are later compilations; each names the government reports and books it rests on.
- US Commerce Department travelers' guide to Latin America, revised edition 1922: two pages that batch 267 did not use.
- Panama Railroad annual report for the year ending June 30, 1914: Exhibit H, printed pages 43 to 45, which batch 241 left as a lead.

## Choices
- Money in the Atlantic table is marked "$" up to 1899 and colones from 1900, so the 1890s rows say "$ (as printed)".
- Thousands are printed with dots. They are written as plain numbers. Rows for 1927 to 1945 and all Pacific rows are in thousands of colones, as the headings say.
- The Atlantic table's passenger income for 1895 to 1897 is headed "thousands" but looks like full units, so it is left out. Freight income for 1962 (5,092) is far below 1961 (14,217) and is left out too.
- Atlantic rows for 1946 and 1947 are left out: tonnage falls while freight income rises more than tenfold.
- Pacific tonnage and passenger figures for the 1950s are left out: the 1956 to 1958 values repeat those of 1952 to 1954.
- The pay table gives total pay and staff numbers, not pay by job. The checker moved these seven rows from wages (WAGE-281-001 to 007) to costs (COST-281-009 to 015, kind "other: operating cost"), and the average per person is only in the summary. Docks, travel allowances, subsidies and the thirteenth month are left out by the source's note.
- Panama "rate per ton" is revenue divided by tons, checked by division for every row used. rate_kind is left empty because the page does not say published, paid or average. Row labels on printed page 45 are cut at the inner edge ("To" is lost), so quotes begin at the first readable word.
- The guide's rates carry no date, so the year is empty. Its excess baggage rate for El Salvador (90 cents per 100 pounds) names no railway and is left out.

## Checks and conflicts
- Income less costs equals the printed result on every accounts row used that prints all three.
- The Pacific table's column "fuel as percent of expenses" does not match its own numbers. It fits fuel divided by income instead, so it is not used.
- 1896 exports: bananas 52,335 and coffee and others 10,315 add to 62,650, but the table prints 62,701.
- Pacific Railway 1912: this table prints income 728 and costs 740 (thousand colones). Batch 241's report prints 747,147.26 and 631,751.07. The year is not repeated here.
- Atlantic passengers for 1912 and 1915 equal batch 241's Costa Rica Railway plus Northern Railway figures, so the "Atlantic Railway" covers both lines. Those years are not repeated.

## Skipped or refused
- Isthmian Canal Commission report 1905 on archive.org: its text search gives a client error, so the document was not opened.
- Refused in earlier batches and not opened: HathiTrust, FRASER, University of Wisconsin digital collections and the others listed in the brief. "Railways of Central America and the West Indies" (1925) was found only on HathiTrust and in library catalogs.
- Haiti receiver's report 1926-27, printed pages 74 to 76 read: it says cane rates were lower than in Porto Rico but prints no rate. No row made.
- Governor of the Panama Canal report 1919: its text search shows no railway pay by hour.

## Gaps
- No passenger fares found, and no pay by job.
- No rows for El Salvador, Honduras or Haiti.

## Licence of the Costa Rica tables (independent check, Dec 26, 2026)
- The tables' landing page and its footer print only "© 2025 Universidad de Costa Rica, Instituto de Investigaciones en Ciencias Económicas". No licence, no Creative Commons mark and no ban on reuse was found there or on the three tables. The page says the institutes decided to publish the database for researchers and students, for download as PDF and Excel.
- The university's main site has a legal notice (www.ucr.ac.cr/aviso-legal.html) that bars commercial use of "the website". It names only www.ucr.ac.cr, and the institute's pages do not link to it. The rows were kept on that basis. If the notice is read as covering the institute's site too, every row citing iice.ucr.ac.cr should come out.

## After the check
- 91 records kept, none removed. The university tables are kept: the institute site prints only a copyright line, and the university legal notice names only its main site. `tools/build.py` must not be rerun for this batch from the old data file.
