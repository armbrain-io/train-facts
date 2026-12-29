# Batch 432: Pakistan, Iran, Costa Rica, Barbados and Sierra Leone, 1955-1976

91 records: 42 pay rows and 49 costs. No fares, freight rates, accounts or shipments were added, and nothing was added for Iran or Barbados.

## Sources
- German Federal Statistical Office country reports, read on the scans: Pakistan 1969 (pages 2, 26, 27, 28), Pakistan 1977 (pages 24, 25), Costa Rica 1971 (pages 2, 23, 24, 25), Sierra Leone 1969 (pages 1, 2, 22).
- Reprint notice seen on page 2 of the scans of Pakistan 1969, Costa Rica 1971 and Sierra Leone 1969: "Nachdruck - auch auszugsweise - nur mit Quellenangabe gestattet" (reprint, also in part, allowed only with source credit). The checker read the same notice on the page 2 scan of Pakistan 1977, with the English line "Reproduction of the contents is subject to acknowledgement of the source".

## Choices
- The reports name no railway, so the railroad field is empty and the summaries say so.
- Pakistan 1965 to 1967 includes Dhaka and Chittagong, then in East Pakistan. The city stands in the job field because pay differs by city.
- Figures marked a) in the Pakistan 1969 report are minimum rates; the rest are average rates. Pay figures are for October.
- Costa Rica: the 1968 pay column holds prevailing rates for September, the other years agreed minimums for October. The colón sign is typed as a struck-through letter in the report and is given here as ₡.
- Sierra Leone 1965 is left out because batch 116 has it. All years of that table are printed in cents.
- Pay of truck drivers, bus drivers and coffee workers is in costs as everyday price.
- The machine text of the Pakistan 1977 pay table put the numbers in the wrong rows; only the scan was used.
- The build script was run through a small wrapper that also accepts "pR/seer" as a money mark. tools/build.py was not changed.

## Looked at, nothing added
- Iran 1972 report, page 27: the railway pay row repeats the 1964 figure already held (batch 090), and its 1969 cell is empty.
- Sierra Leone Blue Book 1930 on archive.org: word search only. It found no fare table in the part returned, and the scan is a Google copy of a university volume, so the rights mark must be checked first.
- Searches for Sierra Leone, Costa Rica and Barbados fares and freight rates gave no usable page. The Hansard results were not opened.

## Gaps
- Passenger fares and freight rates for all five countries, and railway pay in Iran after 1964, are still missing.

## After the check
- 91 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
