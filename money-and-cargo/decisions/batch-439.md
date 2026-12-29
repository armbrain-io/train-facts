# Batch 439 - European rail traffic and money, 2005 to 2025, from open statistics

- Main source: Eurostat's public data files (rail_go_total, rail_pa_total, rail_go_grpgood, sbs_na_1a_se_r2, sbs_ovw_act), opened in the browser on 29 December 2026. Every stored data link is the exact address that was opened.
- How numbers were read: a data file lists each figure as "position":value and then lists the labels for unit, country and year. The position was worked out from the order and size of those lists. Quotes join the figure and its labels with "..."; they stand in different parts of the same file.
- Traffic: one row per country and year for all railways together (2005, 2015 and 2024, with 2015 left out for ten countries to keep the batch small). Tonne-kilometers and passenger-kilometers are extra facts and are in the summary.
- Money: Eurostat gives turnover by kind of company, not by railway. The two kinds, long-distance passenger companies and freight companies, have their own rows and are never put on the all-railways rows. It is company turnover, so it is in "revenue" and not in "freight_revenue" or "passenger_revenue". Personnel costs are an extra fact; "operating_cost" is empty because no full running cost was used.
- Turnover for 2010, 2015 and 2019 comes from the older table and 2023 from the newer one, which calls it "net turnover". The two may not match exactly. Company turnover jumps in Spain and falls in France between the two years; no source for the reason was looked for, so no game note uses them.
- Goods by kind: 12 countries, 2010 and 2024. All 20 groups were added up for each of the 24 country-years. The sums differ from the printed totals by 2 thousand tonnes at most.
- That table rests on detailed reports only (Eurostat notes), so its total is lower than the country total for some countries, for example Hungary 2010: 40,587 against 45,794.
- Flags kept: Hungary passengers 2024 (break in the series), Swiss freight turnover 2023 (estimated), Greece goods 2024 (confidential, left empty).
- Türkiye: passengers fall from 84,174 thousand in 2010 to 23,278 thousand in 2015 in the file, with no flag. No cause was looked for.
- Cross-check: Statistics Norway table 08935 gives the same passenger numbers for Norway as Eurostat for 2015, 2020 and 2024.
- Norway 2019 and 2025 come from Statistics Norway and cover passengers only.

## Overlap with earlier batches
- Batches 60, 118, 125, 249, 259 and 375 have some of the same countries and years, but for one company or with another measure. No earlier batch row has the same railroad name, year and item (build check).

## Reuse terms (read through a page summary)
- Eurostat: reuse for commercial or non-commercial purposes is allowed if the source is named. Commercial reuse is limited for countries outside the EU, EFTA and the candidate countries, so the United Kingdom figures in the older turnover table were left out.
- Statistics Norway: CC BY 4.0.

## Gaps
- No rows by single company: the Norwegian table opened has no company split, and company annual reports were not opened.
- No fares, freight rates, wages or running costs. Serbia has no figures in the traffic files opened. Bulgaria 2005 is missing.
- Game notes cover the 2020s only, compared with earlier years, and only where rows show a clear change.
- Two early browser calls were sent in one step; all later ones went one at a time.
