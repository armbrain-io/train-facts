# Batch 9003 - France, results and traffic of the lines from Paris to the sea, 1849 to 1877

- 152 records: 86 accounts and 66 shipments. 31 extra facts (field summary_note), 28 of them on dividends.
- Figures were read on page scans, except the two 1854 receipts from The Spectator (ACCT-9003-006 and 007), which come from the archive's article text. The scan was too small to read. The six company figures there add up to the printed total.
- Sources: the companies' yearly reports in the weekly Journal des chemins de fer (volumes of 1853, 1854, 1856, 1857, 1860 and 1862 on archive.org); Picard, Les chemins de fer français, volume 4 (1884), table 36; Courtois, Manuel des fonds publics (results to 1872); five articles in the Journal de la Société de statistique de Paris on numdam.org (1866, 1869, 1871, 1873, 1878); The Spectator, 1 March 1856.

## Choices
- Dividends have no column. They are in the summary and in a summary_note fact. The dividend of 1857 sits on the 1858 row (ACCT-9003-033) because no other figure for 1857 was found.
- Picard gives money per kilometre of line, not totals. Those 38 rows have "per kilometre" in the railroad name and in the currency. Do not add them to totals.
- He prints a full stop for thousands (72.949). It is stored as 72,949.
- Receipts are the figure after the 10 per cent passenger tax where the report gives it. For 1859 and 1861 the passenger and freight parts are only printed before tax, so they do not add up to the stored receipts. The summaries say so.
- Freight receipts are all slow freight (petite vitesse), except the Lyon-Méditerranée rows of 1853 and 1855, where coal is a separate line. The summaries say so.
- Rows for parts of a year or parts of a network carry that in the railroad name.
- Money per line covers both directions. From and to only name the ends of the line.
- The increases by cargo in 1861 are a summary_note on SHIP-9003-051, not quantities. The salt figure is blurred and was left out.
- 1873 article, page 215: the table of Paris passengers has no year; its totals match 1867.

## Figures that disagree or do not add up
- Paris-Lyon 1853: receipts, costs and net differ by 19 centimes as printed.
- Lyon-Méditerranée 1854: printed total 9,857,426.61, parts add up to 9,957,426.61.
- Lyon-Méditerranée coal 1855: printed 296,154 tonnes, but the total and the increase both give 395,154. The printed figure is stored with a warning (SHIP-9003-023).
- Marseille-Avignon tonnes in 1855: the printed figure looks like 515,675 but 1854 plus the increase gives 615,975. Left out.
- Lyon-Méditerranée costs 1856: 11,710,449.79 in the report, 11,787,787.28 in the accounts. The second fits the net figure and is stored.
- Lyon-Méditerranée tonnes of 1852 and earlier are for the Marseille-Avignon line counted alone, so they differ from tonnes sent from that line.
- PLM old network 1861, per kilometre: Picard 87,479, company report 84,666.11. Picard includes side income.
- PLM new network 1860, net per kilometre: 19,907 as printed looks too high.
- PLM old network 1869: 216,327,001 francs with side items (1873 article), 211,136,000 rounded (1871 article, which does not say what it counts). Both kept.
- PLM old network 1875: Picard 70,003 per kilometre; ACCT-028-005 works out at about 68,559.

## Skipped or not reached
- gallica.bnf.fr: not opened, as the brief says.
- The text search inside archive.org books gave a server error for the 1853 (LoJO) and 1856 volumes, so those pages were found by leafing.
- The 1860 report also prints freight rates by cargo (page 317: grain, Burgundy and Midi wine, coal to Paris and Marseille, stone, timber). Rates are outside this batch; see the leads.

## Gaps
- No full accounts for Paris-Lyon 1854 in francs, PLM 1857, 1858 (only net and tonnes), 1862 to 1868, and 1870 to 1877. Those years have only money per kilometre and, to 1872, the dividend.
- No dividends for 1873 to 1877.
- Route length: only 1853, 1855, 1856, 1860, 1861, 1865, 1868, 1869, 1875 and 1876.
- No tonnes by cargo after 1861 except coal against all other goods in 1869, and none by station for Dijon, Chalon, Mâcon or Valence.

## Check
- All 152 records and all fact rows were compared with their sources by a second helper. 150 records were read on page scans. ACCT-9003-006 and 007 could only be read in the archive's article text, not on the scan.
- Every stored amount agrees with its page. No record was removed.
- Record files: 19 records changed. In four of them (SHIP-9003-008 to 011) the money was taken out of the revenue field, because it was earned on all tonnes that passed over a line, not on the tonnes sent from it. The sums stay in the summaries.
- SHIP-9003-040, 044 and 045: from and to corrected or emptied. ACCT-9003-044: the page does not say that side items are left out, so the name was changed. The other changes are summaries that said more than the page, or left something out.
- Facts: the English text used to be one line repeated over a whole record. Each quote now has its own translation, so nearly every record has a line in the check file. Some quotes and links were also corrected; for Picard's new network the years are printed only on the facing page (930), and the year facts now link there.
- Game notes: three phrases changed (moderate rates in 1856, Grand-Central's loss, a state contract that no record mentions).
- Flags from the first helper, all looked at again: SHIP-9003-023 really prints 296,154 while the total and the increase need 395,154; the 1854 total on ACCT-9003-022 and 023 is printed 100,000 too low; ACCT-9003-069 really prints 19,907; ACCT-9003-034 and 036 give passenger and freight money before tax and the total after tax. All kept with their warnings.
- No figure here is already in another batch for the same railway and year.
