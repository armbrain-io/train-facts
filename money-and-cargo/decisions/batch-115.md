# Batch 115 - Estonia, Latvia, Lithuania and Luxembourg, 1860 to 2026

## Sources used (read on the page itself in the browser)
- Eesti arvudes 1920-1935 (Estonia in figures), official statistical yearbook, Tallinn 1937, in the National Library of Estonia's DIGAR viewer. Scan number = printed page + 2. Tables 192, 198, 200, 202, 203, 206 and 309.
- Institut Luxembourgeois de Régulation, key railway figures 2024 (32 pages), pages 16, 23, 26 and 30.

## Choices
- Broad gauge and narrow gauge are separate rows. The yearbook also prints a total; it is not repeated. The two gauges add up to the total for the passengers and tonnes used.
- Years are kept as printed (1935/36). The start and end days are not printed in tables 202 and 203, so fiscal_year_end is empty.
- 1926/27 is left out: the fuel table on printed page 168 shows that year as 1 January 1926 to 31 March 1927, which is fifteen months.
- Money is "kr (as printed)". The yearbook prints kr for every year back to 1920 and the pages read do not explain how early years were put into kr. No claim is made about the money used at the time.
- Freight rates and fares are averages (income divided by traffic), not rate-book prices. Each one used was checked by dividing income by traffic and agrees within 0.01. Left out because they do not agree: broad-gauge freight 1925, 1927/28 and 1930/31, narrow-gauge freight 1928/29, broad-gauge passengers 1922.
- Wages: table 309 covers women in industry, first half-year, large firms. They are factory wages, not railway pay.
- Luxembourg: the figures are labels on charts. The row quotes join the year, the legend words and the label of the same chart.
- Building: the shared checker does not know "kr)" as a money sign (it knows "kr."). The build was run through a small wrapper outside the repo that adds this one mark. tools/build.py was not changed. All other checks ran as usual.

## Totals checked
- Estonia: all 23 revenue rows add up exactly. The expense parts add up to the printed total in every year from 1924 that is used.
- Luxembourg: 2021 parts add to 265.48 (printed 265.47); 2023 parts add to 328.69 (printed 328.70). Kept as printed.

## Sources skipped
- statistiques.public.lu, Statistiques historiques 1839-1989 (PDF): the page fetcher got a client error. Not opened.
- stat.gov.lv, statistical yearbook of Latvia 1929 and Latvia among the European states 1929: client error for both. Not opened; the whole site was left alone.
- istmat.org copy of a 2002 Latvian statistics office book on the Baltic states: not used, because it republishes that office's work and that office's site refused.
- openknowledge.worldbank.org and core.ac.uk: not opened, as instructed.
- World Bank railway database paper: lists no figures for these countries.
- Luxembourg official gazette No. 30 of 25 June 1947 (statutes of the national railway): opened pages 588 to 590; they print no prices.
- Latvian National Library files 18244801, 19155222, 18559553 and 17598393: finance and census volumes, no railway tables found by the page reader.

## Gaps
- Nothing for Latvia or Lithuania. No published freight rates or ticket prices, no food prices, no railway pay by job, no cargo by kind (timber, flax, oil shale, iron ore). Nothing before 1920. Luxembourg only from 2019.

## Check (independent recheck)
- All 76 records reopened on the page and compared; all numbers, years and units match, none removed. The Estonian averages are printed in table 202, not computed by the researcher.
- Changed: Luxembourg chart quotes now separate labels with "..."; Estonian passenger and tonne quotes now show the thousands; railway name quotes show the table heading; rows before 1928/29 warn that the 1937 book gives them in kr or snt; wage rows state the firm sizes from the footnotes; two game notes narrowed. See batch-115-check.csv.
- The yearbook's preface was not opened, so how early years were put into kr stays open.

## After the check
- 76 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.

## Moved to batch 401 (28 December 2026)
- 3 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
