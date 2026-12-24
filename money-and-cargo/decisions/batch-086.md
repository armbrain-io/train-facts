# Batch 086 - Peru, Bolivia, Ecuador and Venezuela, 1850 to 1980

- Main sources: a World Bank report on Bolivian railways (November 1972), the official document collection on the Lima-Huacho railway (Lima, 1913), "The Railways of South and Central America" (1914 manual), a 2020 journal article on the Southern Railway of Peru, a 1921 student report on Venezuela from Georgetown University, and a 1919 US diplomatic letter from Quito.
- The archive.org scans name a holding library as contributor (University of Illinois, University of California).
- Money: Bolivian sums are pesos ($b), before the October 1972 devaluation. The 1912 Peruvian tariff is in soles; the same line's accounts are in Peruvian pounds (Lp), printed with three figures after the pounds. The 1914 manual prints pounds and dollars side by side; pounds were taken, except for the Guayaquil & Quito Railway, which is in dollars only. Ecuador's coal prices are in sucres; the letter does not say paper or gold.
- The journal article turned soles into US cents. Only its current-cents columns are used, never the columns in cents of 1900. Its mule and llama charges are in cents of 1900 and were left out.
- The 1912 tariff for the Lima-Huacho line was provisional. The company wrote on June 12, 1912 that the law capped freight at 9 centavos per tonne-kilometer (page 303). It printed 0.13½ and 0.01½; these are written 0.135 and 0.015.
- Bolivian income per ton-kilometer and per passenger-kilometer is an average, not a listed price. The table is based on 1969 data.
- Totals: the Southern Railway's 1931 rows add up to 118,618 tons, against a printed total of 110,907. The gap is 7,711, exactly the wheat and maize row, which was left out. The Lima-Huacho income and cost columns and cargo weights add up. The Bolivian columns used (1969 and 1971 East, 1971 West) and the accounts add up; the West 1969 column has gaps.
- The Lima-Huacho report breaks income down by type for the last 176 days only; those parts add to Lp 14,259.938 against a printed 14,259.931, and are not used.
- The World Bank report prints slightly different totals for both lines together on page 18 and in Annex 19 (for example costs in 1968). Only the West and East columns of Annex 19 are used.
- The 1921 Venezuela report prints 76,335 tons for two different railroads in 1919; both freight figures were left out.
- The 1914 manual lists Venezuela Central receipts of 25,196 pounds under 1912 but heads the matching account "Year Ending June 30, 1913". Year is 1912 and the year end is left empty.
- Split financial years are kept as printed (1912-13).
- "Millions" is written in the currency field because the tables are in millions.
- The money check in tools/build.py did not know "libra" and "sucre". The files were built with those two words added in a wrapper outside the repo; the tool itself is unchanged.
- Skipped: no site refused the browser. The page fetcher could not reach one archive.org server (Bolivia book) and the word search failed for the 1894 Ecuador handbook; both are in the leads file. HathiTrust links found in catalogs were not opened.
- Gaps: nothing before 1890, nothing after 1971, no Peru after 1931, no Ecuador after 1917, no train crew or laborer wages, and no cocoa, nitrate or tin rows. The two wage rows are senior posts paid by the government.

## After the check
- 100 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
