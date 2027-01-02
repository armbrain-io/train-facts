# Batch 606 decisions: United States hourly and shop pay, December 1915 and 1918

102 wage records and 3 game notes, read on the page image on January 2, 2027.

## Source

- Federal collection of railroad administration public acts, proclamations and general orders to December 31, 1918 (archive.org item publicactsprocla00unit). Batch 605 read the item's rights line: NOT_IN_COPYRIGHT, University of California Libraries. It was not opened again here. Page n4, cited for the country, was also read in earlier batches, not again here.
- Scan pages read: n211 (printed page 208, hourly table), n212 (209), n213 (210), n229, n230, n232 to n235 (shop order, Supplement No. 4), n237 to n240 (coach cleaners, special shop rates, helpers).
- Batch 209 already has helpers at 45 cents, track, clerk, station and telegraph minimums from this book, batch 131 has the 68 cent mechanics' minimum from another report, and batch 605 has train crews. Those rows are not repeated.

## Choices

- Hourly table: every whole-cent old rate from 10 to 49 cents, old and new, 40 pairs. The half-cent classes and the continuation on page n212 (50 cents and up) were left out to keep the batch small.
- The table names no job, so the job field carries the December 1915 class. Do not read a class as a particular trade.
- Page n212 adds a 55 cent minimum for shop mechanics. Page n213 adds a rule for common labor: at least 2½ cents an hour more than on December 31, 1917. So the table alone does not give every man's pay.
- Carmen at 58 cents is kept beside WAGE-131-011, whose source does not name who got 58 cents. This order names them.
- Premiums of 5 and 2½ cents an hour are labeled as premiums, not wages. Apprentice rates after the first six months are not printed as totals, so none was worked out.
- The $250 and 40 cent maximums are printed limits and are labeled so.
- hours_worked is empty. Summaries give the eight-hour day where a cited page prints it.

## Checks and doubts

- The hourly table has no totals. Two pairs (34 to 48 cents, 35 to 49½ cents) are repeated in the worked examples on page n213 and agree.
- Supplement No. 4 (July 25, 1918) later replaced hourly table pay for the shop trades it covers, and other supplements did so for other jobs.

## Gaps

- Nothing for 1919 or 1920: this book stops at December 31, 1918, and no other scan was searched for. No new clerk, telegraph, track or station job rows: batch 209 has those minimums.
- The monthly and daily tables of General Order No. 27 were not read.

## Process note

- Browser calls were meant to go one at a time. Once, a page load and two zooms were sent in one step. No site refused.

- Thinned before the check: the hourly table has a step for every cent from 10 to 49 and names no job. Only the 10, 15, 20, 25, 30, 35, 40, 45 and 49 cent classes are kept; 62 rows were removed and are listed in batch-606-check.csv.

## After the check
- 40 records kept, 62 removed by thinning; 2 wording fixes. `tools/build.py` must not be rerun for this batch from the old data file.
