# Money and cargo

Sourced railroad money and cargo figures, 1830 to today, for game designers: freight rates, passenger fares, wages, running costs, company earnings and what was shipped where.

**Rows are unchecked until their batch's file in `progress/` says `done`.** An empty field means the source did not give it. Nothing is guessed. That includes `country`: it is left empty on purpose where no opened page names the country (see that batch's file in `decisions/`). Amounts are as printed, in their own currency and year, with no inflation adjustment and no currency conversion. Where the currency reads like `$ (as printed)` or `£ (as printed)`, the cited page shows only the sign; read it with the row's country and year.

## Files

| File | What it holds |
|---|---|
| `plan.csv` | The batches, split by country or region and decade, with no overlap |
| `progress/batch-NNN.csv` | Status of one batch (open, working, checking, done), last update in US Central time, records kept and removed |
| `decisions/batch-NNN.md` | Choices made while researching a batch, sites skipped and table totals that did not add up |
| `batch-NNN-rates.csv` | Freight rates. `rate_kind` separates published, actually paid and average |
| `batch-NNN-fares.csv` | Passenger fares |
| `batch-NNN-wages.csv` | Pay |
| `batch-NNN-costs.csv` | Running costs and everyday prices |
| `batch-NNN-accounts.csv` | Company results, one row per railroad per year |
| `batch-NNN-shipments.csv` | What moved where |
| `batch-NNN-facts.csv` | One row for each filled field: value, source link, source type, exact quote and English translation |
| `batch-NNN-game-notes.csv` | What drove prices, by country and decade, resting only on the listed record IDs |
| `batch-NNN-check.csv` | Every change made by the independent check |
| `leads-NNN.csv` | Promising sources not yet used |
| `reuse-terms.csv` | Records whose source site has reuse terms to check before commercial use |

Record IDs are `RATE`, `FARE`, `WAGE`, `COST`, `ACCT` or `SHIP`, then batch and record number (`RATE-007-012` is batch 7, record 12). IDs are never reused or renumbered.

## Source notices
- Eurostat rows: source Eurostat, reused under its reuse policy. Figures were selected, relabelled and in places added up for this dataset. Eurostat is not responsible for this dataset or for any change made to its figures.
- Contains Parliamentary information licensed under the Open Parliament Licence v3.0 (rows cited to UK Parliament debates).
- Rows cited to Statistics Norway, Statistics Sweden and Statistics Finland use material licensed CC BY 4.0; credit the office named in the source link.
- Japanese transport ministry rows use content under the Public Data License 1.0 (name the source and say it was edited; this dataset translated and reformatted it). Argentine government rows are CC BY 4.0. Chile's Diario Oficial may be reused unaltered with the gazette and its date named.
- Statistics Canada rows: adapted from Statistics Canada, Historical Statistics of Canada section T, Canada Year Books and tables cited in the source links (reference dates in the rows). This does not constitute an endorsement by Statistics Canada of this product.; also adapted from Statistics Canada, Statistics of Steam Railways of Canada, 1929, on the same terms and the 1936 steam railways report
- Indian open-data rows come from data.gov.in under the Government Open Data License - India; the data address is in each row's source link. India does not endorse this dataset.
- São Paulo state decrees come from the Assembleia Legislativa do Estado de São Paulo portal (CC BY 4.0).
- Figures cited to gazzettaufficiale.it come from the Gazzetta Ufficiale della Repubblica Italiana. The web text is not the authentic version and is free of charge.
- Rows listed in `reuse-terms.csv` cite documents on a World Bank site whose terms allow non-commercial use only unless stated otherwise, files on istmat.org, which is share-alike (CC BY-SA 4.0), Bank of Finland archive files limited to non-commercial, unaltered reuse, Te Ara encyclopedia text licensed for non-commercial use (CC BY-NC 4.0), a University of Southampton scan of the 1899 British railway returns licensed CC BY-NC-ND, University of Michigan scans on archive.org whose library site speaks of educational and research use, Philippine government accounts that the law says need the agency's approval before use for profit, German country reports of 1984 to 1989 that allow reproduction only with a voucher copy sent to the publisher, French Senate papers that may be reproduced only if passed on free of charge, Victorian Railways report scans whose volunteer host asks for permission before a scan is used, or India Economic Survey pages whose site asks for Finance Ministry permission before reproduction. Check that list before using those rows in a commercial product.
- Rows cited to the Office of Rail and Road contain public sector information licensed under the Open Government Licence v3.0.
- Rows cited to Statistics Netherlands (CBS) table 37406 use data licensed CC BY 4.0 (source: CBS); figures were selected and translated.
- Rows cited to INEGI use INEGI information under its terms of free use (credit: INEGI, Estadísticas históricas de México 2009; figures were selected, translated and reformatted, and INEGI does not endorse this dataset).
- Rows cited to German Bundestag printed papers (Bundestags-Drucksachen; the number is in each source link) use figures selected and translated from those papers. The data are available free of charge at https://dip.bundestag.de.
- Rows cited to SDES (French ministry statistics service) reports are reused under the Licence Ouverte (source: SDES, report and year named in each source link; figures selected and translated).
- Source: STATISTIK AUSTRIA (Verkehrsstatistik 2018 and 2023); extracts, translated and edited.
- Rows cited to the Central Statistics Office (Ireland) use its content under CC BY 4.0 (source: CSO; figures selected and reformatted). The 1997-2005 rows are also listed in reuse-terms.csv.

