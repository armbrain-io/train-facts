# Batch 046 - Australia, 1854-1899

- Main sources, all read from page images: the New South Wales statistician's yearbook of the seven colonies for 1899-1900 (railways chapter), Statistics of the Colony of Victoria 1865, the Victorian Railways commissioners' report to June 1887, the Tasmanian Government Railways report for 1891, and the Great Southern Railway of Western Australia rate book printed in the Government Gazette of 1 August 1895.
- All money is sterling. Decimal points are printed as raised dots; amounts use a normal point and the quote keeps the raised dot. Halves and quarters (2½d) are written as decimals (2.5). Figures printed in £ s d columns are written like "4s 2d" and the quote keeps the bare column figures.
- Wages and Melbourne prices are often printed as a range ("23s. to 25s."). The range is kept as one amount, not averaged.
- In long tables "..." in a quote marks skipped cells or leader dots.
- Cargo breakdowns by class were only found for the year to 30 June 1900. That year is outside the 1854-1899 range of this batch, but half of it falls in 1899, so they are kept here, with year 1900 as printed. Batch 047 should not add them again.
- "Average receipts per journey" is coaching receipts divided by journeys. It is not a printed fare. The class column says so.
- Grain, sandalwood, goods class and live stock rates have the distance in the cargo name as well, because the build script treats two rows for the same cargo at different distances as repeats.
- Yearbook years in the 1890s: the chapter prints 30 June only for the year 1900. The year end is left empty for every earlier yearbook row (the checker removed 13 that had been inferred). Western Australia shows a half-year in 1893, so its year end changed.
- The Victorian report labels some years 1877 to 1883 with one number and others as 1871-2. The half-year at the end of 1876 is not shown. Year end is left empty where the label is a single year.
- Wages are general market rates in Victoria. The one engine-driver row (McIvor, 1865) does not say it is railway work.
- Railway names are plain names for what the yearbook only calls the lines of each colony.

## Totals checked

- Goods classes for New South Wales, Queensland and South Australia (year to June 1900) add up to the printed totals, in tons, and in money for Queensland and South Australia.
- Receipts less working expenses equal the printed net for every yearbook row used. Victorian Railways 1883 is £1 off (624,390 against 624,389 printed).
- Passenger and goods receipts add up to the total for New South Wales, Victoria and Queensland. They fall short for South Australia, Northern Territory and Western Australia, so those totals hold other income.
- The 1865 receipts of the Victorian lines and the four Tasmanian lines of 1891 add up. The six-year return rounds 1865 receipts up by £1 on two lines.
- New South Wales 1899: receipts divided by journeys gives 11.24d; the source prints 11.22d, kept as printed.
- Sources disagree on Victoria in 1881: the 1887 report has 18,973,070 passengers and 1,468,785 tons, the yearbook 18,964,214 and 1,366,603, with the same receipts. The accounts row uses the railway's own report and mentions the other; the 1881 average fare uses the yearbook.
- South Australia 1891 and 1892: the printed average receipt per journey does not match its own passengers and receipts, so those two were not used.
- The yearbook's two New South Wales tables of earnings per mile have swapped headings. Not used.

## Sites skipped

- Trove (National Library of Australia newspapers): blocked, access denied by a bot blocker. No newspaper fare or rate notices were read.
- New South Wales parliament volumes: a failed fetch, not opened.
- Some Bureau of Statistics volumes (Victoria 1862, Victorian Year-Book 1886-7) failed to load by fetch.
- The Victorian Railways history site showed a short automatic wait page, then opened by itself.

## Gaps

- Nothing for 1854 and 1855, and no money rows for New South Wales, South Australia or Queensland railways before 1872.
- No pay by railway job. No sleeper, water, tax or insurance costs.
- No printed fares after 1865, and no station-to-station cargo flows.

`tools/build.py` must not be rerun for this batch from the old data file, because that would overwrite the checker's fixes.

## Moved to batch 401 (28 December 2026)
- 18 general (non-railway) pay rows moved from the wage file to everyday prices under COST-401 IDs; the old IDs are not reused. The check file maps each one. `tools/build.py` must not be rerun for this batch from the old data file.
