# Batch 126 decisions (United States, 1840 to 1980)

- Four sources were read as scans: Bureau of Labor Statistics bulletins 604 (wage history), 2041 (railroad shop and other nonoperating pay) and 1632 (food prices 1964-68), and the Statistical Abstract of 1980. The page fetcher opened 604 and 2041, and the FRASER and census.gov sites, without a refusal. It found no readable text in the census.gov scan of 1990, which is not used.
- Laborers' pay is labelled general pay because the bulletin says it does not know what work they did. Brakemen and conductors come from tables headed railroad; no railroad is named, so that field is empty.
- Each pay row in bulletin 604 prints lowest, highest and average. The amount is the average as printed.
- Shop rates are basic hourly rates on a named date, not a yearly average. The dates 1970, 1975 and 1977 were already used by batch 095 and are left out here.
- The table's 1932 rate was not cut, but a share of earnings was deducted until April 1935 (note 3). The 1960 rate includes a folded-in cost-of-living allowance (note 6).
- The 1967 food averages follow notes 7 and 14 on the last page of the table (printed page 40, PDF page 48). For sugar the printed average (60.5) lies below every printed month (60.6 to 61.5); note 14 says January to June prices were recomputed for the average when the old and new base prices differed significantly, without naming the foods. The printed figure is kept.
- Weekly food costs of 1975 to 1980 rest on a government food plan priced at the date shown. They are cost estimates for a past date, not forecasts, and each summary says so.
- Home energy prices are for January, and the table warns that 1975 and 1979 are not strictly comparable.
- The tables used have no money totals to add up.
- Gaps: no 1830s rows, and no pay or prices after 1980. The 1980 family budget tables were seen but not used.
- Sites skipped: none refused the browser or the page fetcher. HathiTrust and core.ac.uk were not opened.

## After the check
- 76 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.

## Moved to batch 401 (28 December 2026)
- 6 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
