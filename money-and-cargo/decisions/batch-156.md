# Batch 156: Brazil, 1870s and 1910s

## Sources used
- Companhia Paulista report to the June 1917 meeting (scan, UNESP railway memory site): the fold-out table covering 1872 to 1916, the short tables on printed pages 4 and 6, the income list on page 7 of the general inspector's report, and the new rates on page 11.
- Statistical Yearbook of Brazil 1908-1912, volume 2, printed 1917: cargo, income and spending of the lines granted by the federal government in 1912 (printed pages 44, 45, 48, 49) and yearly wholesale prices in Rio (pages 140, 141).
- The Empire of Brazil at the Universal Exhibition of 1876 (open scan on archive.org): railway accounts for 1872 and 1874, and ranch pay and cattle values.

## Choices
- Money is kept as printed: contos : milréis $ réis. The Paulista report prints the word réis, so the currency is réis there. The yearbook and the 1876 book pages used print only the $ sign, so the currency is "$ (as printed)". None of these pages says gold or paper.
- Paulista spending up to 1897 includes interest, discounts and dividend tax (note 10 on the fold-out). Every 1870s summary says so.
- Paulista 1872 income: the fold-out prints 311:404$143 and page 7 prints 311:148$940. The fold-out figure is used because its balance adds up; the summary gives both.
- Paulista 1878 income: the fold-out prints 2.095:525$850, but its balance only fits 2.195:525$850, which page 7 prints. The page 7 figure is used.
- Paulista 1916 length: 1.232 km in the text (1.188 single plus 44 double), 1.234 in the fold-out. The general inspector's report gives 1.276,396 km counting the second line from Jundiahy to Campinas.
- The new Paulista rates have no start date in the report, so the year is empty. Three of the six distance bands were taken. The report does not say which goods sit in tables 3, 6, 7 and 8.
- Yearbook lines are named by their end points, as printed; the owning company is not on the page, so it is not given. Names are on the left-hand page and the totals on the right-hand page, matched by row.
- Wholesale prices: the amount is the printed yearly range, minimum to maximum.
- 1876 book: figures it dates only as "last year" have an empty year. The D. Pedro II gross income of 7.604:032$290 is printed under 1875 but fits the 1874 net figure, so it is only mentioned.
- The word check is off for the two salt rows, because "sal" has three letters.

- Twelve extra lines were added to the facts file after the build, by a small script: conflicting figures (1872, 1878, 1916) and the two notes from the Paulista fold-out. A rebuild must run that script again.

## Totals checked
- Paulista: income minus spending equals the balance in all 15 years, and coffee plus other goods equals the total for 1910 to 1916.
- Yearbook 1912: income parts, side income, spending and balance add up for the 14 lines used, except two points. Rio Claro: the printed 830,438 km does not fit the printed income per km (about 803 would), so the length field is empty and the printed figure is kept as a conflicting fact. Recife a Limoeiro: the second digit of the passenger income is damaged in the print (a 4 would fit the total), so it is left out.
- Yearbook 1912: cargo columns add up to the total for the five lines used.
- Santos and Jundiahy 1874, D. Pedro II 1874: income minus spending fits the balance.

## Left out
- Victoria a Itabira and Caravellas 1912: income parts do not add up or are smudged.
- Paulista 1874 in the 1876 book, already covered by the company's own table.
- The União e Industria company, which is a road.

## Skipped
- No site refused access and no bot check appeared. The Center for Research Libraries and the Brazilian national library were not tried.

## Gaps
- No railway pay by job, no fares by class, no fuel prices, and nothing from the 1850s and 1860s or 1917 to 1919. See leads-156.csv.

## After the check
- 86 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
