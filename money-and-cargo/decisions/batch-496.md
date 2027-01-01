# Batch 496 - Canada: railway pay, company accounts and cargo, 1934 to 1936

Read on January 1, 2027.

## Source
- Dominion Bureau of Statistics, Statistics of Steam Railways of Canada for the year ended December 31, 1936 (Ottawa, 1938), scan hosted by Government of Canada Publications in its Statistics Canada collection. On the pages used, the printed page number equals the scan page number. The site shows an "archived" notice first; "Continue to publication" opens the scan.
- Credit for these rows: Adapted from Statistics Canada, Statistics of Steam Railways of Canada, 1936. This does not constitute an endorsement by Statistics Canada of this product. The licence reading is the one set out in decisions/batch-468.md; the licence page was not opened again.

## Choices
- Only one report was used, so the batch covers 1934 to 1936 and not the rest of its plan years (1930 to 1975). Earlier batches had no company accounts or cargo for 1936, no all-railway accounts for 1934 or 1936, and no pay by job for 1935.
- Most tables run over two facing pages, English names on the left and French on the right, joined by line number. Name quotes cite the left page and number quotes the right page.
- Pay is the printed 1935 average per hour or day on duty.
- Net result is net operating revenue, before interest and other charges. "Dr." in the table marks a loss and is recorded with a minus sign.
- The table lists Canada Southern as "(Lessor)". The word is kept in the summary, not in the railway name.
- Cargo is recorded for 1936, with 1934 and 1935 in the summary. The table prints "Tons" with no definition, so none is given. It is marked "Duplications eliminated."

## Checks
- Cargo: all five groups were added up for 1934, 1935 and 1936 (every line, including those not recorded). All match the printed group totals and grand totals.
- Pay: total pay divided by time on duty, pay divided by people, and time divided by people match the printed averages for every row kept.
- Freight handlers (line 54) were left out: the yearly average was read as 899.66, but pay divided by people gives 989.66. The page was not zoomed again to settle whether it is a misprint or a misreading.
- Accounts: for all 35 companies, passenger, freight and other earnings add up to the gross, gross less expenses gives the net, and the operating ratio matches. The 35 lines add up to the printed total in all six columns, to the cent.
- The 1932 and 1933 farm cargo figures on page 22 were read at low zoom and did not add up, so they are not quoted or used.

## Left out
- Five company lines (Maine Central, Nelson and Fort Sheppard, Ottawa and New York, St. Lawrence and Adirondack, Vancouver Victoria and Eastern), some pay lines and mixed cargo groups, to keep the batch small.

## Not read
- The introduction (pages 5 and 6) beyond its opening lines, fuel, ties, rails and taxes (pages 36 to 39), materials (page 48), freight and passengers by company (page 130), 1936 pay (from page 30). See leads-496.csv.

- Page 29 really prints 899.66 for the yearly average pay of freight handlers, so it is a misprint in the source; that job stays out.

## After the check
- 110 records kept, none removed. `tools/build.py` must not be rerun for this batch from the old data file.
