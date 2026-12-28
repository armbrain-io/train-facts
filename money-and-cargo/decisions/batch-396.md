# Batch 396: Vietnam, 1975 to 2024

- Result: 33 yearly rows in the accounts file (1975 to 1980, 1985 to 1991 and 2005 to 2024). They hold passengers and tons only. No rates, fares, wages, costs or shipments were found on usable pages, so those files hold only their headings. The batch is below its target of 80; nothing was added to pad it.
- Sources: four yearbooks of Vietnam's statistics office, open PDFs on seadelt.net (editions for 1980, 1992, 2014 and 2024). The site shows a copyright footer and no ban on reuse. It does not say who scanned the books. No Google or HathiTrust mark was seen on any page opened. All numbers were read on the page pictures.
- Statistical Yearbook 1977 (seadelt.net, ID 571): it has rail freight and passengers for 1960, 1965, 1975 and 1976, North and South apart. Its title page is stamped "Tài liệu tối mật" (top secret), and the method bars documents marked internal, so nothing from it was used. This is why the 1960s are missing.
- Statistical Yearbook 1968 (ID 259): the file holds only a picture of the cover.
- Railroad name: the yearbooks print only "railway", with no company, so the rows are named "Railway transport, Vietnam (statistics office totals)".
- 1980: the 1992 edition gives 3,509 thousand tons and 33.8 million passengers; the 1980 edition gives 3.7 million tons and 34.5 million. The later edition is in the row and the earlier figures are kept as conflicting facts.
- 2005 and 2006: tonnage is lower than in batch 123 (rows ACCT-123-021 and ACCT-123-022). Both are kept and the summaries say so.
- 1978 has no passenger figure: the table leaves out that year's line. 1975 passengers are not printed.
- 2014 and 2024 are marked preliminary. From 2023 the passenger count includes elevated city trains (footnote to table 328).
- Totals: the rail, road, water and sea columns were added up for 1975 to 1980 and 1985 to 1991. For 1975 the freight parts add to 49.0 against a printed 49.4 million tons; the road share printed on the same page (62.4 percent) points to a misprint in the road figure, not the rail one. Parts fall short of the printed total for freight in 1985 (5 thousand tons), 1990 (3) and 1991 (103), and by 0.2 to 0.5 million for passengers in 1980, 1985, 1990 and 1991. The 1992 tables head these columns "Of which", so they need not add up. The 2005 to 2024 tables were not added up in full.
- Extra facts: passenger-kilometres and ton-kilometres are kept as facts beside the rows where the cited page was opened by its exact link.
- vbpl.vn (government law database): the page fetcher got a client error on the one document tried (a 1997 price decision, which another search result describes as lorry freight rates). Not opened by any other route.
- News sites with 2023 company results (vnexpress.net, vneconomy.vn, baodauthau.vn and others) turned up in search. Their terms were not checked, so they were not opened. The statistics office's own site and the railway company's site were not opened either.
- Two large yearbook PDFs were sent to the page fetcher early on, to look for contents pages. No number was taken from it. A few browser calls at the start were sent together instead of one at a time.
- Independent check: every cited table was reopened and all figures matched. The front pages of all four books, and the colophons of the 1980, 1992 and 2024 books, show no copying ban and no secret or internal marking; the 2014 file has no colophon. Changes are in batch-396-check.csv.

## After the check
- 33 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
