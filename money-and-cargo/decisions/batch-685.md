# Batch 685 - New Zealand rail freight, August 2022 to December 2025

## Source used
- FIGS rail dashboard, New Zealand Ministry of Transport (now Ministry for Cities, Environment, Regions and Transport), data to end of September 2026. Checked 2027-01-02. The Ministry's own rail page links to it as the full report.
- Tables read: Overview "Data" (first 50 of 177 months shown) and Commodity "Summary (2025 )" (all 29 rows). Notes tab and revision notes read.

## Licence
- The Ministry's disclaimer page (www.transport.govt.nz/footer/disclaimer) puts its Crown material under Creative Commons Attribution 4.0 International, with attribution to the Ministry of Transport, and says third-party material on the site is not covered.
- The dashboard sits on a separate address (mot-analytics.gitlab.io) and shows no licence line of its own on the parts opened. It is used as Ministry material because the Ministry's page embeds it. The figures come from data KiwiRail supplied.
- The disclaimer was read through the page fetcher, not in the browser.

## Choices
- Each month gives two rows: freight lifted (tonnes) and freight moved (tonne-km). They are different measures, never to be added together.
- Years are calendar years. Month rows print as the first of the month.
- The table is headed "Mill Tonnes" and "Mill Tonne Km"; the page says figures are rounded to 4 significant figures.
- KiwiRail revised the data in June 2026, so older publications can show other numbers.
- The nine months of 2026 shown are outside the batch years and were left out.

## Totals
- The 29 cargo groups for 2025 add to 16.516 million tonnes; the 12 months of 2025 add to 16.518. The gap of 0.002 fits the rounding of the monthly figures. Every printed percentage was recalculated and matches.
- Twelve-month sums, for checking only: 2023 15.643 and 2024 15.819 million tonnes.

## Gaps
- Nothing for 1996 to July 2022, and no passengers, fares, revenue, costs, staff or pay: the research budget ran out. See leads-685.csv.
- The Ministry's 2023 cost study (DTCC) was opened in the browser, but its rail pages were not read, so no figure from it is used.
- No site refused access.

## After the check
- 111 records kept, none removed; 1 summary fix. Rows flagged in reuse-terms.csv (KiwiRail data shown on a Ministry dashboard). `tools/build.py` must not be rerun for this batch from the old data file.
