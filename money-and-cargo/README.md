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
- Statistics Canada rows: adapted from Statistics Canada, Historical Statistics of Canada section T, Canada Year Books and tables cited in the source links (reference dates in the rows). This does not constitute an endorsement by Statistics Canada of this product.
- Indian open-data rows come from data.gov.in under the Government Open Data License - India; the data address is in each row's source link. India does not endorse this dataset.
- São Paulo state decrees come from the Assembleia Legislativa do Estado de São Paulo portal (CC BY 4.0).
- Figures cited to gazzettaufficiale.it come from the Gazzetta Ufficiale della Repubblica Italiana. The web text is not the authentic version and is free of charge.
- Rows listed in `reuse-terms.csv` cite documents on a World Bank site whose terms allow non-commercial use only unless stated otherwise, files on istmat.org, which is share-alike (CC BY-SA 4.0), Philippine government accounts that the law says need the agency's approval before use for profit, German country reports of 1984 to 1989 that allow reproduction only with a voucher copy sent to the publisher, French Senate papers that may be reproduced only if passed on free of charge, Victorian Railways report scans whose volunteer host asks for permission before a scan is used, or India Economic Survey pages whose site asks for Finance Ministry permission before reproduction. Check that list before using those rows in a commercial product.
