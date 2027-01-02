# Batch 572 decisions: Argentina 1892 to 1895, with 30 lines for 1892

130 records: 42 accounts, 48 costs, 24 staff cost rows and 16 shipments. All are for Argentina. All numbers were read on page images on January 1, 2027.

## Source

- Archiv für Eisenbahnwesen, the journal of the Prussian Ministry of Public Works, as open Google scans on archive.org: 1895 (bub_gb_nsrNAAAAMAAJ, printed pages 508 and 522 to 525) and 1898 (bub_gb_Ns7NAAAAMAAJ, printed pages 548, 739 to 745 and 747).
- The details pages of both volumes show the Public Domain Mark 1.0 and no mention of HathiTrust or "Original from". The pages say only "Digitized by Google". The title pages were not opened here; batch 537 records them as confirmed.
- Finding aid: the journal's own index for 1878 to 1898 (bub_gb_KU8wAAAAYAAJ, printed pages 2 to 5).

## Choices

- Money is gold pesos. Both articles say the sums were converted into gold; the railways kept their accounts in paper money.
- The 1892 table runs over two facing pages: names and lengths on the left (522, 524), money and traffic on the right (523, 525). Rows were matched by their order, and the group totals confirm the match.
- The 1898 volume gives 1895 for four groups of railways and 1892 to 1895 for all main railways together. Lines are not given one by one there on the pages used.
- Staff cost is for the whole group. No head count is printed on these pages, so no pay per person can be worked out.
- Income less cost is not printed for the groups on the pages used, so the net result is left empty there.

## Sums checked

- 1892 lines: lengths, passengers, tonnes and income add up to the printed total in all four groups. Cost adds up in three. For the state railways the lines give 388,185 and 438,185 is printed.
- Dean Funes-Chilecito 1892: cost is printed as 5,945, which does not fit the printed loss of 24,163. The cost field is empty and the printed figure is kept as a fact. A cost 50,000 higher would fit both the loss and the group total.
- Four lines have a printed result one peso off income less cost (Villa Maria-Rufino, Central Cordoba northern section, Entre Rios, provincial railways of Santa Fé). Kept as printed.
- 1895 groups: every column used adds up to its total, except passenger income, where the total is 10 pesos more than the four parts.
- Locomotive service 1895: the parts add up to more than the printed total in every group. The totals are not recorded.
- 1892 for all railways: the two volumes differ slightly in passengers, cost and income. Both are kept.

## Left out

- Buenos Aires Western 1892 income: one digit is smudged.
- Average income per passenger-kilometer and tonne-kilometer for 1892 (1895 volume, page 509): the page says the figures are incomplete.
- Tools, telegraph, office, lubricant and management costs, and capital.

## Gaps

- Nothing new for Brazil, Chile or Uruguay: research stopped at the reading limit. See leads-572.csv.
- No goods by kind and no fares on the pages used. Argentina 1896 to 1899 was not looked up.

## Skipped

- No site refused access.

## After the check
- 130 records kept, none removed. ACCT-572-042 now also notes the differing 1892 goods total. `tools/build.py` must not be rerun for this batch from the old data file.
