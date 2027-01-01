# Batch 464: Brazil, 1919 and 1920

## Source used
- Statistics of the Railways of Brazil for 1920, federal railway inspectorate, printed 1924 (open scan on archive.org). Pages used: title page, the notice after it, printed pages 136 and 137 (average income, table 21), 152 and 153 (main figures for two years in a row, table 25). Page 156 (the same figures per kilometer) was read to check units.

## Choices
- Accounts: 33 lines, two years each. Network totals are not separate rows; they were used to check the lines.
- Money is exactly as printed, currency "$ (as printed)", as in batches 156 and 177. Punctuation slips in the print are kept and explained in the summary.
- The last digits of the 1919 running cost run into the book's fold, so that cost is left out. The first digit of the 1920 surplus is lost for Cruzeiro a Tuyuty and Paraná, so that balance is left out too.
- The traffic fields hold passenger-kilometers and tonne-kilometers, because that is what the table prints. They are not head counts or tonnes.
- The notice at the front says every table after the first few stops at the year 1920. That dates table 21.
- Average rates and fares: 20 lines. Central do Brasil is skipped there because batch 071 already has 1920 figures for it. Batch 071 gives 6.8 centavos for a tonne-kilometer of goods; this book prints $078.
- "_words" is set only on deficit rows, because the book prints deficits in their own column without a minus sign.

## Sums that do not fit
- 1920 cost minus income against the printed deficit: Rio do Ouro is off by 30:982$423, Oeste de Minas and São Francisco by 200$000 each, Rio Grande do Sul by 50 réis.
- 1919 readable cost digits against income and balance: São Luiz a Caxias, Sobral, Central da Bahia, Rio Grande do Sul and Caxias a Cajazeiras do not fit.
- Network totals: Cearense 1919 income is 100$000 less than its two lines and 1920 length is 1 meter less; Bahiana 1920 income is 200$000 more and 1919 income 190:000$000 more than its lines; Great Western 1920 goods traffic is 40.000 tonne-kilometers more than its lines. The figures were read again at high zoom and stand as printed.
- Average goods income often does not match income divided by the traffic in table 25, by a wide margin on Madeira-Mamoré, São Luiz a Caxias and Central da Bahia. Each summary gives the recalculated figure. Year-end length was used, so lines that grew in the year will differ anyway.

## Sites
- No site refused the browser and no bot check appeared.

## Gaps
- One country and two years only. No pay, ticket prices or tariffs were read. See leads-464.csv.

## After the check
- 106 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
