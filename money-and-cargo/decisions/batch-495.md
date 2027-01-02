# Batch 495 - Switzerland and Belgium, 1993 to 2025

94 records: 35 accounts, 31 costs, 26 shipments, 2 fares. No freight rates and no wages.
- The years 1960 to 1992 are still a gap: the searches were few, and the open sources read here start in 1993 or later. No pay by job: the SBB personnel page prints none. No real ticket prices: the two fare rows are SBB's average income per passenger-kilometer.
## Sources and reuse terms
- Eurostat public data files rail_ec_expend, rail_pa_total, rail_go_total and rail_go_grpgood, opened in the browser on 1 January 2027. Eurostat's copyright page allows commercial and non-commercial reuse with the source named. Its limits on selling Swiss data concern foreign trade tables, which are not used here.
- SBB Statistics Portal, Segments page, opened the same day. Its imprint says the information can be used freely if the source "reporting.sbb.ch" is given. Credit it when these rows are reused.
- The terms pages were read through the page fetcher, not opened in the browser.
## Choices
- Eurostat files list each figure as "position":value. The position was worked out from the order and size of the label lists. Quotes join the figure and its labels with "..."; they stand in different parts of the same file.
- Traffic is for all railways in a country together. Passenger-kilometers and tonne-kilometers are extra facts. Belgian figures after 2011 and Belgian goods for 2004 to 2006 are marked confidential and left out.
- Repairs: maintenance spending from rail_ec_expend. The railroad field is empty because the file names no company. Every year is in euros in the file, including years before the euro and Switzerland. Where a total is given in the same file, investment plus maintenance was checked against it for the first years read (Belgium 1993 and 2013, Switzerland 2013) and matched. Swiss figures for 1995 and 1996 (about 1.3 million euro) were left out as they do not fit the later ones. Belgian years were thinned to keep the batch small.
- Goods by kind: all groups were added up. Belgium 2010 gives 52,382 against 52,381 printed, Switzerland 2010 gives 60,419 against 60,418, Switzerland 2024 matches. These totals are lower than Eurostat's table of all goods carried. Zero and very small groups were left out.
- SBB segments: 2024 and 2025 rows; expenses are printed with a minus sign and stored without it. Freight 2024 and the group's 2025 row are already in batch 375 and were not repeated. 2023 figures in square brackets were not used.
## Skipped
- Infrabel website and its annual reports: the legal notice allows only personal, non-commercial copying. Its separate open data site was not opened.
- data.sbb.ch: the terms page came back empty, so no data was taken.
- SNCB annual reports on belgiantrain.be: reuse terms not checked, not opened.

- The checker later opened the SBB imprint in the browser; it says the information can be used freely if reporting.sbb.ch is named.

## After the check
- 94 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
