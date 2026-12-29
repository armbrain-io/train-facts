# Batch 422: railway freight rates, 1950-1999

77 records: 55 rates and 22 shipments. No fares, wages, costs or accounts.

Choices

- United States, income per ton-mile: the US Bureau of Transportation Statistics web table (two decimals) is used for 1970, 1975, 1985 and 1991-1999. The Statistical Abstract of 1995 (one decimal) fills 1987-1989. 1980 and 1990 are already in batch 013 and were not repeated.
- United States, income per ton originated: Statistical Abstract 1995 for 1980-1993 and 2000 for 1994-1998. The tables do not use the word "average" for these rows, so rate_kind is empty and the summary says it is income divided by tons.
- United States, cargo: tons and gross income for 1985, 1988 and 1992 from the 1995 volume. Tons are as printed; the page does not say which ton.
- Japan: the law of 8 December 1949, in force 1 January 1950 (read from its closing clause). Five of 11 goods classes at 50, 100, 200 and 500 km are entered.
- Britain 1950: four London-Birmingham charges quoted in the House of Commons as current. The speaker does not say whether they are published rates, so rate_kind is empty. The figures after the rise are not entered because they were still planned.
- Britain 1983: the answer is "at 1983 prices", which for 1983 is the money of the year. The 1966 line was inflated to 1983 prices and is left out.
- Britain 1968-1972: tons and freight income differ from the figures in batch 127 (Annual Abstract of Statistics). Both are kept and each summary says so. The yearbook total includes merchandise and post carried by passenger trains; without them it matches the answer for 1969-1971, is close for 1972 (183 against 184 million pounds) and still differs for 1968 (204 against 188). The answer uses tons, the yearbook tonnes.

Checks

- US income divided by ton-miles or tons gives the printed averages for 1994-1998.
- US 1990: both Statistical Abstracts print freight revenue as 24,471 million dollars. That does not fit the printed 19.3 dollars a ton on 1,425 million tons, which gives about 27,500. The income figure is not used here.
- Britain 1950: one sixth of each of the four charges matches the rises the speaker gives.
- The web page prints the bacon charge as "51s. l0d." with a letter l. It is read as 10d, which fits the rise of 8s 8d.
- The build tool did not know "mil. dol." as a money mark. A wrapper kept outside the repo added it; the shared tool was not changed.

Reuse terms and sites skipped

- senat.fr: a 1985 report has SNCF freight income and tonnage for 1979-1983. The site's terms ask that distribution be free of charge, so nothing from it is used. Batch 219 and others already cite senat.fr and may need a second look.
- temis.documentation.developpement-durable.gouv.fr: two documents were opened by the page fetcher and had no freight rates. No terms were found for it; the ministry's related SIDE portal asks for the author's agreement, so it was left alone.
- bnsp.insee.fr: official statistics there may be reused, also commercially. No freight income per tonne-km was found in the parts read.
- stb.gov, FRASER, HathiTrust and the other barred sites were not opened.

Gaps

- France: no freight rate found that may be used.
- East Germany: not researched for lack of budget.
- Japan 1980s-1990s: not researched. Japan 1951-1959: see the leads file.
- Britain 1984-1999: written answers of 1992 and 1993 opened by the page fetcher only point to printed statistics.
- United States 1981-1984 and 1986: not in the tables read.

## Reuse terms found while checking batch 422
- senat.fr/mentions-legales.html (read on the page, 28 December 2026): parliamentary papers have no copyright, but reproduction is free only if distribution is free of charge, unaltered and credited. The 70 rows of batch 219 that cite senat.fr stay (no ban) and are listed in `reuse-terms.csv`. New work does not use senat.fr.

## After the check
- 77 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
