# Batch 415 - Syria, Jordan, Cyprus and Saudi Arabia, 1960 to 1980

See the CSV files for the records. No freight rates, passenger fares or railway money accounts were found in the pages read. The rates and fares files hold headings only, and the accounts file holds traffic without money.

## Sources used
- West German Federal Statistical Office country reports: Syria 1967, 1978 and 1982, Jordan 1982, Cyprus 1968, Saudi Arabia 1968. Printed page 2 of each (scan page 3 in the two 1982 reports) allows reprinting if the source is named. Jordan 1980, with the same notice, is used for 1976 rail traffic. All were printed before 1984.

## Choices
- Railway pay: Syria (loaders and unloaders, October 1976 to 1978, Damascus and Aleppo) and Jordan (track workers, April 1975 and October 1980). Syrian track worker rows rest on a note under the table: same pay rate for track workers.
- None of the pay tables names the railway, so the railroad field is empty in the wages file.
- The town is part of the job name in the Syrian wage rows, so Damascus and Aleppo do not look like repeats.
- Pay outside the railways is in costs as everyday price.
- Rail traffic years already held by batches 065, 279 and 412 were left out. Syria 1956 is in the 1967 report but lies before this batch's years.
- Jordan 1976: the route length is from the 1982 report, the traffic from the 1980 report.
- The Jordan phosphate shipment has no quantity: the report gives none for rail.
- Syria 1967 report: only 1963 and 1964 prices were used. The 1965 and 1966 columns are single months (December and June), and prices with a note mark were left out.
- Cyprus pay: the table marks a break in the series between 1960 and 1964. The summaries say so.
- Saudi 1961 prices cover three quarters only, so 1961 is left out.
- Doppelzentner is kept as printed; the Cyprus and Saudi reports do not give its weight on the pages read.

## Checks and mismatches
- Syria route lengths: standard and narrow gauge add up to the printed total (1962 to 1965, 1973, 1974, 1976). Jordan 1976: the four stretches in the note add up to 544 km.
- Jordan 1975 goods: this report prints 53.2 thousand tonnes; batch 065 has 54.2 thousand (ACCT-065-046). The checker opened both pages: the 1980 report prints 54.2 and the 1982 report 53.2, so both are kept as facts under ACCT-065-046.
- Jordan's counted goods (7.9 and 5.6 thousand tonnes) are small beside a line that carries export phosphate. The table does not say whether those loads are counted.

## Gaps
- Syria 1978 report, weekly pay by industry 1972 to 1976, and Saudi pay for 1964 were seen but not used.
- No sites refused or blocked.

## After the check
- 91 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
