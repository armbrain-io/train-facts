# Batch 078 - France, 1950 to 2001

- Main sources: yearly transport statistics books of the French transport ministry (results for 1959, 1966, 1998 and 2002), read page by page as scans on INSEE's own digital library (bnsp.insee.fr). Also an INSEE bulletin of 1996 on prices since 1950, two pay reviews in the journal of the Paris statistical society (numdam.org), a 1981 TV report transcript (INA) and a 1995 La Vie du Rail article on train drivers.
- The same transport ministry books were first found on temis.documentation.developpement-durable.gouv.fr. That site was out of service in the browser ("Service indisponible", pages not found) on 23 December 2026, so nothing is cited from it. The INSEE library was found by a separate search; it is an official public library, and it opens in both the browser and the page fetcher. The site was down, it did not refuse access.
- Money: amounts before 1960 are labelled "old French francs"; the wage tables print "Ancien franc jusqu'en 1959; Franc à partir de 1960", and the price table prints "Anciens francs" for its 1950 column. From 1960 on they are francs. SNCF accounts for 2000 and 2001 are in euros, as printed in the 2002 book. Nothing was converted.
- Numbers: "9.589,12" and "42 847" are written 9,589.12 and 42,847; "50,8" is written 50.8. Quotes keep the printed form. "..." joins heading, year, row and figure of one table cell.
- Years are calendar years as printed. No financial year end is printed, so that field is empty.
- Price table: for bread and steak the source's 1950 column really holds 1954 prices (its note 2), so those rows are dated 1954.
- SNCF is written "SNCF (S.N.C.F.)" because the older books print it with dots.
- Totals checked: goods tonnage by type adds up to the printed full-wagon totals for 1955, 1959, 1962, 1966, 1980, 1990 and 1998 (1959 was read but not used). For 2001 the rows add to 126.27 against 126.29 printed (rounding). SNCF costs and income lines add up for 1980 to 1998. For 2000 the lines add to 19,203 (income) and 19,136 (costs) against 19,205 and 19,138 printed; 2001 adds up, but income less costs is -133 against a net result of -134 printed (rounding). Turnover lines for 1961 to 1964 add up. Metal workers' wages were checked against the index printed beside each one. Main-line passenger-kilometres by month in 1966 add to the printed 32.62.
- Commodity groups changed between the 1966 and 1998 books, so 1960s and 1980s tonnages by type should not be compared row by row.
- The driver article gives grade TB1 two different sets of pay positions; the row says so.
- Gaps: no freight rate in money per tonne-kilometre was found on an open page (the transport books print only an index), so the rates file is empty. No SNCF accounts or cargo for the 1970s. SNCF pay is only for 1995.

## Sites skipped
- www.senat.fr: connection timed out in the browser again. A second Senate address turned up in searches and was not used.
- books.openedition.org and journals.openedition.org: bot check, left alone.
- aei.pitt.edu: page fetcher rejected.
- archives.memoires.cfdt.fr, gallica.bnf.fr, shs.cairn.info: page fetcher refused (client error).
- oecd.org: automated fetching not allowed.
- ccomptes.fr: could not be read by the fetcher.
- assemblee-nationale.fr: budget report for 1999 first opened, later fetches were limited, so not used.

## After the check
- 101 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Removal on 26 December 2026
- 21 wage rows (WAGE-078-001 to WAGE-078-021) and their 147 facts were removed. They rested only on two articles on numdam.org (Journal de la société statistique de Paris, 1964 and 1969). The cover page of both files says "Toute utilisation commerciale ou impression systématique est constitutive d’une infraction pénale." (Any commercial use or systematic printing is a criminal offence.) Only the cover pages and the site's terms page were opened for this check.
- The minimum-wage sentence in the 1950s game note was removed, as was the numdam.org lead. 80 records remain. The lines above about the two pay reviews, metal workers' wages and "101 records kept" describe the batch before this removal. The wages file now holds only the two 1995 train driver rows.
