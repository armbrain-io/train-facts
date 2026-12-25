# Batch 181 decisions: Korean National Railroad, 1974 to 1985
## Source used
- World Bank, Republic of Korea, Korean National Railroad, Review of Operational Efficiency, Report No. 6692-KO, June 25, 1987. The cover is marked "For official use only" and also carries the bank's later stamp "Public Disclosure Authorized". All 79 records come from page images of this report. The cover and tables 2.3, 2.4, 3.6, 5.2, 7.1, 7.3 and 7.8 were each loaded at the exact link cited.
## Source not reached
- The 1970 appraisal of the Third Railway Project (documents1.worldbank.org, 724691468272986114): server error 500 three times in the browser. The page fetcher read it, but no figure was taken from the fetcher. So 1964 to 1973 is not covered here (batch 123 has 1962 to 1966). No site refused access.
## Choices
- Years are calendar years: the report's front page gives the fiscal year as January 1 to December 31. Only 1985 has a printed year-end beside its table, so fiscal_year_end is filled for 1985 alone.
- Operating cost is "Total Working Expenses", before depreciation. Net result is "Net Operating Income (Loss)", after depreciation. "_words" is set on the 1981, 1982 and 1983 accounts because the losses are printed in brackets.
- Rates and fares for 1985 are revenue per ton-km and per passenger-km as printed. rate_kind is empty because the page does not say published, paid or average.
- Forecast tables (7.4 to 7.7) were not used.
- "Tons" is kept as printed; the report does not say in the tables whether they are metric.
- The build script does not know the printed form "(Won)". It was run through a wrapper outside the repo that adds "(won" to its list of money words. tools/build.py is unchanged, so running it directly on this data file reports the currency as not shown.
## Totals checked
- Tons by cargo add up in every year. The 1985 revenue and cost table adds up.
- Ton-km by cargo: 1981 adds up to 9,815 against a printed 10,815 (coal 3,413 looks like a misprint for 4,413); 1984 adds up to 12,433 against 12,033 (in "Others", not used).
- Passengers by train type: 1980 is 2 thousand over the printed total, 1981 is 90 thousand over and 1982 is 1,000 thousand over. The printed totals were kept.
- Coal revenue per ton-km is printed as 17.85 won; the report's own coal revenue and ton-km give about 19.85. The printed figure was kept and the doubt noted.
- Tongil revenue per passenger-km (13.94) and Pidulgi (7.82) differ slightly from table 7.3 revenue over table 2.3 passenger-km (14.02 and 7.72); the report does not explain it.
- The 1985 result is a gain of 20.7 billion won in table 7.1 and a loss of 42,677 million in table 7.3, which charges higher costs. Both are in the 1985 summary.
## Gaps
- No pay by job and no ticket prices or tariff tables were found in the pages read. Total labor cost and staff numbers are in the account summaries.
- No income figures for 1967 to 1980.

## After the check
- 79 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
