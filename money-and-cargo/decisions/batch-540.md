# Batch 540 decisions: Russia, 1896 and 1903 to 1905

150 records: 57 shipments, 56 cost rows (fuel and track upkeep), 22 accounts, 8 average fare income rows and 7 average freight income rows. All numbers were read on page images on January 1, 2027.

## Source

- Archiv für Eisenbahnwesen, the journal of the Prussian Ministry of Public Works, 1908, an open Google scan on archive.org (bub_gb_3bzNAAAAMAAJ). The pages used say only "Digitized by Google", with no "Original from" line. Batch 538 records the Public Domain Mark for this volume; the details page was not opened again.
- One article, "Die russischen Eisenbahnen im Jahre 1905", which reviews the official Russian report. The title page was not opened. The volume year 1908 is printed at the foot of page 1153.
- Printed pages used: 1141 to 1145, 1147 to 1154. Read and not used: 1140, 1146.

## Choices

- No pay rows. Batches 471 and 473 already have the pay tables of this article (pages 1160 to 1162) and the 1901 and 1902 ones. Only new rows were added.
- Russian rows of batches 061, 471 and 473 were compared first. No railway and year repeats.
- Cost by service (administration, train haulage, traffic) fits no kind in the cost list. These sums are extra facts on the accounts rows, as in batch 539. Track upkeep has its own rows for the whole network, the state and the private railways; for the Asian lines it is an extra fact.
- The service sums leave out other spending: they add to less than the running costs of the same year.
- Fares and freight rates are income divided by traffic, not posted prices. rate_kind is "average" only where page 1151 says so; it is empty for page 1144.
- Money is rubles and kopecks as printed. The pages say "Rubel", "Rbl." and "Kopeken".
- Passengers by class and special passengers are in shipments, as in batch 538.
- Ditto marks are kept in the quotes as „. Long tables are quoted with "..." for left-out columns. Dot leaders are shortened.
- Three losses (Siberian 1904, Ussuri 1903 and 1904) are printed without a clear minus sign. The loss per verst and the cost share on the same page show that they are losses. Each summary says so.
- The build ran through `wrap540.py`, which adds the ruble and kopeck signs to the check and appends the extra facts. The build script was not changed.

## Two figures for one thing

- Freight income per pud: 1904 is 5.27 on page 1151 and 5.01 on page 1144; 1905 is 5.29 and 5.97. Both are kept. 5.97 fits the income and tonnage on page 1144. For 1904 the same sum gives about 5.07.
- Income per passenger-verst 1905: 0.94 on page 1144, 0.34 on page 1151. Both are kept.
- Private railways' coal 1904 and 1905: 10 kopecks a pud is printed, but spending and quantity give 11.7 and 11.5. The summaries say so.

## Left out because the print is doubtful

- Transbaikal Railway 1903 running costs: 12,197,680 rubles is printed, with the same last six digits as the Siberian Railway beside it (26,197,680). It does not fit the printed loss and the printed 133 percent. The whole account is left out.
- State railways' firewood 1903: 1,837 kopecks is printed, but spending and quantity give about 1,568. The price is left out, the spending kept.
- Passengers by class 1905: the four classes and the special passengers add to about 250 thousand less than the printed total of 122,431 thousand.
- Passenger and goods income of all railways for 1904 and 1905 (page 1151): the printed shares do not fit the income on page 1147. For 1904 they fit the income before the journal's correction of 30,402,501 rubles.
- State railways' running cost per verst 1905 is printed as 40,953, beside 9,074 and 9,810. Not recorded.

## Sums checked

- Fuel: the spending by kind on page 1141 adds up to the locomotive fuel totals on page 1143 in 1903, 1904 and 1905, within rounding to thousands (1904: about 1 thousand over).
- Income less cost equals the surplus in all state and private accounts and in 1896 and 1904 for the whole network. For 1905 the whole network's surplus is printed 35 rubles too high.
- State plus private gives the whole network for income, costs and each service, apart from single rubles.
- Passengers of 1896 and 1904: classes and special passengers add up to the printed total within 1 thousand.
- Asian lines: running costs and result give the printed cost share in every account, except Tashkent (87 against 88 printed).
- Asian lines by service: the shares fit, except Ussuri haulage 1905 (36.06 worked out, 41.06 printed) and Transbaikal traffic 1904 (24.75 worked out, 21.70 printed). The sums in rubles are kept.

## Gaps

- Nothing for 1878 to 1895, 1897 to 1902 or 1906: research stopped at the reading limit. See leads-540.csv.
- No goods by kind beyond baggage, animals, army and service goods: the pages read print no grain, timber or coal tonnage carried for the public.

## Skipped

- No site refused access.

## After the check
- 150 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
