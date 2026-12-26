# Batch 224 - Kenya, Uganda and Tanganyika, 1895 to 1975

## Sources used (read on the page image)
- Kenya Statistical Abstract 1967 (printed pages 112, 113, 114, 154, 163) and 1976 (pages 204, 205), from the Kenya National Bureau of Statistics.
- Colonial Office reports on Kenya for 1934 (pages 29, 30, 31, 37), 1938 (pages 34, 35, 37, 45, 46) and 1954 (pages 1, 13, 14), archive.org.
- Memoranda relating to the Uganda Railway, 1902 (pages 3 and 4), and the 1895 committee report (pages 3, 4 and 6), archive.org.
- Hansard, House of Commons, 30 April 1900 (text on the page, no scan there).

## Choices
- Country follows what each source prints: "East Africa" for the 1895 to 1902 papers and the 1976 abstract, "Kenya and Uganda" for the 1930s, "Kenya, Uganda and Tanganyika" for 1960 to 1966. 1957 to 1959 are in batch 059 and are not repeated.
- East African accounts are the railway side with road, water and hotel services, without harbours. Freight revenue is the Goods line of the revenue table; the traffic table prints a slightly different goods revenue. Net result is empty because no balance for the railway alone is printed for every year.
- The 1933 and 1937 rows have no total earnings, because the reports give only goods and passenger figures for the earlier year.
- 1900 and 1901: working expenditure includes maintenance and carrying railway stores, so no net result is given.
- Pay outside the railway is in costs as "everyday price". The 1930 and 1936 pay table prints no pay period, so per_unit is empty.
- Hansard 1900: 2¼d. a ton per mile is called a cost, so rate_kind is empty. Forecast traffic and the planned £17 a ton are not records. The local-labour estimate is misprinted "id." on the page and is not used.
- The minimum wage table (1967 abstract, page 154) is dated 1 July 1966 in its own heading. A machine reading of the contents list gave 1967; the contents page was not checked.
- Fuel rows are the whole year's cost, with tons in the item name. No average per ton was worked out.

## Totals that do not match
- 1960 revenue adds to 19,674, printed 19,673. All other 1961 to 1966 revenue and 1960 to 1966 cost columns add up.
- 1970 revenue adds to 29,765, printed 28,765. 1974 revenue adds to 34,335, printed 35,608. The printed totals are kept and the summaries say so.
- 1975 tons add to 6,922, printed 6,893. 1975 is provisional and its line length is for the Kenya Region only, so the length is left out.
- 1969 working cost is printed 19.695, with a point; the field is left empty and the summary says so.
- 1966 tonnage is 5,940 thousand in the 1967 abstract and 6,035 thousand in the 1976 abstract. Neither page says which ton. The 1967 abstract figure is used.
- 1900, 1901, 1933, 1934, 1937 and 1938 tables add up.

## Sources skipped
- colonial-report-uganda-1946 on archive.org: the file was refused (client error), so it was not opened any other way.
- hansard.parliament.uk (Uganda Railway Grant, 11 December 1902): refused (client error), not opened.
- HathiTrust and istmat.org: not opened, as instructed. libsysdigi.library.illinois.edu: not opened (batch 059 found it retired).
- Tanganyika report 1934 (b31411071) and the World Bank report on Uganda: not opened for lack of room.

## Gaps
- No passenger fares and no published freight tariff. No cotton, coffee or sisal tonnage. Nothing for the 1910s, 1920s or 1940s, and nothing for Tanganyika or Uganda alone.

## Tool note
- The shared build script does not know "Sh." as money. The batch was built through a small wrapper outside the repo that adds that mark; the shared script was not changed.

## Checker's notes
- Hansard 1900: the minister's £39,000 for 4,900 tons does not fit his 2¼d. a ton per mile. It is a worked-out cost, so it was taken out of the revenue field of SHIP-224-010.
- 1969 working cost: the parts add up to 19,695. The field stays empty because the page prints 19.695.
- Goods revenue in the 1976 abstract differs between two tables: 27,509 and 29,776 for 1974, 34,165 and 28,674 for 1975. The revenue table is used and the summaries give both.
- Line lengths for 1960 to 1974 include private lines.

## After the check
- 81 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
