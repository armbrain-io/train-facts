# Batch 070 - Taiwan, Pakistan and Bangladesh, 1890 to 2026

See the CSV files for the records. Sources were opened on 2026-12-23.

## Sources used
- World Bank appraisal reports TO-468a (Taiwan Railway Administration, 1965), TO-339a (Pakistan Railways, 1962) and TO-587a (Pakistan Western Railway, 1967), from the Bank's documents site (documents1.worldbank.org). The covers say "restricted"; the Bank now publishes them openly. Some pages were found but not used.
- Asian Development Bank performance audit report on Bangladesh Railway (adb.org), using the railway's own figures.
- Pakistan Statistical Year Book 2022 (pbs.gov.pk).
- Takekoshi, Japanese Rule in Formosa, 1907, two Google Books scans on archive.org. Pages 256-257 are missing from the first scan, so the second was used for the fares and receipts.

## Money
- Japanese yen for Formosa; New Taiwan dollars (NT$) for the 1960s; Pakistani rupees and paisas; Bangladeshi taka. Nothing was converted. No rows were found for the old Taiwan dollar or for British-era annas.

## Choices
- Split years stay as printed (1964/65, 2019-20), not turned into the ending year.
- Pakistan Western Railway has two sets of accounts: the 1962 report for years ended March 1956 to June 1960, and the 1967 report for 1960/61 on. Net result means net income after interest in the first and surplus after interest, dividend and improvement fund in the second. Do not join them. The two reports also differ on 1960/61 receipts (Rs 484.2 million and Rs 486.2 million); only the second is a row.
- The 15-month period to June 1959 and the 9 months of 1962 were left out.
- The Pakistan Eastern Railway pay figure has no year in its own sentence, so year is empty.
- Freight rate rows are averages earned per ton-mile, not published rates.
- Bangladesh Railway revenue is operating income (Subtotal A); state payments for public service duties are only in the summary.
- The 1964 Taiwan column was reread zoomed by the checker and matches; its revenue, expense and net income lines all add up.
- The Taiwan cargo table (West Line) prints no year, so its seven rows have an empty year.
- The build ran through a small script outside the repo that adds "(Tk" to the list of currency marks. The shared tool was not changed.

## Totals that do not match
- Formosa 1899: fares and freight add up to 341,749 yen but the page prints 241,749. The printed figure is kept and explained.
- Bangladesh freight table for 2000: the heading says earnings are in thousands of taka, but the total (11,836.03) is about a hundredth of the goods revenue in the same report. The unit looks wrong, so no cargo earnings or rates were taken. Tons add up.
- All other columns used were added up and match, apart from rounding.

## Sites and sources skipped
- pbc.gda.pl (Financial and Economic Annual of Japan 1934, Taiwan railways on p. 257): the browser got 403. Not used, not reached another way.
- bbs.portal.gov.bd (Statistical Yearbook Bangladesh 2022): the browser could not connect. The copies of older yearbooks on istmat.org were not used.
- Pakistan yearbook pages under pbs.gov.pk/sites/default/files: page not found.
- archive.org japan-1913-14-trade-on-the-island-of-formosa: only the cover was opened. Its marks (Google, Harvard) look like those on HathiTrust downloads, so it was not used.
- d-repo.ier.hit-u.ac.jp (Hitotsubashi University, Taiwan railway accounts 1906-1912): the file only downloads and could not be viewed. In the leads.
- openknowledge.worldbank.org and HathiTrust were not opened. No human check was worked.

## Gaps
- No British-era North Western or Eastern Bengal Railway rows. No fares for Pakistan or Bangladesh. No camphor. Nothing for Taiwan from 1906 to 1958 or after 1964, and nothing after 2020 for any country.
- The Pakistan yearbook's cargo table (p. 444) prints no unit on its page, so it was not used.

## After the check
- 109 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
- documents1.worldbank.org (the Bank's own documents site) is used here: it served these reports with no block. It is a different site from openknowledge.worldbank.org, which showed a bot trap in an earlier batch and was not opened.
