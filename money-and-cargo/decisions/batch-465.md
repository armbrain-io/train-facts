# Batch 465: Romania, Hungary, Austria-Hungary and Switzerland, 1882 to 1895

## Sources used
- Archiv für Eisenbahnwesen, the journal of the Prussian Ministry of Public Works, three yearly volumes as open Google scans on archive.org: 1897 (bub_gb_08zNAAAAMAAJ, Romania pp. 1178-1182, Hungary pp. 956-968), 1891 (bub_gb_NsnNAAAAMAAJ, Austria-Hungary pp. 82-87) and 1884 (bub_gb_jcbNAAAAMAAJ, Switzerland pp. 368-371). The journal repeats each country's own official statistics, so it is a second-hand source.
- The volume years come from the archive.org text of each volume; 1897 is also printed at the foot of its page 953. The title pages were not opened on the scan.

## Choices
- Most accounts rows are groups of lines, because that is how the tables are printed. Group totals are kept as rows of their own and the summaries say so.
- Hungarian state railways 1894 and 1895 are not repeated as accounts rows: ACCT-036-004 and ACCT-036-005 already hold them. This journal prints slightly different passenger and goods counts for them.
- Romania 1888 and 1892 have a net profit here that differs from ACCT-066-002 and ACCT-066-003. Both are kept and the summaries say so.
- Income per passenger-kilometer and per tonne-kilometer is income divided by traffic, not a posted price. rate_kind is "average" only where the page says "durchschnittlich"; it is empty for Switzerland and the Hungarian state railways.
- The Swiss goods row prints only "für die Tonne". Goods income divided by the printed tonne-kilometers gives the printed figure for all three groups, so the unit is tonne-kilometer.
- Romanian passenger count for 1889 is left out: one digit is blurred on the scan.
- Romania 1884 has no total income, because the totals table starts in 1885.
- Money is as printed: francs, Gulden (fl.), kreuzer (kr.), centimes. No conversions.

## Checks
- Income minus spending equals the printed surplus in every row that prints all three.
- For Austria-Hungary 1886 and 1887, income parts, spending parts and all group totals add up exactly. Austrian lines plus joint lines for 1887 give 204,628,298 Gulden, the figure already in ACCT-197-010.

## Skipped
- archive.org items named archivfureisenbahnwesen.v.NN: the 1912 volume carries "Original from University of Michigan" and a HathiTrust address, so it was closed and not used. The other items with that name pattern were not opened on the scan.

## Gaps
- No single private companies, no wages or costs, nothing for Spain, Portugal, Greece, Serbia or Bulgaria, and nothing after 1895.

- After the check, English translations were added to the German quotes that had none.

## After the check
- 93 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
