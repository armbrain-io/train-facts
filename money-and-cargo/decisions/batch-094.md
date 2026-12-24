# Batch 094 - Unusual cargo worldwide, second pass

## Sources used
- Philadelphia, Wilmington & Baltimore Railroad freight tariff in force from October 25, 1877 (printed 1880), scan on archive.org from the Smithsonian Libraries.
- Belgian State Railway report for 1862 (printed 1863), scan on the site of the Belgian House of Representatives.
- British parliamentary debates (Hansard), seven answers on mail pay, 1887 to 1925.
- The Mail Pay on the Burlington Railroad, a railroad company booklet with figures for November 1909, Project Gutenberg typed copy. No scan was looked for. Its tables add up.

## Choices
- 1877 tariff: the book prints a class for each article and a table of cents per 100 pounds by class and distance. The amount is the table figure for that class at 200 miles (and at 20 miles for ice, circuses and full cars of horses). The class key is on book page 7, the table on pages 3 to 5, the weights for animals on pages 28 and 30. "O. R." means owner's risk. Dollars per car or per horse in the summaries are worked out from the printed weight and rate.
- 1877 tariff: goods marked "D. 1" pay double First Class (bee hives, live chickens, wooden coffins, balloons, ammunition). The doubled price is not printed, so they have no row. Gunpowder, nitro glycerine, fire works, money and milk went only by special agreement and have no price.
- 1877 tariff: the pages do not name the country. The country quote is the railroad's name.
- 1877 tariff: "published" rests on the title page, which says the tariff replaces all former issues.
- Belgium: the report does not name the country on the pages used. The country quote is the title page with Brussels. The scan prints 3 and 5 almost alike; each figure was checked against the column totals or a second table.
- Belgium: traffic counts and money cover the State's own lines plus the Dendre-et-Waes and Tournai-Jurbise lines that the State ran (note 6 on page 27). Livestock is counted in consignments, not animals. The three slow categories are not explained on the page.
- Belgium: page 58 gives 112,452.56 francs for money in 1862 against 113,376.39 on pages 27 and 57. The gap of 923.83 is the Tournai-Jurbise share, which page 58 leaves out by its footnote. The full figure is used.
- Britain: a yearly sum given in an answer is dated to the year of the answer unless the answer names another year. The 1925 answer misprints 1924 as 1024. The Highland Railway's older payment has no year.
- Burlington booklet: the mail and express rows for single routes are for one month, and the booklet says express figures for single routes are estimates. The Long Island, Pennsylvania and mail-law figures are not dated on the page, so year is empty.
- The Burlington space counts are car foot miles: one foot of car length moved one mile.
- Burlington cost rows are only the part charged directly to passenger trains.

## Totals
- Belgium 1862: livestock consignments, livestock money, money parcels and carriages all add up to the printed totals. The table on page 57 adds up for 1861 and 1862.
- Burlington: the six route tables and the system table add up to their printed totals. Earnings divided by space give the printed 3.12 and 4.75 dollars.

## Sites skipped
- govinfo.gov: the page finder got a client error on a mail pay report (Serial Set 7354).
- trains.com (circus train articles, 1945 to 2011): refused the browser with "Forbidden". Nothing from it is used.
- digital.blb-karlsruhe.de (Baden railway gazette 1843): the browser got a "Verifying your browser" check. It was left alone and nothing is used.
- brema.suub.uni-bremen.de: the same kind of check, seen by the page finder.
- gazette.howison.co.nz and test copies of the New Zealand archive: not opened, as in earlier batches.

## Gaps
- No price found for bees, pigeons, race horses, flowers, corpses, fireworks, paintings, snow, silk or live fish.
- Countries covered are only the United States, Belgium, Britain and Ireland.

## Check
- All 76 records were reopened at their source. No figure was wrong and none was removed. The log is batch-094-check.csv.
- Burlington route weights are official averages from a set weighing period and are the basis of pay, not November traffic. The summaries now say so.
- The Burlington booklet was checked only on the Project Gutenberg typed copy, not on a scan. Its tables add up.
- The Belgian report's cited pages do not name Belgium: the country quote names Brussels.

## After the check
- 76 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
