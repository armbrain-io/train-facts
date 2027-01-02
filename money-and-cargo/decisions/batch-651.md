# Batch 651 - Peru, Colombia, Venezuela and Ecuador, 1895 to 1940
## Sources used (page images read in the browser)
- Colombia: A Commercial and Industrial Handbook, US Department of Commerce, 1921 (archive.org item colombiacommerci00unitiala, University of California). Record says NOT_IN_COPYRIGHT, no licence, no HathiTrust mention. Scan pages used: title, n208, n209, n212, n220, n229, n230, n249, n252, n280, n294, n317, n319, n418.
- Reseña industrial del Perú, Ministerio de Fomento, Lima, 1905 (archive.org item reseaindustriald00garl, University of Toronto). Record shows no licence and no HathiTrust mention. Scan pages used: title, n115.
- Rights were read from archive.org's own item records, not from the details page on screen.
## Choices
- 1917 table of 15 Colombian railways: only lines missing for 1917 were added (Amaga, Girardot, Northern, Puerto Wilches), plus the whole Antioquia Railway (batch 337 holds its two divisions apart) and the all-railways total. Never add the total or the whole Antioquia line to the single lines.
- The same table differs from batch 337 (a Colombian book) for 1917: Antioquia revenue 895,211 here against 888,325 for the two divisions together; Cartagena revenue 307,571 against 230,511; Caldas revenue 2,141 against 7,763.15. This handbook notes that Caldas began operation in August 1917. These lines were not repeated as rows.
- Money is as printed. Undated pay and prices leave the year empty.
- Dock pay at Santa Marta and Cartagena is in wages because the railway company supplied the men. Other pay is in costs as everyday price. At Cartagena the page does not name the railway company that supplied the crew, so railroad is empty.
- Check, scope rule: port charges, river tonnage, river rates, river handling and storage, the river tax and the mostly-river Bogota to Barranquilla charge were removed (35 rows) as not railway money or cargo. batch-651-check.csv lists each one.
- Left out: coal at the mine "does not exceed $0.65" (an upper limit); the Cartagena wharfage of $0.18 (its unit is unclear); the Huancayo to Oroya rate in the Peruvian book (that line was not finished); the $1.40 Santa Marta rail fare and the steamer fares (batch 267 has the same trip).
## Totals checked
- 1917 table: all seven columns add up to the printed totals, and every net figure matches. Printed operating ratios are slightly off for La Dorada, Puerto Wilches, Santa Marta and Southern; only Puerto Wilches is used here, and its summary says so.
- Peru wheat haul: the parts add up to 79.26 soles against 79.32 printed. Noted in the row.
## Sites and books skipped
- archive.org south-american-handbook_1926: dated 1926 in its record, but a word search showed motor road and airline text that looks much later, so its date and copyright are in doubt. No scan page opened.
- archive.org railways-of-south-america-part-ii: batch 057 already rejected this upload; not opened.
- Peru in 1906 and after (peruinandafterw00geppgoog and cu31924096631050) and Railway expansion in Latin America (railwayexpansio00halsgoog): archive.org's word search failed on all three, so their railway pages were not found.
## Gaps
- Nothing new for Ecuador or Venezuela, and only one page for Peru. No passenger fares.

## After the check
- 39 records kept, 35 removed (river and port figures, not railway money or cargo). `tools/build.py` must not be rerun for this batch from the old data file.
