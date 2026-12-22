# Batch 051 - Canada, 1900 to today

- Main sources, read from page images or from Statistics Canada's own web tables: Canada Year Book 1918, 1927-28, 1936 and 1990; Historical Statistics of Canada (second edition) section T for 1946 to 1975; Rail in Canada 2005; The Daily of 28 April 2026 for the year 2024. One Saskatchewan government news release of 1995 gives the grain rate.
- All money is Canadian dollars or cents as printed. Millions and thousands are kept as the source prints them ("2,733.8 million").
- National rows are named "All steam railways in Canada" up to 1934 and "All railways in Canada" after that. They are totals, not one company.
- Raised decimal dots in the 1918, 1927-28 and 1936 scans are kept in the quotes (restored by the checker); values use normal points. In long tables "..." in a quote marks skipped cells or leader dots.
- Average receipts per passenger and per mile are filed as fares with the class "average of all passengers". They are not printed fares.
- The yearbooks say "tons" without saying which ton. The unit is left as printed. From 1986 the sources use tonnes.
- The yearbooks of 1918 and 1936 differ on the year end: the older one does not print it, the newer one prints June 30 up to 1919. fiscal_year_end is left empty; the summary says June 30 where the cited page does.
- 1917 company rows are cut to eight, mixing big, small, government and loss-making lines. About 80 more lines sit on the same pages.
- The 1927 wage and 1913-1927 price tables were first read from Statistics Canada's transcription. The checker found the scans (Canada Year Book 1927-28, pages 772, 793 and 794) and moved the citations there. The shop hours are 44 a week; the 0.44 was a slip in the transcription. The higher despatcher rate is blurred on the scan (252 or 253); 252.00 follows the transcription.
- The 1994-95 grain rate is a premier's statement of the "average producer's" rate, so rate_kind is empty. The $31 in the same speech is a forecast and is only in the summary.
- 1965 minimum wage is a legal floor for all employees, not a railway pay scale.
- Figures for 2024 were checked on 22 December 2026.

## Totals checked

- 1930 and 1932 mineral products, 1930 and 1932 forest products, 1986 revenue and expenses, 1966 expenses and the 2005 top ten all add up to the printed totals, or are listed below.
- 1950 commodity groups add to 144,217 thousand tons; the table prints 144,218. 1975 groups add to 247,621; it prints 247,620. Rounding.
- 1946 rail and incidental earnings add to 715.0 million; the total is 718.5 million. The source says the total includes water line revenue.
- 1917 traffic: the 1918 yearbook has 53,749,680 passengers and 121,916,272 tons; the 1936 yearbook has 48,106,530 and 98,464,694, and its freight footnote says "Duplications eliminated". The accounts row uses the first; both are in the facts and the summary.
- 2005 freight: the highlights page says 370 million tonnes of revenue freight, the commodity table on the same site totals 280,606,843 tonnes. The pages opened do not explain the gap. The accounts row uses 370 million; both totals are in the facts and the summary.

## Sites skipped

- Transport Canada's 2024 addendum tables (tdih-cdit.tc.canada.ca): stopped at an automatic browser check. Left alone.
- VIA Rail annual report 2024 on a Railway Age mirror: would not load in the browser.
- publications.gc.ca puts an "archived" page before every PDF; one click opens it.

## Gaps

- No Crow's Nest Pass rate by station, no Board of Railway Commissioners ruling, no printed freight tariff and no station-to-station fare.
- No VIA Rail row, and no Canadian National or Canadian Pacific company accounts after 1917.
- No water, rails, ties, repairs, toll, tax or insurance costs. Fuel only for 2005.
- No from-to cargo flows and no revenue by cargo. Nothing for 1987 to 2004 except the grain rate, nothing for the 2010s, and nothing for 1935 to 1945.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.
