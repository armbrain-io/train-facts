# Batch 084 - Algeria, Tunisia and Morocco, 1862 to 1980

## Choices

- Main sources: a 1913 book on the Algerian railways (Les chemins de fer algériens) that copies the official French and Algerian railway statistics; a French book on Tunisia from 1896; three World Bank reports (Tunisian railways 1969, Algerian railway loan 1985, Moroccan highways 1969); and a US Bureau of Labor Statistics bulletin on Africa (1966).
- Where the scans come from: the 1913 book is a University of Toronto scan on archive.org. The Tunisia book is a scan by the Pierre et Marie Curie university library, on the Sorbonne's own site. The World Bank reports are on the Bank's own documents site; older covers say "restricted", but the Bank now publishes them. The labor bulletin is on FRASER (Federal Reserve Bank of St. Louis). No page used has a Google or HathiTrust mark.
- Money: francs for Algeria and Tunisia before 1914, Tunisian dinars and millimes for the 1960s, Algerian dinars for the 1970s. The labor bulletin prints US dollars, so those rows are in US dollars. No old or new franc question comes up in the years used.
- Company accounts to 1911: the "insuffisance" column is what the state paid to reach the guaranteed interest, not a profit or loss. It is in the summary and the net result is left empty. For companies on a contract formula the costs are the contract sum, not real spending (pages 229 and 230 of the book).
- State payments with a star in the book were not yet checked by the state. This is said in the summary.
- The tables of accounts print no money word, so the money is shown by a quote about the same network in the book's text.
- 1908 tariff table of the East Algerian line: only the new prices are rows. The old prices, with no date, are in the summaries. The new tariff was in force from 25 June 1908 (page 216).
- Grain and wine-cask prices over 200 km, and the Franco-Algerian fares, have no year in the book, so the year is empty. The same goes for the fares and rates in the 1896 book on Tunisia and for the Tunisian farm minimum wage.
- Tunisian railways 1962-67: the figures "as shown in the books" are used, not the World Bank's amended ones. The report warns that the books do not show the true earnings.
- Average income per ton-km and per passenger-km in Tunisia is after tax and called tentative by the report.
- Algeria 1970s: the net result is before interest and includes state money.
- Wages: no railway pay was found for these countries. The rows are general pay by the hour or day, and each one says so.
- Road haulage from Aumale to Algiers (1868) is in the costs file as an everyday price, because it is not a railway rate.
- "_words" is set only on rows where the page prints a franc amount split by the money sign (such as "0 fr. 13"), a loss in brackets, or a range. The build tool's money check does not know "0f 24" (a raised f); this was added in a wrapper outside the repo. The tool itself is unchanged.

- The page fetcher opens the full text and record of the 1913 book but got a server error on the one single page image it was tried on. The page images were read in the browser; a checker may need the browser too.

## Totals checked

- Tunisia, freight 1962 to 1967 and passengers: all rows add up. Income and costs for the years used add up. The last figure of the 1967 tax line is smudged; 289 + 193 = 482.
- Algeria, income 1972 to 1980: all years add up to within 0.01 million dinars.
- Algeria, freight: iron ore and phosphate plus other goods come to a little more than the printed total in five years (1975: 7.11 against 7.0; 1976: 6.38 against 6.2; 1977: 6.98 against 6.9; 1978: 7.78 against 7.7; 1979: 9.21 against 9.1), and to 7.93 against 7.94 in 1974. The printed totals are used.
- Algeria, upkeep of fixed works in 1979: 212 million dinars in the text, 146.35 in the table. The table is used and 1979 is not a row.
- 1913 book: three-year income of the East Algerian line (1890-92 and 1900-02) and the Bône-Guelma income of 1903 in the text agree with the tables. The averages per tonne and passenger in the text agree with the table on page 220. The table prints 602 for 6 02 in one place, which is not used.

## Gaps

- Morocco has one railway row and six wage rows. No fares, rates or accounts were found on open pages.
- Nothing for 1912 to 1960 in any of the three countries.

## Sites skipped

- cnum.cnam.fr: the page fetcher got a client error, so it was not opened in the browser.
- entreprises-coloniales.fr: typed copies of old papers, with no scan; the site was not opened.
- gallica.bnf.fr, openknowledge.worldbank.org and HathiTrust were not opened, as instructed.
- archive.org items with Google Books scans (names ending in "goog") were not used.
- tpsalomonreinach.mom.fr: the fetcher showed a stored text of a 1921 paper on phosphate rail costs, but the page is now "not found" in the browser. Not used.
- bibliotheques-numeriques.defense.gouv.fr: only library cards came up, no book pages.
- cia.gov reading room: not opened; earlier batches got only a general page.

## After the check
- 122 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 11 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
