# Batch 101 - Japan, 1872 to 2026, from the best unused leads

- Sources used: two changes to the National Railways Fares Act (1969 and 1973), the 1950 government labour white paper, the 2022 railway cost data of the transport ministry, three ministry briefing papers on fare applications (JR Hokkaido 2024, Seibu 2025, Tsukuba Express 2025) and the Sanriku Railway plan published by Miyako city. Every figure was read on the page itself.
- Money is yen everywhere. Large sums keep the printed unit: thousands, millions or 100 millions of yen. Fares per kilometer printed as yen and sen are written as yen with decimals (100 sen to the yen).
- Years: Japanese era years are turned into the matching western year (Reiwa 4 is 2022, Showa 25 is 1950). Financial years are named by the year they start in, as the sources do. The year-end date is left empty because the pages do not print it.
- Net result: for JR, private railways and the Tsukuba Express it is the railway operating result, not the profit of the whole company. For Sanriku it is ordinary income less ordinary cost.
- Fares from the two application papers are the fares in force when each paper was written, dated 2024 and 2025. The higher fares asked for are only named in the summary.
- The 1973 law gives 31 March 1974 as its start date. Law No. 12 of 30 March 1974, opened by the checker, moved the start to 1 October 1974. The year stays 1974.
- rate_kind is empty for the 1973 freight table, because the page does not say published or paid.
- Seibu starting pay and short fares have no per_unit, because the pages print no pay period or "per trip".
- Because names, era years and loss marks are in Japanese, all rows use the "words" setting, against the general rule, as batch 040 did. To make up for it the data file runs its own check that every Arabic number stands in its own quote and that income less cost equals the printed result. Kanji fares were checked by eye.
- Country quotes: the checker replaced the weak ones for JR Hokkaido, Seibu and the 1950 labour rows. The Tsukuba Express and Sanriku quotes name Tokyo and Iwate Prefecture. The private railway rows cite the ministry list that prints "East Japan" and "West Japan".

## Totals checked

- 2022 data, all 21 railways: income less cost equals the printed result, and passenger, freight, track-use and other income add up to total income. All cost lines of the six JR companies add up; East Japan and Central are out by one (thousand yen), a rounding step.
- JR Hokkaido: 2020 income 444 less cost 1,291 gives 847, printed 846. Passenger parts are out by one (thousand) in 2020 and 2021. The page prints no rounding note. Its 2022 figures agree with the ministry data.
- Tsukuba Express: results and passenger totals are out by one in some years; the page has a rounding note.
- Sanriku 2023: both columns add up exactly.
- Seibu: each printed pay rise equals the difference between the years.

## Sites and pages skipped

- mhlw.go.jp/content/001294218.pdf (hourly pay benchmark with train drivers): page not found in the browser. The ministry's error page points to a web archive copy, which was not used.
- mhlw.go.jp/content/001546608.pdf: opened, but its pay figures come from a formula. Not used.
- The 1960, 1966 and 1976 fares acts are long web pages and were left as leads to save usage.
- Japan Year Book scans were not tried: batches 040 and 079 found HathiTrust marks on them.
- No site refused, and no sign-in or human check was met.

## Gaps

- Nothing new before 1949, and nothing for the 1980s to 2000s. No shipments. Pay by railway job (driver, conductor) is still missing for the postwar years.

## After the check
- 108 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 2 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.

## Moved to batch 401 (28 December 2026)
- 2 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