## One scale

`derived/` is calculated from the freight rates. It does not change any printed figure in a batch file.
The standard is US dollars of the same year as the rate, per metric tonne-kilometer, with no inflation adjustment. A foreign currency uses that year's exchange rate, or its legal gold parity when that is the rate on the row. A dollar amount is already on that scale. The gold value of the paper dollar is not used.
`derived/currency-names.csv` reads each printed currency label with the row's country and year. Where those three settle the money, the row names the code and how many small units make one main unit. Where they do not, the code is left empty and the row says why.
`derived/exchange-rates.csv` gives US dollars for one unit of one currency in one year, and the page the figure was read from. One row covers each currency and year. A year with no sourced row is left empty. No rate is filled in from a neighbouring year, and a colony is not given Britain's rate unless the opened page says the two were equal. `derived/exchange-gaps-empty.csv` lists years that stay empty, and why.
The yearly figures are an annual average, an official rate, or a silver value. The quote on those rows is the table title and the printed figure for that year, put on one line. Silver rows are the coin's silver value. Before 1890 that value is the one for January 1, not a yearly average, and a converted row says so.
The pound from 1880 to 1913 is a yearly average, and Australia uses it because its money was fixed in value to sterling then. The franc, lira, mark and guilder of those years are the coin's legal gold value, read year by year from the Mint's own dated table; a converted row says so. A year whose table did not show the figure is left empty.
World Bank figures are the official exchange rate, World Development Indicators series PA.NUS.FCRF, reused under CC BY 4.0. Federal Reserve figures are from Banking and Monetary Statistics. The pound from 1880 to 1913 is from the Bank of England, A Millennium of Macroeconomic Data for the UK, read at FRED (series USUKFXUKA; citation required). United States Mint figures are from the Report of the Director of the Mint. Norges Bank is the source for the Norway rates from 1941 to 1945 that are in the table.
`derived/units.csv` maps every freight unit to a weight, or leaves the weight empty, and says whether the price already covers a distance.
`python3 money-and-cargo/tools/one_scale.py` writes `derived/rates-one-scale.csv`, one row for every freight rate, in the same order. The dollar rate is blank when the year, the money, the weight or the distance is missing, and `reason_not_converted` says why. `--report` counts converted and not converted rows.
Figures in the result are rounded half-even to 10 decimal places. A second run writes the same bytes. A ton with no kind stated is 2,000 lb in the United States and Canada, and 2,240 lb in Britain and the former British colonies named in the script, and that assumption is written on the row.
- Rows cited to the Western Australian Government Gazette of 1898 and 1907: sourced from the Western Australian Legislation website, 1 January 2027.
- Rows cited to Stats NZ publications use material licensed CC BY 4.0; source Stats NZ. Figures were selected and relabelled for this dataset.
- Rows cited to lachambre.be are from official parliamentary documents of the Belgian Chamber of Representatives (lachambre.be), which its site says may be freely reproduced.
- Rows cited to INEGI: Fuente: INEGI, Anuario estadístico de los Estados Unidos Mexicanos 1941 (historical scan). Figures were selected, relabelled and translated for this dataset; INEGI does not endorse it.
- Rows cited to SBB's statistics portal: source reporting.sbb.ch.

Money signs: in Brazilian rows the "$" sign marks réis (1$000 is one mil-réis), not US dollars. Read the currency field with the summary before using any "$" amount.
