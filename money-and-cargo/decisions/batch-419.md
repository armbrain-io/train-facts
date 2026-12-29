# Batch 419 - Argentina, 1937 to 1959

## What was used
- German Federal Statistical Office, country report Argentina 1958 (published August 1958, 57 PDF pages; PDF page and printed page are the same): rail traffic 1937 to June 1957 (page 40), prices 1938 to 1957 (page 45), town pay 1938 to 1956 (page 48), abbreviations (page 5).
- German Federal Statistical Office, country report Argentina 1964 (92 PDF pages; the PDF page is the printed page plus four): rail traffic 1957 to 1959 (printed page 60), Buenos Aires shop prices 1938 to 1959 (printed page 71).
- The 1958 report prints "Nachdruck - auch auszugsweise - nur mit Quellenangabe gestattet" (reprint, also in part, only with source credit), read on page 3. The 1964 report prints the same notice; the checker read it on the scan (PDF page 6, printed page 2).
- fcbap.ca, two pages: a typed copy of a business weekly's article of 30 December 1955 with later footnotes, and an article on how rail tons were counted, with tables taken from official statistics. The two pages carry no terms. The site's home page prints "Copyright © 2017-2026, fcbap." Its order page (sales.htm) sells files by e-mail "under the following conditions", with price lists headed "For personal use" and "For institutions and libraries"; it prints no copying ban, permission rule or non-commercial rule for the free web pages. Both are typed pages, not scans.

## Choices
- Money: the 1958 report explains "argent$" as the Argentine peso, "auch m$n" (also m$n), so those rows say Argentine pesos (m$n). The 1964 report prints only "Argentinische Pesos". The weekly prints only "pesos". None is a gold peso or sterling figure.
- Two ways of counting tons. The German tables show tons carried, where a load passed between railways counts again. Batch 111 rows for 1946 to 1956 look like tons sent out from stations: its 1950 figure, 32 849 thousand, matches the 32 848 600 sent out in the fcbap.ca article. So the 1948 to 1956 rows here are a different measure, not repeats.
- The table's 1938 goods tonnage belongs to the full year ending 30 June 1937 (footnotes a and b), so it is a 1937 row. The 1938 tonne-kilometers are for the full year ending 30 June.
- Split years are written as printed: 1940/41 (July to June) and 1944/5 (dates not printed). The table does not say whether 1948 to 1959 are calendar years.
- For passengers only passenger-kilometers are printed, so that unit is written in the field.
- Losses in 1947, 1954 and 1956 are printed as deficits without a minus sign and entered as negative.
- The pay bill for 1954 is an extra fact on the 1954 account row, because it is a total and not pay for a job.
- Shop coal and lamp oil are fuel rows, marked as household prices. Masons' pay is town pay, so it is an everyday price.
- JD is explained on page 5 of the 1958 report as yearly average. The 1964 report marks rows D, explained on its printed page 6 as an average; its bread prices for 1950 and 1954 to 1957 match the JD rows, so D is read as yearly average.

## Conflicts kept
- 1954 loss: 1 139 463 000 pesos in the footnote, 1 700 000 000 as quoted from the treasury minister.
- 1956 tonne-kilometers: 16 437 million (1958 report), 16 041 million (1964 report).
- 1950 tons carried: 38 736 thousand (German report), 38 648 011 (fcbap.ca). 1956: 37 816 thousand and 37 944 603.
- 1955 tons sent out: 28 711 570 here, 29 167 thousand in batch 111. 1956: 27 785 281 here, 28 464 thousand in batch 111.
- Bread was 0.32 pesos in October 1938 (1964 report) and 0.20 in September 1939 (1958 report). The 1958 report names it wheat bread. Both are kept.

## Left out
- Losses expected for 1955 and budgeted for 1956: estimates.
- The 30 tons of timber from Posadas and the load of oranges on fcbap.ca: worked examples, not dated shipments.
- Rice and lard for 1954 and 1955: the two reports differ slightly.
- 1960 rail figures: outside this batch.

## Gaps and sites
- No freight rates, passenger fares or railway pay by job were found for 1930 to 1959, and nothing for 1930 to 1936. Those files are empty.
- The journal article on four British railways (ojs.econ.uba.ar) was read through the page fetcher only. No reuse terms were seen, but the end of the file was not read, so it was not used.
- Railway Year Book 1932 rows are already in batch 238.
- A CIA reading room page on Argentine rail transport showed no document text in the page fetcher.
- The 1959 German report was not opened in the browser.
- No table with full monthly totals was used. The nine printed months of 1956 (April to December) add up to 29,393 thousand tons of the 37,816 thousand for the year, which leaves 8,423 thousand for January to March.
- Built with a small wrapper around tools/build.py that knows the peso sign, accepts losses printed without a minus sign, checks German and Spanish names against their English versions and adds the extra facts. Rerunning tools/build.py alone would drop those extras.

## After the check
- 86 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
- fcbap.ca: the cited pages print only a copyright line. The order page sells files with price lists headed "For personal use" and "For institutions and libraries"; read as covering the files for sale, not the free pages, so the rows stay.
