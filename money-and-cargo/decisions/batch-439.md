# Batch 439 - European rail traffic and money, 2005 to 2025, from open statistics

- Main source: Eurostat's public data files (rail_go_total, rail_pa_total, rail_go_grpgood, sbs_na_1a_se_r2, sbs_ovw_act), opened in the browser on 29 December 2026. Every stored data link is the exact address that was opened.
- How numbers were read: a data file lists each figure as "position":value and then lists the labels for unit, country and year. The position was worked out from the order and size of those lists. Quotes join the figure and its labels with "..."; they stand in different parts of the same file.
- Traffic: one row per country and year for all railways together (2005, 2015 and 2024, with 2015 left out for ten countries to keep the batch small). Tonne-kilometers and passenger-kilometers are extra facts and are in the summary.
- Money: Eurostat gives turnover by kind of company, not by railway. The two kinds, interurban passenger rail companies (class H491) and freight rail companies (class H492), have their own rows and are never put on the all-railways rows. It is company turnover, so it is in "revenue" and not in "freight_revenue" or "passenger_revenue". Personnel costs are an extra fact; "operating_cost" is empty because no full running cost was used.
- Turnover for 2010, 2015 and 2019 comes from the older table and 2023 from the newer one, which calls it "net turnover". The two may not match exactly. Company turnover jumps in Spain and falls in France between the two years; no source for the reason was looked for, so no game note uses them.
- Goods by kind: 12 countries, 2010 and 2024. All 20 groups were added up for each of the 24 country-years. The sums differ from the printed totals by 2 thousand tonnes at most.
- That table rests on detailed reports only (Eurostat notes), so its total is lower than the country total for some countries, for example Hungary 2010: 40,587 against 45,794.
- Flags kept: Hungary passengers 2024 (break in the series), Swiss freight turnover 2023 (estimated), Greece goods 2024 (confidential, left empty).
- Türkiye: passengers fall from 84,174 thousand in 2010 to 23,278 thousand in 2015 in the file, with no flag. The year-by-year series shows the drop between 2010 and 2011 (26,371 thousand). The three rows now carry a warning. No cause is given in the file or in Eurostat's general notes.
- Cross-check: Statistics Norway table 08935 gives the same passenger numbers for Norway as Eurostat for 2015, 2020 and 2024.
- Norway 2019 and 2025 come from Statistics Norway and cover passengers only.

## Overlap with earlier batches
- Batches 60, 118, 125, 249, 259, 375 and 387 have some of the same countries and years, but for one company or with another measure. No earlier batch row has the same railroad name, year and item (build check).

## Reuse terms (read on both pages by the checker, 29 December 2026)
- Eurostat: reuse for commercial or non-commercial purposes is allowed if the source is named. Commercial reuse is limited for countries outside the EU, EFTA and the candidate countries, so the United Kingdom figures in the older turnover table were left out. Words of the page: "Reuse of statistical data, metadata, publications, and other dissemination tools published on this website for commercial or non-commercial purposes is authorised provided the source is acknowledged." Every country in this batch is in the EU or EFTA or is a candidate country. The Swiss, Liechtenstein and Austrian exceptions cover export and import trade data only, which this batch does not use. Changes to the data must be stated to the end user, with a line that Eurostat is not responsible for them.
- Statistics Norway: "We use the licence Creative Commons Attribution 4.0 International (CC BY 4.0)". Its exceptions are personal data and photos.

## Gaps
- No rows by single company: the Norwegian table opened has no company split, and company annual reports were not opened.
- No fares, freight rates, wages or running costs. Serbia has no figures in the traffic files opened. Bulgaria 2005 is missing.
- Game notes cover the 2020s only, compared with earlier years, and only where rows show a clear change.
- Two early browser calls were sent in one step; all later ones went one at a time.

## Independent check
- All 325 figures from the five Eurostat data files were compared by script with the files as opened again, with position, country, year and unit: no wrong figure. The two Statistics Norway rows match table 08935, which has no notes.
- The way of reading by position was tested in two other ways: 15 goods totals for 2024 against Eurostat's data browser page, and five freight turnover figures for 2010 against a one-year file. All agree.
- Goods by kind: unidentifiable goods change a lot between 2010 and 2024 in Czechia (8,355 to 28,336 thousand tonnes), Norway (4,452 to 227) and Türkiye (6,383 to 735). Part of the change in other groups there may only be labeling. Those ten rows and three game notes now say so.
- Swiss freight turnover for 2010 is in the file with a break flag; it is not among the records.
- No other batch gives the same measure for the same country and year with a different figure.

## After the check
- 133 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
