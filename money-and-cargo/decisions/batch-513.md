# Batch 513 decisions: Spain, 1860s to 1890s

126 records: 72 freight rates, 38 passenger fares, 14 accounts and 2 shipment rows. All numbers were read on page images on January 1, 2027.

## Sources

- Guia oficial de los caminos de hierro de España y Portugal, 1866 on its cover (archive.org item CASGA_380308_006, marked CC0). Printed pages 20, 22, 26, 45 and 48 are new here; batches 035, 068 and 453 used other pages. Page 47 was opened for the money heading of the table that goes on to page 48.
- Archiv für Eisenbahnwesen, the journal of the Prussian Ministry of Public Works, open Google scans on archive.org: 1885 (bub_gb_drYpAAAAYAAJ, pages 326 and 327), 1887 (bub_gb_78fNAAAAMAAJ, page 842), 1895 (bub_gb_nsrNAAAAMAAJ, pages 846 and 847) and 1897 (bub_gb_08zNAAAAMAAJ, pages 319 to 321). The pages say only "Digitized by Google", with no "Original from" line.
- The title pages of 1885 and 1887 were not opened. The years come from the journal's own index for 1878 to 1898 (bub_gb_KU8wAAAAYAAJ, printed page 37), whose page numbers for Spain match these scans.

## Choices

- The guide and the 1885 tariff rates print no date, so year is empty on all rates and fares.
- The 1885 rates are ranges. Each end is its own row, and the cargo or class field says which end.
- Money in the guide: reales de vellón where "Rvn." is printed, plain reales where only "Rs." is printed. The general goods table on page 45 prints no money sign, so its 15 rows have no currency.
- Income and costs of single companies for 1892 to 1894 are per kilometer, not totals (1892: per kilometer worked; 1893 and 1894: per kilometer of line, as the table heads it). The currency field says so.
- Total receipts, costs and surplus (all Spain) were left out because batch 068 has 1882 and 1884, and batch 200 has 1881 and 1883. The goods weight and goods income of 1884 are new and stand in shipments.

## Conflicts and mismatches

- All Spain 1883: the journal prints costs of 73,822,306 pesetas and a surplus of 99,431,280; batch 200, from the Spanish statistics, has 73,828,365.63 and 99,435,220.84. Batch 200 is kept; the journal figures stand only in the summary.
- Large livestock, upper end: 0.13 pesetas is printed beside 0.108 marks, which does not match the ratio of the other pairs. Kept as printed.
- Receipts less costs agree for all four companies in 1892.

## Left out

- Stone from Araya, Olazagutia and Alsasua to Madrid: "80 por 100 kil." looks like a misprint for the weight. Wheat from Sahagun el Viejo: "12,103" is not a readable price.
- Wheat rates from the other canal locks, and the general tariff to French cities, printed only as a range.
- Company income per kilometer for 1882 and 1884, and three smaller companies for 1892 to 1894: read, not recorded (see leads).

## Gaps

- No tonnage by cargo, no pay and no coal price was found on the pages read. Nothing after 1894.
- The word search inside the journal scans returned an error, so pages were found through the printed index.

## After the check
- 126 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
