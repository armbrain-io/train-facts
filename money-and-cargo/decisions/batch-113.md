# Batch 113 - South Africa, 1930 to 1979

## Sources used
- South African Reserve Bank quarterly bulletins of December 1954 (page 26) and September 1961 (page 25), read on the scanned page.
- World Bank technical report on the transport project of the Union of South Africa, 20 December 1950. Its cover says it was restricted to use within the Bank; the same scan is stamped "Public Disclosure Authorized" and the Bank publishes it, so it is used.
- House of Assembly debates of 4 February 1930, 10 February 1943, 11 March 1963 and 17 March 1971 on the ZA Hansards website. These are typed transcriptions, not scans. Batch 058 used the same site.

## Choices
- Most debate figures were quoted by members of parliament, some of them arguing a case. Each summary says the figure comes from a typed copy of a debate.
- rate_kind is empty throughout: no page calls a rate published, paid or average.
- The World Bank prints dollars. The rows keep "$ (as printed)". Operating cost is its "Total Expenditures"; cost of living bonus, other charges and interest come on top. Net result is the deficit in Table 3. Table 1 prints slightly different railway deficits (2,011; 1,793; 4,560; 17,064; 12,370 thousand); both are given in each summary.
- "_words" is set on the World Bank account rows because deficits are printed as "(d)" with no minus sign, and on the station foreman row because twelve hours is printed in words.
- The Reserve Bank's 1938 and coal figures are averages per month and are labelled that way. Its 1961 bulletin prints year totals in rand for every year back to 1946, and the rows keep that. Its 1946 to 1950 rows were not used, to avoid two account rows for the same year.
- The 1948 wages are quoted in R by the 1963 speaker. Currency is kept as "R (as printed)", and as "R'000 (as printed)" for the 1961 bulletin.
- The 1963 railworker figure: one member says R180, another in the same debate says R69 a month before the rise and R80 after it. A third gives railworkers a 16 per cent rise, which fits R69 to R80. The check made R80 the amount and kept R180 as a conflicting figure.
- The month is printed for drivers and shunters only; the same list goes on without repeating it. Summaries say so.
- In the 1930 debate the speaker says "ton" for the Johannesburg coal rate; the Minister gives 81 pence per short ton of 2,000 pounds, which is the same 6s 9d.
- A 1963 rate for "a 51b. tin of food" was left out: the weight is a typing slip. A 1963 rise in coal rates to Cape Town and Bloemfontein was left out because only the increase is printed.
- The ten losses per ton in the 1971 debate were left out: a loss is not a rate. In the same speech "34 per cent" for small animals does not match a loss of R2.79 on a cost of R4.20, so it is not repeated.

## Totals checked
- World Bank Table 2: tons and earnings add up in all five years. Coal earnings are printed as 19,188 in both 1948 and 1949; both totals still add up.
- World Bank Table 3: operating expenses plus depreciation fall short of the printed total by 3 (1946, 1947, 1948) and 2 (1949); 1950 adds up. Printed totals are used.
- Reserve Bank 1954: goods plus coal match the total for 1938, 1952 and 1953; 1951 adds to 1,148,568 against 1,148,567 printed.
- Reserve Bank 1961: the twelve months of 1960 add to the printed earnings; ton miles add to 20,455 against 20,457 printed.

## Sources skipped
- researchrepository.ru.ac.za (a thesis on the Border Region with 1950s rates): the browser met a bot check; left alone, and nothing from it was used.
- wiredspace.wits.ac.za (Union Statistics for Fifty Years): the page reader failed and the browser got only a file download, so it could not be read.
- Reserve Bank bulletin of 1977: railway figures are index numbers only. The 1966 bulletin was not opened in the browser.
- DRISA annual reports 1910-1972: still not used, for the reason in batch 058. HathiTrust and core.ac.uk were not opened.

## Gaps
- One fare only, two rows for the 1970s, and no rates for maize, wool or fruit. No Afrikaans source with figures was found: the Reserve Bank tables are bilingual, and one search used Afrikaans words.

## After the check
- 78 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
